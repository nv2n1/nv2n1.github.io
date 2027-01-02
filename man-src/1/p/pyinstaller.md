---
title: "pyinstaller(1)"
name: "pyinstaller"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyinstaller/"
description: "pyinstaller – Bundle a Python application and all its dependencies into a single package"
---

<p>pyinstaller – Bundle a Python application and all its dependencies into a single package</p> <h2>DESCRIPTION</h2>
<p>usage: pyinstaller [-h] [-v] [-D] [-F] [--specpath DIR] [-n NAME] [--contents-directory CONTENTS_DIRECTORY] [--add-data SOURCE:DEST] [--add-binary SOURCE:DEST] [-p DIR] [--hidden-import MODULENAME] [--collect-submodules MODULENAME] [--collect-data MODULENAME] [--collect-binaries MODULENAME] [--collect-all MODULENAME] [--copy-metadata PACKAGENAME] [--recursive-copy-metadata PACKAGENAME] [--additional-hooks-dir HOOKSPATH] [--runtime-hook RUNTIME_HOOKS] [--exclude-module EXCLUDES] [--splash IMAGE_FILE] [-d {all,imports,bootloader,noarchive}] [--optimize LEVEL] [--python-option PYTHON_OPTION] [-s] [--noupx] [--upx-exclude FILE] [-c] [-w] [--hide-console {minimize-early,hide-late,minimize-late,hide-early}] [-i &lt;FILE.ico or FILE.exe,ID or FILE.icns or Image or &quot;NONE&quot;&gt;] [--disable-windowed-traceback] [--version-file FILE] [--manifest &lt;FILE or XML&gt;] [-m &lt;FILE or XML&gt;] [-r RESOURCE] [--uac-admin] [--uac-uiaccess] [--argv-emulation] [--osx-bundle-identifier BUNDLE_IDENTIFIER] [--target-architecture ARCH] [--codesign-identity IDENTITY] [--osx-entitlements-file FILENAME] [--runtime-tmpdir PATH] [--bootloader-ignore-signals] [--distpath DIR] [--workpath WORKPATH] [-y] [--upx-dir UPX_DIR] [--clean] [--log-level LEVEL] scriptname [scriptname ...]</p> <h3>positional arguments:</h3>
<dl> 
<dt><b>scriptname</b></dt> 
<dd>Name of scriptfiles to be processed or exactly one .spec file. If a .spec file is specified, most options are unnecessary and are ignored. (required)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show program version info and exit.</dd> 
<dt><b>--distpath</b> DIR</dt> 
<dd>Where to put the bundled app (default: ./dist).</dd> 
<dt><b>--workpath</b> WORKPATH</dt> 
<dd>Where to put all the temporary work files, .log, .pyz and etc. (default: ./build).</dd> 
<dt><b>-y</b>, <b>--noconfirm</b></dt> 
<dd>Replace output directory (default: SPECPATH/dist/SPECNAME) without asking for confirmation.</dd> 
<dt><b>--upx-dir</b> UPX_DIR</dt> 
<dd>Path to UPX utility (default: search the execution path).</dd> 
<dt><b>--clean</b></dt> 
<dd>Clean PyInstaller cache and remove temporary files before building.</dd> 
<dt><b>--log-level</b> LEVEL</dt> 
<dd>Amount of detail in build-time console messages. LEVEL may be one of TRACE, DEBUG, INFO, WARN, DEPRECATION, ERROR, FATAL (default: INFO). Also settable via and overrides the PYI_LOG_LEVEL environment variable.</dd>
</dl> <h3>What to generate:</h3>
<dl> 
<dt><b>-D</b>, <b>--onedir</b></dt> 
<dd>Create a one-folder bundle containing an executable (default).</dd> 
<dt><b>-F</b>, <b>--onefile</b></dt> 
<dd>Create a one-file bundled executable.</dd> 
<dt><b>--specpath</b> DIR</dt> 
<dd>Folder to store the generated spec file (default: current directory).</dd> 
<dt><b>-n</b> NAME, <b>--name</b> NAME</dt> 
<dd>Name to assign to the bundled app and spec file (default: first script's basename).</dd> 
<dt><b>--contents-directory</b> CONTENTS_DIRECTORY</dt> 
<dd>For onedir builds only, specify the name of the directory in which all supporting files (i.e. everything except the executable itself) will be placed in. Use &quot;.&quot; to re-enable old onedir layout without contents directory.</dd>
</dl> <h3>What to bundle, where to search:</h3>
<dl> 
<dt><b>--add-data</b> SOURCE:DEST</dt> 
<dd>Additional data files or directories containing data files to be added to the application. The argument value should be in form of &quot;source:dest_dir&quot;, where source is the path to file (or directory) to be collected, dest_dir is the destination directory relative to the top-level application directory, and both paths are separated by a colon (:). To put a file in the top-level application directory, use . as a dest_dir. This option can be used multiple times.</dd> 
<dt><b>--add-binary</b> SOURCE:DEST</dt> 
<dd>Additional binary files to be added to the executable. See the ``--add-data`` option for the format. This option can be used multiple times.</dd> 
<dt><b>-p</b> DIR, <b>--paths</b> DIR</dt> 
<dd>A path to search for imports (like using PYTHONPATH). Multiple paths are allowed, separated by ``':'``, or use this option multiple times. Equivalent to supplying the ``pathex`` argument in the spec file.</dd> 
<dt><b>--hidden-import</b> MODULENAME, <b>--hiddenimport</b> MODULENAME</dt> 
<dd>Name an import not visible in the code of the script(s). This option can be used multiple times.</dd> 
<dt><b>--collect-submodules</b> MODULENAME</dt> 
<dd>Collect all submodules from the specified package or module. This option can be used multiple times.</dd> 
<dt><b>--collect-data</b> MODULENAME, <b>--collect-datas</b> MODULENAME</dt> 
<dd>Collect all data from the specified package or module. This option can be used multiple times.</dd> 
<dt><b>--collect-binaries</b> MODULENAME</dt> 
<dd>Collect all binaries from the specified package or module. This option can be used multiple times.</dd> 
<dt><b>--collect-all</b> MODULENAME</dt> 
<dd>Collect all submodules, data files, and binaries from the specified package or module. This option can be used multiple times.</dd> 
<dt><b>--copy-metadata</b> PACKAGENAME</dt> 
<dd>Copy metadata for the specified package. This option can be used multiple times.</dd> 
<dt><b>--recursive-copy-metadata</b> PACKAGENAME</dt> 
<dd>Copy metadata for the specified package and all its dependencies. This option can be used multiple times.</dd> 
<dt><b>--additional-hooks-dir</b> HOOKSPATH</dt> 
<dd>An additional path to search for hooks. This option can be used multiple times.</dd> 
<dt><b>--runtime-hook</b> RUNTIME_HOOKS</dt> 
<dd>Path to a custom runtime hook file. A runtime hook is code that is bundled with the executable and is executed before any other code or module to set up special features of the runtime environment. This option can be used multiple times.</dd> 
<dt><b>--exclude-module</b> EXCLUDES</dt> 
<dd>Optional module or package (the Python name, not the path name) that will be ignored (as though it was not found). This option can be used multiple times.</dd> 
<dt><b>--splash</b> IMAGE_FILE</dt> 
<dd>(EXPERIMENTAL) Add an splash screen with the image IMAGE_FILE to the application. The splash screen can display progress updates while unpacking.</dd>
</dl> <h3>How to generate:</h3>
<dl> 
<dt><b>-d</b> {all,imports,bootloader,noarchive}, <b>--debug</b> {all,imports,bootloader,noarchive}</dt> 
<dd>Provide assistance with debugging a frozen application. This argument may be provided multiple times to select several of the following options.</dd>
<dd>- all: All three of the following options.</dd></dl>
<dl> 
<dt>- imports: specify the <b>-v</b> option to the underlying</dt> 
<dd>Python interpreter, causing it to print a message each time a module is initialized, showing the place (filename or built-in module) from which it is loaded. See https://docs.python.org/3/using/cmdline.html#id4.</dd> 
<dt>- bootloader: tell the bootloader to issue progress</dt> 
<dd>messages while initializing and starting the bundled app. Used to diagnose problems with missing imports.</dd> 
<dt>- noarchive: instead of storing all frozen Python</dt> 
<dd>source files as an archive inside the resulting executable, store them as files in the resulting output directory.</dd> 
<dt><b>--optimize</b> LEVEL</dt> 
<dd>Bytecode optimization level used for collected python modules and scripts. For details, see the section &quot;Bytecode Optimization Level&quot; in PyInstaller manual.</dd> 
<dt><b>--python-option</b> PYTHON_OPTION</dt> 
<dd>Specify a command-line option to pass to the Python interpreter at runtime. Currently supports &quot;v&quot; (equivalent to &quot;--debug imports&quot;), &quot;u&quot;, &quot;W &lt;warning control&gt;&quot;, &quot;X &lt;xoption&gt;&quot;, and &quot;hash_seed=&lt;value&gt;&quot;. For details, see the section &quot;Specifying Python Interpreter Options&quot; in PyInstaller manual.</dd> 
<dt><b>-s</b>, <b>--strip</b></dt> 
<dd>Apply a symbol-table strip to the executable and shared libs (not recommended for Windows).</dd> 
<dt><b>--noupx</b></dt> 
<dd>Do not use UPX even if it is available (works differently between Windows and *nix).</dd> 
<dt><b>--upx-exclude</b> FILE</dt> 
<dd>Prevent a binary from being compressed when using upx. This is typically used if upx corrupts certain binaries during compression. FILE is the filename of the binary without path. This option can be used multiple times.</dd>
</dl> <h3>Windows and Mac OS X specific options:</h3>
<dl> 
<dt><b>-c</b>, <b>--console</b>, <b>--nowindowed</b></dt> 
<dd>Open a console window for standard i/o (default). On Windows this option has no effect if the first script is a '.pyw' file.</dd> 
<dt><b>-w</b>, <b>--windowed</b>, <b>--noconsole</b></dt> 
<dd>Windows and Mac OS X: do not provide a console window for standard i/o. On Mac OS this also triggers building a Mac OS .app bundle. On Windows this option is automatically set if the first script is a '.pyw' file. This option is ignored on *NIX systems.</dd> 
<dt><b>--hide-console</b> {minimize-early,hide-late,minimize-late,hide-early}</dt> 
<dd>Windows only: in console-enabled executable, have bootloader automatically hide or minimize the console window if the program owns the console window (i.e., was not launched from an existing console window).</dd> 
<dt><b>-i</b> &lt;FILE.ico or FILE.exe,ID or FILE.icns or Image or &quot;NONE&quot;&gt;, <b>--icon</b> &lt;FILE.ico or FILE.exe,ID or FILE.icns or Image or &quot;NONE&quot;&gt;</dt> 
<dd>FILE.ico: apply the icon to a Windows executable. FILE.exe,ID: extract the icon with ID from an exe. FILE.icns: apply the icon to the .app bundle on Mac OS. If an image file is entered that isn't in the platform format (ico on Windows, icns on Mac), PyInstaller tries to use Pillow to translate the icon into the correct format (if Pillow is installed). Use &quot;NONE&quot; to not apply any icon, thereby making the OS show some default (default: apply PyInstaller's icon). This option can be used multiple times.</dd> 
<dt><b>--disable-windowed-traceback</b></dt> 
<dd>Disable traceback dump of unhandled exception in windowed (noconsole) mode (Windows and macOS only), and instead display a message that this feature is disabled.</dd>
</dl> <h3>Windows specific options:</h3>
<dl> 
<dt><b>--version-file</b> FILE</dt> 
<dd>Add a version resource from FILE to the exe.</dd> 
<dt><b>--manifest</b> &lt;FILE or XML&gt;</dt> 
<dd>Add manifest FILE or XML to the exe.</dd> 
<dt><b>-m</b> &lt;FILE or XML&gt;</dt> 
<dd>Deprecated shorthand for <b>--manifest</b>.</dd> 
<dt><b>-r</b> RESOURCE, <b>--resource</b> RESOURCE</dt> 
<dd>Add or update a resource to a Windows executable. The RESOURCE is one to four items, FILE[,TYPE[,NAME[,LANGUAGE]]]. FILE can be a data file or an exe/dll. For data files, at least TYPE and NAME must be specified. LANGUAGE defaults to 0 or may be specified as wildcard * to update all resources of the given TYPE and NAME. For exe/dll files, all resources from FILE will be added/updated to the final executable if TYPE, NAME and LANGUAGE are omitted or specified as wildcard *. This option can be used multiple times.</dd> 
<dt><b>--uac-admin</b></dt> 
<dd>Using this option creates a Manifest that will request elevation upon application start.</dd> 
<dt><b>--uac-uiaccess</b></dt> 
<dd>Using this option allows an elevated application to work with Remote Desktop.</dd>
</dl> <h3>Mac OS specific options:</h3>
<dl> 
<dt><b>--argv-emulation</b></dt> 
<dd>Enable argv emulation for macOS app bundles. If enabled, the initial open document/URL event is processed by the bootloader and the passed file paths or URLs are appended to sys.argv.</dd> 
<dt><b>--osx-bundle-identifier</b> BUNDLE_IDENTIFIER</dt> 
<dd>Mac OS .app bundle identifier is used as the default unique program name for code signing purposes. The usual form is a hierarchical name in reverse DNS notation. For example: com.mycompany.department.appname (default: first script's basename).</dd> 
<dt><b>--target-architecture</b> ARCH, <b>--target-arch</b> ARCH</dt> 
<dd>Target architecture (macOS only; valid values: x86_64, arm64, universal2). Enables switching between universal2 and single-arch version of frozen application (provided python installation supports the target architecture). If not target architecture is not specified, the current running architecture is targeted.</dd> 
<dt><b>--codesign-identity</b> IDENTITY</dt> 
<dd>Code signing identity (macOS only). Use the provided identity to sign collected binaries and generated executable. If signing identity is not provided, adhoc signing is performed instead.</dd> 
<dt><b>--osx-entitlements-file</b> FILENAME</dt> 
<dd>Entitlements file to use when code-signing the collected binaries (macOS only).</dd>
</dl> <h3>Rarely used special options:</h3>
<dl> 
<dt><b>--runtime-tmpdir</b> PATH</dt> 
<dd>Where to extract libraries and support files in `onefile` mode. If this option is given, the bootloader will ignore any temp-folder location defined by the run-time OS. The ``_MEIxxxxxx``-folder will be created here. Please use this option only if you know what you are doing. Note that on POSIX systems, PyInstaller's bootloader does NOT perform shell-style environment variable expansion on the given path string. Therefore, using environment variables (e.g., ``~`` or ``$HOME``) in path will NOT work.</dd> 
<dt><b>--bootloader-ignore-signals</b></dt> 
<dd>Tell the bootloader to ignore signals rather than forwarding them to the child process. Useful in situations where for example a supervisor process signals both the bootloader and the child (e.g., via a process group) to avoid signalling the child twice.</dd>
</dl>
