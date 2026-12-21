---

title: "ucfr(1)"
name: "ucfr"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ucfr/"
description: "ucfr – Update Configuration File Registry: associate packages with configuration files"
---

<p>ucfr – Update Configuration File Registry: associate packages with configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>ucfr [options] &lt;Package&gt; &lt;Path to
    configuration file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Where <i>Package</i> is the package associated with the configuration file (and, in some sense, its owner), and <i>Path to configuration file</i> is the full path to the location (usually under /etc) where the configuration file lives, and is potentially modified by the end user. Please note that usually this means that we register actual files, and not symbolic links to files. <b>ucfr</b> will follow symbolic links and register the real file, and not the symbolic link.</p>
<p>This script maintains an association between configuration files and packages, and is meant to help provide facilities that <i>dpkg</i> provides conffiles for configuration files and not shipped in a <b>Debian</b> package, but handled by the postinst by <i>ucf</i> instead. This script is idempotent, associating a package to a file multiple times is not an error. It is normally an error to try to associate a file which is already associated with another package, but this can be overridden by using the <i>--force</i> option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print a short usage message</dd> 
<dt><b>-n, --no-action</b></dt> 
<dd>Dry run. Print the actions that would be taken if the script is invoked, but take no action.</dd> 
<dt><b>-d [n], --debug [n]</b></dt> 
<dd>Set the debug level to the (optional) level <i>n</i> (n defaults to 1). This turns on copious debugging information.</dd> 
<dt><b>-p, --purge</b></dt> 
<dd>Removes all vestiges of the association between the named package and the configuration file from the registry. The association must already exist; if the configuration file is associated with some other package, an error happens, unless the option <i>--force</i> is also given. In that case, the any associations for the configuration file are removed from the registry, whether or not the package name matches. This action is idempotent, asking for an association to be purged multiple times does not result in an error, since attempting to remove an non-existent association is silently ignored unless the <i>--verbose</i> option is used (in which case it just issues a diagnostic).</dd> 
<dt><b>--root /path/to/chroot</b></dt> 
<dd>Sets the root directory. Defaults to the value of the <b>DPKG_ROOT</b> environment variable if it is exported non-empty and &quot;/&quot; otherwise. The path passed as <i>Path to configuration file</i> will be prefixed with the path given by this option. The default state directory path <i>/var/lib/ucf</i> will be prefixed with the path from this option. Passing the state directory path explicitly via --state-dir or the UCF_STATE_DIR environment variable will not receive this prefix. Lastly, with this option set, configuration settings will be read from <i>/etc/ucf.conf</i> in the given chroot path.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Make the script be very verbose about setting internal variables.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>This option forces operations requested even if the configuration file in consideration is owned by another package. This allows a package to <i>hijack</i> a configuration file from another package, or to purge the association between the file and some other package in the registry.</dd> 
<dt><b>--state-dir /path/to/dir</b></dt> 
<dd>Set the state directory to /path/to/dir instead of the default <i>/var/lib/ucf</i>. Used mostly for testing.</dd>
</dl> <h2>USAGE</h2>
<p>The most common case usage is pretty simple: a single line invocation in the postinst on configure, and another single line in the postrm to tell <b>ucfr</b> to forget about the association with the configuration file on purge (using the --purge option) is all that is needed (assuming ucfr is still on the system).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>When the <b>DPKG_ROOT</b> variable is set and not empty, ucfr will operate on the chroot in the path provided by this environment variable. See the --root option for details.</p> <h2>FILES</h2>
<p><i>/var/lib/ucf/registry</i>, and <i>/var/lib/ucf/registry.X</i>, where <i>X</i> is a small integer, where previous versions of the registry are stored.</p>
<p><i>/etc/ucf.conf</i></p> <h2>EXAMPLES</h2>
<p>If the package <i>foo</i> wants to use ucfr to associate itself with a configuration file <i>foo.conf</i>, a simple invocation of ucfr in the postinst file is all that is needed:</p>
<p><b>ucfr</b> <i>foo</i> <i>/etc/foo.conf</i></p>
<p>On purge, one should tell ucf to forget about the file (see detailed examples in /usr/share/doc/ucf/examples):</p>
<p><b>ucfr</b> <i>--purge</i> <i>foo</i> <i>/etc/foo.conf</i></p>
<p>If you want to remove all the conf files for a given package <i>foo</i>, the simplest way is to use <b>ucfq</b>. For example</p>
<p><b>ucfq</b> <i>-w</i> <i>foo |</i> <b>cut</b> <i>-d : -f 1 |</i> <b>while read</b> <i>cfile ;</i> <b>do</b> <b>ucfr</b> <i>-v $cfile ;</i> <b>done</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ucf/">ucf</a></b>(1), ucf.conf<b>(5).</b></p> <h2>AUTHOR</h2>
<p>This manual page was written Manoj Srivastava &lt;srivasta@debian.org&gt;, for the Debian GNU/Linux system.</p>
