---
title: "dpkg-checkdeps(1)"
name: "dpkg-checkdeps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-checkdeps/"
description: "dpkg-checkdeps.rb – Utility to check deb dependency"
---

<p>dpkg-checkdeps.rb – Utility to check deb dependency</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-checkdeps.rb [opts] debfile ...
dpkg-checkdeps.rb [opts] --from packages pkgname...
dpkg-checkdeps.rb [opts] --from --all
dpkg-checkdeps.rb [opts] --check pkgname...
opts: --to packages
--arch arch
--verbose
-q</code></pre><h2>DESCRIPTION</h2>
<p><i>dpkg-checkdeps.rb</i> checks deb dependency problems when specified deb packages are installed in the target packages list.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b><i> packages-file</i></dt> 
 
<dt><b>--to</b><i> packages-file</i></dt> 
<dd>Specify target <i>packages-file</i>. If this option is used multiple times, packages lists are appended. If no <b>-t</b> option specified, default is current installed packages list, that is, /var/lib/dpkg/status.</dd> 
<dt><b>-f</b><i> packages-file</i></dt> 
 
<dt><b>--from</b><i> packages-file</i></dt> 
<dd>Specify source <i>packages-file</i>. If this option is used multiple times, packages lists are appended. If you use this option, you can select packages by <i>package-name</i>, or all of them by <b>--all</b> option.</dd> 
<dt><b>-A</b></dt> 
 
<dt><b>--all</b></dt> 
<dd>Select all packages in source <i>packages-file</i>. You must use this option with <b>--from</b> option.</dd> 
<dt><b>-a</b><i> arch</i></dt> 
 
<dt><b>--arch</b><i> arch</i></dt> 
<dd>Specify acceptable <i>arch</i> in <i>packages-file</i>. Default is installation_architecture of dpkg.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--check</b></dt> 
<dd>Check selected packages are satisfied by all packages in target <i>packages</i>.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display some help.</dd>
</dl> <h2>EXAMPLES</h2><p> % dpkg-checkdeps.rb --arch alpha 	--to '*/binary-$ARCH/Packages' --from ../proposed-updates/Packages' --all</p>
<p> <br/> % dpkg-checkdeps.rb --to '*/binary-$ARCH/Packages' --check libc6</p>
 <h2>BUGS</h2>
<p>There are probably tons of bugs in this program.</p>
<p>This checks only depends, recommends and suggests, doesn't check pre-depends and conflicts, yet.</p>
<p>This program comes with no warranties. If running this program causes fire and brimstone to rain down upon the earth, you will be on our own.</p>
 <h2>AUTHOR</h2>
<p>Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;.</p>
