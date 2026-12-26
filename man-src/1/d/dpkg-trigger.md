---

title: "dpkg-trigger(1)"
name: "dpkg-trigger"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-trigger/"
description: "dpkg-trigger – a package trigger utility"
---

<p>dpkg-trigger – a package trigger utility</p> <h2>SYNOPSIS</h2>
<p>dpkg-trigger [option...] trigger-name</p><p>dpkg-trigger [option...] command</p><h2>DESCRIPTION</h2>
<p><b>dpkg-trigger</b> is a tool to explicitly activate triggers and check for its support on the running <b>dpkg</b>.</p>
<p>This can be used by maintainer scripts in complex and conditional situations where the file triggers, or the declarative <b>activate</b> triggers control file directive, are insufficiently rich. It can also be used for testing and by system administrators (but note that the triggers won't actually be run by <b>dpkg-trigger</b>).</p>
<p>Unrecognized trigger name syntaxes are an error for <b>dpkg-trigger</b>.</p>
<p>This program was introduced in dpkg 1.14.17.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>--check-supported</b></dt> 
<dd>Check if the running <b>dpkg</b> supports triggers (usually called from a postinst). Will exit <b>0</b> if a triggers-capable <b>dpkg</b> has run, or <b>1</b> with an error message to stderr if not. Normally, however, it is better just to activate the desired trigger with <b>dpkg-trigger</b>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--admindir=</b><i>dir</i></dt> 
<dd>Change the location of the <b>dpkg</b> database. Defaults to <i>/var/lib/dpkg</i> if <b>DPKG_ADMINDIR</b> has not been set.</dd> 
<dt><b>--root=</b><i>directory</i></dt> 
<dd>Set the root directory to <i>directory</i>, which sets the administrative directory to «<i>directory</i>/var/lib/dpkg» (since dpkg 1.21.0).</dd> 
<dt><b>--by-package=</b><i>package</i></dt> 
<dd>Override trigger awaiter (normally set by <b>dpkg</b> through the <b>DPKG_MAINTSCRIPT_PACKAGE</b> environment variable of the maintainer scripts, naming the package to which the script belongs, and this will be used by default).</dd> 
<dt><b>--no-await</b></dt> 
<dd>This option arranges that the calling package <i>T</i> (if any) need not await the processing of this trigger; the interested package(s) <i>I</i>, will not be added to <i>T</i>'s trigger processing awaited list and <i>T</i>'s status is unchanged. <i>T</i> may be considered installed even though <i>I</i> may not yet have processed the trigger.</dd> 
<dt><b>--await</b></dt> 
<dd>This option does the inverse of <b>--no-await</b> (since dpkg 1.17.21). If the interested package has declared a “noawait” directive, then this option will not be effective. It is currently the default behavior.</dd> 
<dt><b>--no-act</b></dt> 
<dd>Just test, do not actually change anything.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The requested action was successfully performed. Or a check or assertion command returned true.</dd> 
<dt><b>1</b></dt> 
<dd>A check or assertion command returned false.</dd> 
<dt><b>2</b></dt> 
<dd>Fatal or unrecoverable error due to invalid command-line usage, or interactions with the system, such as accesses to the database, memory allocations, etc.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DPKG_ROOT</b></dt> 
<dd>If set and the <b>--root</b> option has not been specified, it will be used as the filesystem root directory (since dpkg 1.21.0).</dd> 
<dt><b>DPKG_ADMINDIR</b></dt> 
<dd>If set and the <b>--admindir</b> option has not been specified, it will be used as the <b>dpkg</b> data directory.</dd> 
<dt><b>DPKG_DEBUG</b></dt> 
<dd>Sets the debug mask (since dpkg 1.21.10) from an octal value. The currently accepted flags are described in the <b>dpkg --debug</b> option, but not all these flags might have an effect on this program.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.22.7). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/5-deb-triggers/">deb-triggers</a></b>(5), <b>/usr/share/doc/dpkg/spec/triggers.txt</b>.</p>
