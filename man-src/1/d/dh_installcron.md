---

title: "dh_installcron(1)"
name: "dh_installcron"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installcron/"
description: "dh_installcron – install cron scripts into etc/cron.*"
---

<p>dh_installcron – install cron scripts into etc/cron.*</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installcron [debhelper options] [--name=name]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installcron</b> is a debhelper program that is responsible for installing cron scripts.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.cron.daily</dt> 
 
<dt>debian/<i>package</i>.cron.weekly</dt> 
 
<dt>debian/<i>package</i>.cron.monthly</dt> 
 
<dt>debian/<i>package</i>.cron.yearly</dt> 
 
<dt>debian/<i>package</i>.cron.hourly</dt> 
 
<dt>debian/<i>package</i>.cron.d</dt> 
<dd>Installed into the appropriate <i>etc/cron.*/</i> directory in the package build directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>Look for files named <i>debian/package.name.cron.*</i> and install them as <i>etc/cron.*/name</i>, instead of using the usual files and installing them as the package name.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
