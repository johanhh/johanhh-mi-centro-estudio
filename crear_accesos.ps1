# =====================================================================
#  crear_accesos.ps1: crea los accesos directos de "Mi centro de estudio".
#
#    1. En el menú Inicio: desde ahí la anclas a la barra de tareas
#       (clic derecho -> "Anclar a la barra de tareas").
#    2. En la carpeta Inicio de Windows: se abre sola y minimizada
#       cada vez que prendes el computador.
#
#  Cómo usarlo, desde la carpeta del proyecto (y otra vez si mueves la carpeta):
#      powershell -ExecutionPolicy Bypass -File .\crear_accesos.ps1
#
#  Para que no abra al prender el PC: Win + R -> shell:startup -> borra
#  "Mi centro de estudio".
# =====================================================================

$proyecto = $PSScriptRoot
$pythonw  = Join-Path $proyecto ".venv\Scripts\pythonw.exe"
$icono    = Join-Path $proyecto "static\icono.ico"
$idApp    = "Johan.MiCentroDeEstudio"   # el mismo ID_APP de escritorio.py

if (-not (Test-Path $pythonw)) {
    Write-Host "No encuentro el entorno virtual .venv. Sigue primero los pasos del README."
    exit 1
}

# Windows agrupa los botones de la barra de tareas por un "ID de app".
# Para ponérselo a un acceso directo hay que usar una función de Windows
# que PowerShell no trae, así que la escribimos en C# y la cargamos aquí.
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public static class IdDeApp {
    [StructLayout(LayoutKind.Sequential, Pack = 4)]
    public struct PropertyKey { public Guid fmtid; public uint pid; }
    [StructLayout(LayoutKind.Explicit, Size = 24)]
    public struct PropVariant { [FieldOffset(0)] public ushort vt; [FieldOffset(8)] public IntPtr p; }
    [ComImport, Guid("886D8EEB-8CF2-4446-8D02-CDBA1DBDCF99"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    interface IPropertyStore {
        void GetCount(out uint c);
        void GetAt(uint i, out PropertyKey k);
        void GetValue(ref PropertyKey k, out PropVariant v);
        void SetValue(ref PropertyKey k, ref PropVariant v);
        void Commit();
    }
    [DllImport("shell32.dll", CharSet = CharSet.Unicode, PreserveSig = false)]
    static extern void SHGetPropertyStoreFromParsingName(string path, IntPtr pbc, int flags, ref Guid iid,
        [MarshalAs(UnmanagedType.Interface)] out IPropertyStore store);
    static PropertyKey Clave() {
        PropertyKey k = new PropertyKey();
        k.fmtid = new Guid("9F4C2855-9F79-4B39-A8D0-E1D42DE1D5F3"); k.pid = 5;   // System.AppUserModel.ID
        return k;
    }
    static IPropertyStore Abrir(string lnk, int modo) {
        Guid iid = new Guid("886D8EEB-8CF2-4446-8D02-CDBA1DBDCF99");
        IPropertyStore s; SHGetPropertyStoreFromParsingName(lnk, IntPtr.Zero, modo, ref iid, out s);
        return s;
    }
    public static void Poner(string lnk, string id) {
        IPropertyStore s = Abrir(lnk, 2);   // 2 = lectura y escritura
        PropertyKey k = Clave();
        PropVariant v = new PropVariant(); v.vt = 31; v.p = Marshal.StringToCoTaskMemUni(id);   // 31 = texto
        s.SetValue(ref k, ref v); s.Commit();
        Marshal.FreeCoTaskMem(v.p); Marshal.ReleaseComObject(s);
    }
    public static string Leer(string lnk) {
        IPropertyStore s = Abrir(lnk, 0);
        PropertyKey k = Clave(); PropVariant v;
        s.GetValue(ref k, out v); Marshal.ReleaseComObject(s);
        return v.vt == 31 ? Marshal.PtrToStringUni(v.p) : "";
    }
}
"@

function Nuevo-Acceso($ruta, $argumentos) {
    $shell = New-Object -ComObject WScript.Shell
    $atajo = $shell.CreateShortcut($ruta)
    $atajo.TargetPath       = $pythonw          # pythonw = Python sin ventana negra
    $atajo.Arguments        = $argumentos
    $atajo.WorkingDirectory = $proyecto
    $atajo.IconLocation     = "$icono,0"
    $atajo.Description      = "Mi centro de estudio"
    $atajo.Save()
    [IdDeApp]::Poner($ruta, $idApp)
    Write-Host "Creado: $ruta  (ID: $([IdDeApp]::Leer($ruta)))"
}

# 1) Menú Inicio (ventana normal)
Nuevo-Acceso (Join-Path ([Environment]::GetFolderPath("Programs")) "Mi centro de estudio.lnk") "escritorio.py"

# 2) Inicio de Windows (minimizada, en segundo plano)
Nuevo-Acceso (Join-Path ([Environment]::GetFolderPath("Startup")) "Mi centro de estudio.lnk") "escritorio.py --minimizada"

Write-Host ""
Write-Host "Listo. Para anclarla: abre Inicio, busca 'Mi centro de estudio',"
Write-Host "clic derecho -> Anclar a la barra de tareas."
