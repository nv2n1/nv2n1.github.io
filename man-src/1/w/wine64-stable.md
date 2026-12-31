---

title: "wine64-stable(1)"
name: "wine64-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wine64-stable/"
description: "wine – run Windows programs on Unix"
---

<p>wine – run Windows programs on Unix</p> <h2>SYNOPSIS</h2>
<p>wine program [arguments] wine --help wine --version</p><p>For instructions on passing arguments to Windows programs, please see the PROGRAM/ARGUMENTS section of the man page.</p><h2>DESCRIPTION</h2>
<p><b>wine</b> loads and runs the given program, which can be a DOS, Windows 3.x, Win32 or Win64 executable (on 64-bit systems).</p>
<p>For debugging wine, use <b>winedbg</b> instead.</p>
<p>For running CUI executables (Windows console programs), use <b>wineconsole</b> instead of <b>wine</b>. This will display the output in a separate window. Not using <b>wineconsole</b> for CUI programs will only provide very limited console support, and your program might not function properly.</p>
<p>When invoked with <b>--help</b> or <b>--version</b> as the only argument, <b>wine</b> will simply print a small help message or its version respectively and exit.</p> <h2>PROGRAM/ARGUMENTS</h2>
<p>The program name may be specified in DOS format (<i>C:\\WINDOWS\\SOL.EXE</i>) or in Unix format (<i>/msdos/windows/sol.exe</i>). You may pass arguments to the program being executed by adding them to the end of the command line invoking <b>wine</b> (such as: <i>wine notepad C:\\TEMP\\README.TXT</i>). Note that you need to '\' escape special characters (and spaces) when invoking Wine via a shell, e.g.</p>
<p>wine C:\\Program\ Files\\MyPrg\\test.exe</p>
<p>It can also be one of the Windows executables shipped with Wine, in which case specifying the full path is not mandatory, e.g. <i>wine</i> <i>explorer</i> or <i>wine notepad</i>.</p> <h2>ENVIRONMENT</h2>
<p><b>wine</b> makes the environment variables of the shell from which it is started accessible to the Windows/DOS processes started. So use the appropriate syntax for your shell to enter environment variables you need.</p>
<dl> 
<dt><b>WINEPREFIX</b></dt> 
<dd>If set, the contents of this variable is taken as the name of the directory where Wine stores its data (the default is <i>$HOME/.wine</i>). This directory is also used to identify the socket which is used to communicate with the <b>wineserver</b>. All <b>wine</b> processes using the same <b>wineserver</b> (i.e.: same user) share certain things like registry, shared memory, and config file. By setting <b>WINEPREFIX</b> to different values for different <b>wine</b> processes, it is possible to run a number of truly independent <b>wine</b> processes.</dd> 
<dt><b>WINESERVER</b></dt> 
<dd>Specifies the path and name of the <b>wineserver</b> binary. If not set, Wine will look for a file named &quot;wineserver&quot; in the path and in a few other likely locations.</dd> 
<dt><b>WINELOADER</b></dt> 
<dd>Specifies the path and name of the <b>wine</b> binary to use to launch new Windows processes. If not set, Wine will look for a file named &quot;wine&quot; in the path and in a few other likely locations.</dd> 
<dt><b>WINEDEBUG</b></dt> 
<dd>Turns debugging messages on or off. The syntax of the variable is of the form [<i>class</i>][<b>+</b>|<b>-</b>]<i>channel</i>[,[<i>class2</i>][<b>+</b>|<b>-</b>]<i>channel2</i>]</dd>
</dl> <p><i>class</i> is optional and can be one of the following: <b>err</b>, <b>warn</b>, <b>fixme</b>, or <b>trace</b>. If <i>class</i> is not specified, all debugging messages for the specified channel are turned on. Each channel will print messages about a particular component of Wine. The following character can be either <b>+</b> or <b>-</b> to switch the specified channel on or off respectively. If there is no <i>class</i> part before it, a leading <b>+</b> can be omitted. Note that spaces are not allowed anywhere in the string.</p>
<p>Examples:</p>
<dl> 
<dt>WINEDEBUG=warn+all</dt> 
<dd>will turn on all warning messages (recommended for debugging).</dd> 
<dt>WINEDEBUG=warn+dll,+heap</dt> 
<dd>will turn on DLL warning messages and all heap messages.</dd> 
<dt>WINEDEBUG=fixme-all,warn+cursor,+relay</dt> 
<dd>will turn off all FIXME messages, turn on cursor warning messages, and turn on all relay messages (API calls).</dd> 
<dt>WINEDEBUG=relay</dt> 
<dd>will turn on all relay messages. For more control on including or excluding functions and dlls from the relay trace, look into the <b>HKEY_CURRENT_USER\Software\Wine\Debug</b> registry key.</dd>
</dl>
<p>For more information on debugging messages, see the <i>Running Wine</i> chapter of the Wine User Guide.</p> <dl> 
<dt><b>WINEDLLPATH</b></dt> 
<dd>Specifies the path(s) in which to search for builtin dlls and Winelib applications. This is a list of directories separated by &quot;:&quot;. In addition to any directory specified in <b>WINEDLLPATH</b>, Wine will also look in the installation directory.</dd> 
<dt><b>WINEDLLOVERRIDES</b></dt> 
<dd>Defines the override type and load order of dlls used in the loading process for any dll. There are currently two types of libraries that can be loaded into a process address space: native windows dlls (<i>native</i>) and Wine internal dlls (<i>builtin</i>). The type may be abbreviated with the first letter of the type (<i>n</i> or <i>b</i>). The library may also be disabled (''). Each sequence of orders must be separated by commas.</dd>
</dl> <p>Each dll may have its own specific load order. The load order determines which version of the dll is attempted to be loaded into the address space. If the first fails, then the next is tried and so on. Multiple libraries with the same load order can be separated with commas. It is also possible to use specify different loadorders for different libraries by separating the entries by &quot;;&quot;.</p>
<p>The load order for a 16-bit dll is always defined by the load order of the 32-bit dll that contains it (which can be identified by looking at the symbolic link of the 16-bit .dll.so file). For instance if <i>ole32.dll</i> is configured as builtin, <i>storage.dll</i> will be loaded as builtin too, since the 32-bit <i>ole32.dll</i> contains the 16-bit <i>storage.dll</i>.</p>
<p>Examples:</p>
<dl> 
<dt>WINEDLLOVERRIDES=&quot;comdlg32,shell32=n,b&quot;</dt> 
<dd>Try to load comdlg32 and shell32 as native windows dll first and try the builtin version if the native load fails.</dd> 
<dt>WINEDLLOVERRIDES=&quot;comdlg32,shell32=n;c:\\foo\\bar\\baz=b&quot;</dt> 
<dd>Try to load the libraries comdlg32 and shell32 as native windows dlls. Furthermore, if an application request to load <i>c:\foo\bar\baz.dll</i> load the builtin library <i>baz</i>.</dd> 
<dt>WINEDLLOVERRIDES=&quot;comdlg32=b,n;shell32=b;comctl32=n;oleaut32=&quot;</dt> 
<dd>Try to load comdlg32 as builtin first and try the native version if the builtin load fails; load shell32 always as builtin and comctl32 always as native; oleaut32 will be disabled.</dd>
</dl> <dl> 
<dt><b>WINEPATH</b></dt> 
<dd>Specifies additional path(s) to be prepended to the default Windows <b>PATH</b> environment variable. This is a list of Windows-style directories separated by &quot;;&quot;.</dd>
</dl> <p>For a permanent alternative, edit (create if needed) the <b>PATH</b> value under the <b>HKEY_CURRENT_USER ironment</b> registry key.</p> <dl> 
<dt><b>WINEARCH</b></dt> 
<dd>Specifies the Windows architecture to support. It can be set either to <b>win32</b> (support only 32-bit applications), or to <b>win64</b> (support both 64-bit applications and 32-bit ones in WoW64 mode). <br/> The architecture supported by a given Wine prefix is set at prefix creation time and cannot be changed afterwards. When running with an existing prefix, Wine will refuse to start if <b>WINEARCH</b> doesn't match the prefix architecture.</dd> 
<dt><b>WINE_D3D_CONFIG</b></dt> 
<dd>Specifies Direct3D configuration options. It can be used instead of modifying the <b>HKEY_CURRENT_USER\Software\Wine\Direct3D</b> registry key. The value is a comma- or semicolon-separated list of key-value pairs.</dd>
</dl>
<p>For example:</p><dl> 
<dt>WINE_D3D_CONFIG=&quot;renderer=vulkan;VideoPciVendorID=0xc0de&quot;</dt> 

