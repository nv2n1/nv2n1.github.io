---

title: "freecad(1)"
name: "freecad"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freecad/"
description: "freecad – Extensible Open Source CAx program"
---

<p>freecad – Extensible Open Source CAx program</p> <h2>SYNOPSIS</h2>
<pre><code>freecad [options] files
freecadcmd [options] files</code></pre><h2>DESCRIPTION</h2>
<p><b>FreeCAD</b> is an Open Source CAx RAD based on OpenCasCade, Qt and Python. It features some key concepts like macro recording, workbenches, ability to run as a server and dynamically loadable application extensions and it is designed to be platform independent.</p> <h2>USAGE</h2>
<p><b>freecad</b> starts with a GUI while <b>freecadcmd</b> is only a pure command line version that starts a Python interpreter.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of the options supported by <b>freecad</b> is included below.</p> <h3>Generic options</h3>
<dl> 
<dt><b>-c, --console</b></dt> 
<dd>Starts in console mode.</dd> 
<dt><b>--dump-config</b></dt> 
<dd>Dumps configuration.</dd> 
<dt><b>--get-config</b> <i>arg</i></dt> 
<dd>Prints the value of the requested configuration key.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints help message.</dd> 
<dt><b>--response-file</b> <i>arg</i></dt> 
<dd>Can be specified with '@name', too.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints version string.  </dd>
</dl> <h3>Configuration</h3>
<dl> 
<dt><b>-l, --write-log</b></dt> 
<dd>Writes a log file to $HOME/.FreeCAD/FreeCAD.log</dd> 
<dt><b>--log-file</b> <i>arg</i></dt> 
<dd>Unlike --write-log this allows logging to an arbitrary file.</dd> 
<dt><b>-M, --module-path</b> <i>arg</i></dt> 
<dd>Additional module paths.</dd> 
<dt><b>-P, --python-path</b> <i>arg</i></dt> 
<dd>Additional Python paths.</dd> 
<dt><b>-s, --system-cfg</b> <i>arg</i></dt> 
<dd>System config file to load/save system settings.</dd> 
<dt><b>--single-instance</b></dt> 
<dd>Allow one to run a single instance of the application.</dd> 
<dt><b>-t, --run-test</b> <i>arg</i></dt> 
<dd>Test case - or 0 for all.</dd> 
<dt><b>-u, --user-cfg</b> <i>arg</i></dt> 
<dd>User config file to load/save user settings.</dd>
</dl> <h2>SEE ALSO</h2>
<p>To get more information about <b>FreeCAD</b>, please visit <i>https://freecad.org</i></p> <h2>BUGS</h2>
<p>To report a bug, please visit <i>https://github.com/FreeCAD/FreeCAD/issue</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Werner Mayer and Salman Mohammadi &lt;salman@smoha.org&gt;.</p>
