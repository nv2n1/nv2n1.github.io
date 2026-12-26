---

title: "dpkg-statoverride(1)"
name: "dpkg-statoverride"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-statoverride/"
description: "dpkg-statoverride – override ownership and mode of files"
---

<p>dpkg-statoverride – override ownership and mode of files</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-statoverride [option...] command</code></pre><h2>DESCRIPTION</h2>
<p>“<b>stat overrides</b>” are a way to tell <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) to use a different owner or mode for a path when a package is installed (this applies to any filesystem object that <b>dpkg</b> handles, including directories, devices, etc.). This can be used to force programs that are normally setuid to be install without a setuid flag, or only executable by a certain group.</p>
<p><b>dpkg-statoverride</b> is a utility to manage the list of stat overrides. It has three basic functions: adding, removing and listing overrides.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>--add</b> <i>user group mode path</i></dt> 
<dd>Add an override for <i>path</i>. <i>path</i> does not need to exist nor be known to <b>dpkg</b> when this command is used; the override will be stored and used later. Users and groups can be specified by their name (for example <b>root</b> or <b>nobody</b>), or by their number by prepending the number with a ‘<b>#</b>’ (for example <b>#0</b> or <b>#65534</b>). The <i>mode</i> needs to be specified in octal. <p>If <b>--update</b> is specified and <i>path</i> exists, it is immediately set to the new owner and mode.</p> </dd> 
<dt><b>--remove</b> <i>path</i></dt> 
<dd>Remove an override for <i>path</i>, the status of <i>path</i> is left unchanged by this command.</dd> 
<dt><b>--list</b> [<i>glob-pattern</i>]</dt> 
<dd>List all overrides. If a glob pattern is specified restrict the output to overrides which match the glob.</dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--force-help</b></dt> 
<dd>Give help about the <b>--force-</b><i>thing</i> options (since dpkg 1.19.5).</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--admindir</b> <i>directory</i></dt> 
<dd>Set the administrative directory to <i>directory</i>. This is where the <i>statoverride</i> file is stored. Defaults to «<i>/var/lib/dpkg</i>» if <b>DPKG_ADMINDIR</b> has not been set.</dd> 
<dt><b>--instdir</b> <i>directory</i></dt> 
<dd>Set the installation directory, which refers to the directory where packages get installed (since dpkg 1.19.2). Defaults to «<i>/</i>» if <b>DPKG_ROOT</b> has not been set.</dd> 
<dt><b>--root</b> <i>directory</i></dt> 
<dd>Set the root directory to <b>directory</b>, which sets the installation directory to «<i>directory</i>» and the administrative directory to «<i>directory</i><b>/var/lib/dpkg</b>» (since dpkg 1.19.2) if <b>DPKG_ROOT</b> has not been set.</dd> 
<dt><b>--force-</b><i>things</i></dt> 
 
<dt><b>--no-force-</b><i>things</i>, <b>--refuse-</b><i>things</i></dt> 
<dd>Force or refuse (<b>no-force</b> and <b>refuse</b> mean the same thing) to do some things (since dpkg 1.19.5). <i>things</i> is a comma separated list of things specified below. <b>--force-help</b> displays a message describing them. Things marked with (*) are forced by default. <p><b>Warning</b>: These options are mostly intended to be used by experts only. Using them without fully understanding their effects may break your whole system.</p> </dd>
</dl> <dl> 
<dt><b>all</b>:</dt> 
<dd>Turns on (or off) all force options.</dd> 
<dt><b>statoverride-add</b>:</dt> 
<dd>Overwrite an existing stat override when adding it (since dpkg 1.19.5).</dd> 
<dt><b>statoverride-remove</b>:</dt> 
<dd>Ignore a missing stat override when removing it (since dpkg 1.19.5).</dd> 
<dt><b>security-mac</b>(*):</dt> 
<dd>Use platform-specific Mandatory Access Controls (MAC) based security when installing files into the filesystem (since dpkg 1.19.5). On Linux systems the implementation uses SELinux.</dd> 
<dt><b>not-root</b>:</dt> 
<dd>Try to (de)install things even when not root (since dpkg 1.21.8).</dd>
</dl> 
<dl> 
<dt><b>--force</b></dt> 
<dd>Force an action, even if a sanity check would otherwise prohibit it. This is necessary to override an existing override. This option is deprecated (since dpkg 1.19.5), it is replaced by <b>--force-all</b>.</dd> 
<dt><b>--update</b></dt> 
<dd>Immediately try to change the <i>path</i> to the new owner and mode if it exists.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Be less verbose about what we do.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The requested action was successfully performed.</dd> 
<dt><b>1</b></dt> 
<dd>For <b>--list</b>, if there are no overrides or none match the supplied glob.</dd> 
<dt><b>2</b></dt> 
<dd>Fatal or unrecoverable error due to invalid command-line usage, or interactions with the system, such as accesses to the database, memory allocations, etc.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DPKG_ROOT</b></dt> 
<dd>If set and the <b>--instdir</b> or <b>--root</b> options have not been specified, it will be used as the filesystem root directory (since dpkg 1.19.2).</dd> 
<dt><b>DPKG_ADMINDIR</b></dt> 
<dd>If set and the <b>--admindir</b> or <b>--root</b> options have not been specified, it will be used as the <b>dpkg</b> data directory.</dd> 
<dt><b>DPKG_DEBUG</b></dt> 
<dd>Sets the debug mask (since dpkg 1.21.10) from an octal value. The currently accepted flags are described in the <b>dpkg --debug</b> option, but not all these flags might have an effect on this program.</dd> 
<dt><b>DPKG_FORCE</b></dt> 
<dd>If set and none of the <b>--force-</b><i>...</i> options have been specified, it will be used as the force options to use (since dpkg 1.19.5).</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.22.7). The accepted values are: <b>0</b> and <b>1</b> (default).</dd> 
<dt><b>DPKG_PATH_PASSWD</b></dt> 
<dd>Sets the pathname for the system <i>passwd</i> file. This path is relative to the <b>--root</b> directory. The default is <i>/etc/passwd</i>. <p>Since dpkg 1.22.16.</p> </dd> 
<dt><b>DPKG_PATH_GROUP</b></dt> 
<dd>Sets the pathname for the system <i>group</i> file. This path is relative to the <b>--root</b> directory. The default is <i>/etc/group</i>. <p>Since dpkg 1.22.16.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/var/lib/dpkg/statoverride</i></dt> 
<dd>File which contains the current list of stat overrides of the system. It is located in the <b>dpkg</b> administration directory, along with other files important to <b>dpkg</b>, such as <i>status</i> or <i>available</i>. <p><b>Note</b>: <b>dpkg-statoverride</b> preserves the old copy of this file, with extension “-old”, before replacing it with the new one.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p>
