---

title: "byobu-launcher-install(1)"
name: "byobu-launcher-install"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byobu-launcher-install/"
description: "byobu-launcher-install – Byobu Launcher installation utility"
---

<p>byobu-launcher-install – Byobu Launcher installation utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>byobu-launcher-install [-n|--no-logout]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-byobu-launcher-install/">byobu-launcher-install</a></b>(1) is a simple utilty that will add a line to your <i>$HOME/.profile</i> file which launches <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1) any time you login through <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) or on a <b><a href="/docs/linux/man/4-console/">console</a></b>(4).</p>
<p>By default, when users detach from the <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1) session they will also logout. Users can change this behavior by adding the [-n|--no-logout] option when they run <b><a href="/docs/linux/man/1-byobu-launcher-install/">byobu-launcher-install</a></b>(1).</p>
<p>You can disable this behavior entirely at any time with the <b>byobu-launcher-uninstall</b><b>(1) utility.</b></p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/4-console/">console</a></b>(4), <b><a href="/docs/linux/man/1-byobu-launcher-uninstall/">byobu-launcher-uninstall</a></b>(1)</dt> 
 
<dt><i>https://byobu.org</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage and the utility were written by Dustin Kirkland &lt;kirkland@byobu.org&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>The complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i> on Debian/Ubuntu systems, or in <i>/usr/share/doc/fedora-release-*/GPL</i> on Fedora systems, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