</dl>
<p>If an individual setting is specified in both the environment variable and the registry, the former takes precedence.</p> <dl> 
<dt><b>DISPLAY</b></dt> 
<dd>Specifies the X11 display to use.</dd> 
<dt>OSS sound driver configuration variables:</dt> 
 
<dt><b>AUDIODEV</b></dt> 
<dd>Set the device for audio input / output. Default <i>/dev/dsp</i>.</dd> 
<dt><b>MIXERDEV</b></dt> 
<dd>Set the device for mixer controls. Default <i>/dev/mixer</i>.</dd> 
<dt><b>MIDIDEV</b></dt> 
<dd>Set the MIDI (sequencer) device. Default <i>/dev/sequencer</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>wine</i></dt> 
<dd>The Wine program loader.</dd> 
<dt><i>wineconsole</i></dt> 
<dd>The Wine program loader for CUI (console) applications.</dd> 
<dt><i>wineserver</i></dt> 
<dd>The Wine server</dd> 
<dt><i>winedbg</i></dt> 
<dd>The Wine debugger</dd> 
<dt><i>$WINEPREFIX/dosdevices</i></dt> 
<dd>Directory containing the DOS device mappings. Each file in that directory is a symlink to the Unix device file implementing a given device. For instance, if COM1 is mapped to <i>/dev/ttyS0</i> you'd have a symlink of the form <i>$WINEPREFIX/dosdevices/com1</i> -&gt; <i>/dev/ttyS0</i>. <br/> DOS drives are also specified with symlinks; for instance if drive D: corresponds to the CDROM mounted at <i>/mnt/cdrom</i>, you'd have a symlink <i>$WINEPREFIX/dosdevices/d:</i> -&gt; <i>/mnt/cdrom</i>. The Unix device corresponding to a DOS drive can be specified the same way, except with '::' instead of ':'. So for the previous example, if the CDROM device is mounted from <i>/dev/hdc</i>, the corresponding symlink would be <i>$WINEPREFIX/dosdevices/d::</i> -&gt; <i>/dev/hdc</i>.</dd>
</dl> <h2>AUTHORS</h2>
<p>Wine is available thanks to the work of many developers. For a listing of the authors, please see the file <i>AUTHORS</i> in the top-level directory of the source distribution.</p> <h2>COPYRIGHT</h2>
<p>Wine can be distributed under the terms of the LGPL license. A copy of the license is in the file <i>COPYING.LIB</i> in the top-level directory of the source distribution.</p> <h2>BUGS</h2>
<p>A status report on many applications is available from the <a href="https://appdb.winehq.org"><b>Wine Application Database</b></a>. Please add entries to this list for applications you currently run, if necessary.</p>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p>The most recent public version of <b>wine</b> is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wineserver/">wineserver</a></b>(1), <b><a href="/docs/linux/man/1-winedbg/">winedbg</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
