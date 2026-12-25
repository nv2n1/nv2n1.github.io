---

title: "byobu-ctrl-a(1)"
name: "byobu-ctrl-a"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byobu-ctrl-a/"
description: "byobu-ctrl-a – Configure Byobu's ctrl-a behavior"
---

<p>byobu-ctrl-a – Configure Byobu's ctrl-a behavior</p>
 <h2>SYNOPSIS</h2>
<pre><code>byobu-ctrl-a ['screen'|'tmux'] [key]</code></pre><h2>DESCRIPTION</h2>
<p><b>byobu-ctrl-a</b> is an interactive program that allows a user to configure the behavior of the 'ctrl-a' key sequence.</p>
<p>Traditional GNU <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1) uses ctrl-a as its escape character, while GNU <b><a href="/docs/linux/man/1-emacs/">emacs</a></b>(1) uses ctrl-a to move the cursor to the beginning of the line. This conflict has caused unending amounts of grief among Screen, Byobu, and Emacs-mode users.</p>
<p>Thus, this program exists to allow each user to choose the behavior of ctrl-a in their local environment.</p>

<dl> 
<dt><i>https://byobu.org</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage and the utility were written by Dustin Kirkland &lt;kirkland@byobu.org&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>The complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i> on Debian/Ubuntu systems, or in <i>/usr/share/doc/fedora-release-*/GPL</i> on Fedora systems, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
