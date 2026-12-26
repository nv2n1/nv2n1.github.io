---

title: "dh_installwm(1)"
name: "dh_installwm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installwm/"
description: "dh_installwm – register a window manager"
---

<p>dh_installwm – register a window manager</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installwm [debhelper options] [-n] [--priority=n] [wm ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installwm</b> is a debhelper program that is responsible for generating the <i>postinst</i> and <i>prerm</i> commands that register a window manager with <b>update-alternatives</b>(8). The window manager's man page is also registered as a slave symlink (in v6 mode and up). It must be installed in <i>usr/share/man/man1/</i> in the package build directory prior to calling <b>dh_installwm</b>. In compat 9 and earlier, the manpage was optional.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.wm</dt> 
<dd>List window manager programs to register. <p>Supports substitution variables in compat 13 and later as documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--priority=</b><i>n</i></dt> 
<dd>Set the priority of the window manager. Default is 20, which is too low for most window managers; see the Debian Policy document for instructions on calculating the correct value.</dd> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>prerm</i> scripts. Turns this command into a no-op.</dd> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Modify scripts for window managers specified by command line parameters in ALL packages acted on, not just the first.</dd> 
<dt><i>wm</i> ...</dt> 
<dd>Window manager programs to register.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
