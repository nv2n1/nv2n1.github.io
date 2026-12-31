---

title: "yum-debug-restore(1)"
name: "yum-debug-restore"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yum-debug-restore/"
description: "yum-debug-restore – redirecting to DNF debug Plugin"
---

<p>yum-debug-restore – redirecting to DNF debug Plugin</p> <h2>DESCRIPTION</h2>
<p>The plugin provides two dnf commands:</p> <dl> 
<dt><b><b>debug-dump</b></b></dt> 
<dd>Writes system RPM configuration to a dump file</dd> 
<dt><b><b>debug-restore</b></b></dt> 
<dd>Restore the installed packages to the versions written in the dump file. By default, it does not remove already installed versions of install-only packages and only marks those versions that are mentioned in the dump file for installation. The final decision on which versions to keep on the system is left to dnf and can be fine-tuned using the <i>installonly_limit</i> (see <b><a href="/docs/linux/man/5-dnf-conf/">dnf.conf</a>(5)</b>) configuration option.</dd>
</dl><p><b>Note:</b></p> <p>DNF and Yum debug files are not compatible and thus can’t be used by the other program.</p><h2>SYNOPSIS</h2>
<p>dnf debug-dump [--norepos] [&lt;filename&gt;]</p><p>dnf debug-restore [--output] [--install-latest] [--ignore-arch] [--filter-types = [install,remove,replace]] &lt;filename&gt;</p><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;filename&gt;</b></b></dt> 
<dd>File to write dump to or read from.</dd>
</dl><h2>OPTIONS</h2>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p>
<p><b>dnf debug-dump</b></p> <dl> 
<dt><b><b>--norepos</b></b></dt> 
<dd>Do not dump content of enabled repos.</dd>
</dl><p><b>dnf debug-restore</b></p> <dl> 
<dt><b><b>--filter-types=[install,remove,replace]</b></b></dt> 
<dd>Limit package changes to specified type.</dd> 
<dt><b><b>--ignore-arch</b></b></dt> 
<dd>When installing package ignore architecture and install missing packages matching the name, epoch, version and release.</dd> 
<dt><b><b>--install-latest</b></b></dt> 
<dd>When installing use the latest package of the same name and architecture.</dd> 
<dt><b><b>--output</b></b></dt> 
<dd>Only output list of packages which will be installed or removed. No actuall changes are done.</dd> 
<dt><b><b>--remove-installonly</b></b></dt> 
<dd>Allow removal of install-only packages. Using this option may result in an attempt to remove the running kernel version (in situations when the currently running kernel version is not part of the dump file).</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
