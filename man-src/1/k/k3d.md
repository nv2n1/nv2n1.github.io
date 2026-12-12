---

title: "k3d(1)"
name: "k3d"
section: "1"
letter: "k"
url: "/docs/linux/man/1-k3d/"
description: "k3d – 3D modeling and animation system"
---

<p> k3d &#8211; 3D modeling and animation system </p>
<h2>SYNOPSIS</h2>
<p> <code>k3d</code> [options] </p>
<h2>DESCRIPTION</h2>
<p> K-3D is a free (as in freedom) 3D modeling, animation, and rendering system for GNU/Linux and Win32. K-3D features a robust, object-oriented plugin architecture and is capable of producing motion-picture-quality output when paired with a RenderMan Interface compliant render engine such as Aqsis. </p>
<p> Please visit <i><a rel="nofollow" href="http://www.k-3d.org">http://www.k-3d.org</a></i> for more information. </p>
<h2>OPTIONS</h2>
<p> <code>--add-path</code> [path]</p>
<dl>
<dd> Prepends a filesystem path to the PATH environment variable.</dd></dl>
<p> <code>--color</code></p>
<dl>
<dd> Color-codes log messages based on their priority. Requires an ANSI color-capable terminal.</dd></dl>
<p> <code>--disable-gl-extension</code> [extension]</p>
<dl>
<dd> Disables the given OpenGL extension.</dd></dl>
<p> <code>--exit</code></p>
<dl>
<dd> Exits the program (useful after running scripts in batch mode).</dd></dl>
<p> <code>-h, --help</code></p>
<dl>
<dd> Prints this help information and exits.</dd></dl>
<p> <code>--log-level</code> [level]</p>
<dl>
<dd> Specifies the minimum message priority to log (valid values are &quot;warning&quot;, &quot;information&quot;, or &quot;debug&quot;).</dd></dl>
<p> <code>--options</code> [path]</p>
<dl>
<dd> Overrides the filepath for storing user options (this overrides both defaults and the K3D_OPTIONS_PATH environment variable, below).</dd></dl>
<p> <code>--plugins</code> [path]</p>
<dl>
<dd> Overrides the path(s) for loading plugin libraries (this overrides both defaults and the K3D_PLUGIN_PATHS environment variable, below). Multiple colon-delimited paths are allowed. Use &quot;&amp;&quot; as a synonym for the default paths.</dd></dl>
<p> <code>--script </code> [file]</p>
<dl>
<dd> Play the given script after startup (use &#8211; for stdin).</dd></dl>
<p> <code>--shadercache</code> [path]</p>
<dl>
<dd> Overrides the path where compiled shaders will be cached (this overrides both defaults and the K3D_SHADER_CACHE_PATH environment variable, below).</dd></dl>
<p> <code>--share</code> [path]</p>
<dl>
<dd> Overrides the path for loading shared data files (this overrides both defaults and the K3D_SHARE_PATH environment variable, below).</dd></dl>
<p> <code>--show-process</code></p>
<dl>
<dd> Prints the process name next to log messages.</dd></dl>
<p> <code>--show-timestamps</code></p>
<dl>
<dd> Prints timestamps next to log messages.</dd></dl>
<p> <code>--syslog</code></p>
<dl>
<dd> Logs messages to syslog.</dd></dl>
<p> <code>-u, --ui</code> [ui path]</p>
<dl>
<dd> Specifies the path to a user interface plugin (this overrides both the default and the K3D_USER_INTERFACE_PATH environment variable, below). As a special-case the string &quot;none&quot; can be used as a synonym for the Null (no gui) User Interface.</dd></dl>
<p> <code>-H, --user-interface-help</code></p>
<dl>
<dd> Prints a user-interface specific help message and exits.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Prints program version information and exits.</dd></dl>
<h2>USER INTERFACE OPTIONS</h2>
<p> <code>--batch</code></p>
<dl>
<dd> Operate in batch (no user intervention) mode.</dd></dl>
<p> <code>-n, --new</code></p>
<dl>
<dd> Creates a new document after startup.</dd></dl>
<p> <code>--no-custom-layouts</code></p>
<dl>
<dd> Disable custom user interface layouts (useful when playing-back recorded tutorials, which rely on the default layout).</dd></dl>
<p> <code>--no-splash</code></p>
<dl>
<dd> Disables the startup splash screen.</dd></dl>
<p> <code>-o, --open </code> [file]</p>
<dl>
<dd> Opens the given file after startup.</dd></dl>
<p> <code>--show-tutorials</code></p>
<dl>
<dd> Opens the tutorials menu immediately following startup.</dd></dl>
<p> <code>--tutorials</code> [path]</p>
<dl>
<dd> Overrides the path for loading interactive tutorials (this overrides both defaults and the K3D_TUTORIALS_PATH environment variable, below).</dd></dl>
<h2>ENVIRONMENT VARIABLES</h2>
<p> <code>K3D_EXTRA_OPTIONS</code></p>
<dl>
<dd> Provides additional options that are appended to the command-line at startup. Note that unlike other K-3D environment variables, options specified via K3D_EXTRA_OPTIONS will override options specified on the command line.</dd></dl>
<p> <code>K3D_OPTIONS_PATH</code></p>
<dl>
<dd> Overrides the path for storing user options (this overrides the default, but can be overridden by the &#8211;options option, above).</dd></dl>
<p> <code>K3D_PLUGIN_PATHS</code></p>
<dl>
<dd> Overrides the path(s) for loading plugin libraries (this overrides the default, but can be overridden by the &#8211;plugins option, above). Multiple colon-delimited paths are allowed. Use &quot;&amp;&quot; as a synonym for the default paths.</dd></dl>
<p> <code>K3D_SHADER_CACHE_PATH</code></p>
<dl>
<dd> Overrides the path where compiled shaders are cached (this overrides the default, but can be overridden by the &#8211;shadercache option, above).</dd></dl>
<p> <code>K3D_SHARE_PATH</code></p>
<dl>
<dd> Overrides the path for loading shared data files (this overrides the default, but can be overridden by the &#8211;share option, above).</dd></dl>
<p> <code>K3D_USER_INTERFACE_PATH</code></p>
<dl>
<dd> Overrides the path to the user interface plugin (this overrides the default, but can be overridden by the &#8211;ui option, above).</dd></dl>
<h2>AUTHORS</h2>
<p> Written by Timothy M. Shead &lt;tshead [at] k-3d.com&gt;, and many others. </p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;k3d-development [at] lists.sourceforge.net&gt; </p>
<h2>COPYRIGHT</h2>
<p> This software is licensed under the GNU General Public License; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. </p>
<h2>SEE ALSO</h2>
<p> The full documentation for K-3D is maintained as an online wiki at <a rel="nofollow" href="http://www.k-3d.org/wiki">http://www.k-3d.org/wiki</a> </p>
