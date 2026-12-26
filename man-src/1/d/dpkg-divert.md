---

title: "dpkg-divert(1)"
name: "dpkg-divert"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-divert/"
description: "dpkg-divert – override a package's version of a file"
---

<p>dpkg-divert – override a package's version of a file</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-divert [option...] command</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-divert</b> is the utility used to set up and update the list of diversions.</p>
<p>File <i>diversions</i> are a way of forcing <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) not to install a file into its location, but to a <i>diverted</i> location. Diversions can be used through the package maintainer scripts to move a file away when it causes a conflict. System administrators can also use it to override some package's configuration file, or whenever some files (which aren't marked as “conffiles”) need to be preserved by <b>dpkg</b>, when installing a newer version of a package which contains those files.</p> <h2>COMMANDS</h2>
<dl> 
<dt>[<b>--add</b>] <i>file</i></dt> 
<dd>Add a diversion for <i>file</i>. The file is currently not renamed, see <b>--rename</b>.</dd> 
<dt><b>--remove</b> <i>file</i></dt> 
<dd>Remove a diversion for <i>file</i>. The file is currently not renamed, see <b>--rename</b>.</dd> 
<dt><b>--list</b> [<i>glob-pattern</i>]</dt> 
<dd>List all diversions, or ones matching <i>glob-pattern</i>.</dd> 
<dt><b>--listpackage</b> <i>file</i></dt> 
<dd>Print the name of the package that diverts <i>file</i> (since dpkg 1.15.0). Prints LOCAL if <i>file</i> is locally diverted and nothing if <i>file</i> is not diverted.</dd> 
<dt><b>--truename</b> <i>file</i></dt> 
<dd>Print the real name for a diverted file.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--admindir</b> <i>directory</i></dt> 
<dd>Set the administrative directory to <i>directory</i>. Defaults to «<i>/var/lib/dpkg</i>» if <b>DPKG_ADMINDIR</b> has not been set.</dd> 
<dt><b>--instdir</b> <i>directory</i></dt> 
<dd>Set the installation directory, which refers to the directory where packages get installed (since dpkg 1.19.2). Defaults to «<i>/</i>» if <b>DPKG_ROOT</b> has not been set.</dd> 
<dt><b>--root</b> <i>directory</i></dt> 
<dd>Set the root directory to <b>directory</b>, which sets the installation directory to «<i>directory</i>» and the administrative directory to «<i>directory</i><b>/var/lib/dpkg</b>» (since dpkg 1.19.2) if <b>DPKG_ROOT</b> has not been set.</dd> 
<dt><b>--divert</b> <i>divert-to</i></dt> 
<dd><i>divert-to</i> is the location where the versions of <i>file</i>, as provided by other packages, will be diverted.</dd> 
<dt><b>--local</b></dt> 
<dd>Specifies that all packages' versions of this file are diverted. This means, that there are no exceptions, and whatever package is installed, the file is diverted. This can be used by an admin to install a locally modified version.</dd> 
<dt><b>--package</b> <i>package</i></dt> 
<dd><i>package</i> is the name of a package whose copy of <i>file</i> will not be diverted. i.e. <i>file</i> will be diverted for all packages except <i>package</i>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet mode, i.e. no verbose output.</dd> 
<dt><b>--rename</b></dt> 
<dd>Actually move the file aside (or back). <b>dpkg-divert</b> will abort operation in case the destination file already exists. This is the common behavior used for diversions of files from the non-<b>Essential</b> package set (see <b>--no-rename</b> for more details).</dd> 
<dt><b>--no-rename</b></dt> 
<dd>Specifies that the file should not be renamed while adding or removing the diversion into the database (since dpkg 1.19.1). This is intended for diversions of files from the <b>Essential</b> package set, where the temporary disappearance of the original file is not acceptable, as it can render the system non-functional. This is the default behavior, which will change once there are no known users, but not before the dpkg 1.23.x release cycle.</dd> 
<dt><b>--test</b></dt> 
<dd>Test mode, i.e. don't actually perform any changes, just demonstrate.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The requested action was successfully performed.</dd> 
<dt><b>2</b></dt> 
<dd>Fatal or unrecoverable error due to invalid command-line usage, or interactions with the system, such as accesses to the database, memory allocations, etc.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DPKG_ROOT</b></dt> 
<dd>If set and the <b>--instdir</b> or <b>--root</b> options have not been specified, it will be used as the filesystem root directory (since dpkg 1.19.2).</dd> 
<dt><b>DPKG_ADMINDIR</b></dt> 
<dd>If set and the <b>--admindir</b> or <b>--root</b> options have not been specified, it will be used as the <b>dpkg</b> data directory.</dd> 
<dt><b>DPKG_MAINTSCRIPT_PACKAGE</b></dt> 
<dd>If set and the <b>--local</b> and <b>--package</b> options have not been specified, <b>dpkg-divert</b> will use it as the package name.</dd> 
<dt><b>DPKG_DEBUG</b></dt> 
<dd>Sets the debug mask (since dpkg 1.21.10) from an octal value. The currently accepted flags are described in the <b>dpkg --debug</b> option, but not all these flags might have an effect on this program.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.22.7). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/lib/dpkg/diversions</i></dt> 
<dd>File which contains the current list of diversions of the system. It is located in the <b>dpkg</b> administration directory, along with other files important to <b>dpkg</b>, such as <i>status</i> or <i>available</i>. <p><b>Note</b>: <b>dpkg-divert</b> preserves the old copy of this file, with extension <i>-old</i>, before replacing it with the new one.</p> </dd>
</dl> <h2>NOTES</h2>
<p>When adding, default is <b>--local</b> and <b>--divert</b> <i>original</i><b>.distrib</b>. When removing, <b>--package</b> or <b>--local</b> and <b>--divert</b> must match if specified.</p>
<p>Directories can't be diverted with <b>dpkg-divert</b>.</p>
<p>Care should be taken when diverting shared libraries, <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8) creates a symbolic link based on the DT_SONAME field embedded in the library. Because <b>ldconfig</b> does not honor diverts (only <b>dpkg</b> does), the symlink may end up pointing at the diverted library, if a diverted library has the same SONAME as the undiverted one.</p> <h2>EXAMPLES</h2>
<p>To divert all copies of a <i>/usr/bin/example</i> to <i>/usr/bin/example.foo</i>, i.e. directs all packages providing <i>/usr/bin/example</i> to install it as <i>/usr/bin/example.foo</i>, performing the rename if required:</p>

<pre> dpkg-divert --divert /usr/bin/example.foo --rename /usr/bin/example
</pre>
<p>To remove that diversion:</p>

<pre> dpkg-divert --rename --remove /usr/bin/example
</pre>
<p>To divert any package trying to install <i>/usr/bin/example</i> to <i>/usr/bin/example.foo</i>, except your own <i>wibble</i> package:</p>

<pre> dpkg-divert --package wibble --divert /usr/bin/example.foo \
    --rename /usr/bin/example
</pre>
<p>To remove that diversion:</p>

<pre> dpkg-divert --package wibble --rename --remove /usr/bin/example
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p>
