---

title: "byobu-select-backend(1)"
name: "byobu-select-backend"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byobu-select-backend/"
description: "byobu-select-backend – select your default Byobu backend window manager"
---

<p>byobu-select-backend – select your default Byobu backend window manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>byobu-select-backend [screen|tmux]</code></pre><h2>DESCRIPTION</h2>
<p><b>byobu-select-backend</b> is an application that lists the available Byobu backends and allows you to select your default.</p>
<p>You can select one of either <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1) or <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1) on the command line, or giving no command line parameters, the utility will run interactively.</p>
<p>This utility will only affect which backend is used by default when simply running, <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1). Note that at any time, you can force the backend of a particular session by running the helpers, <b><a href="/docs/linux/man/1-byobu-screen/">byobu-screen</a></b>(1) or <b><a href="/docs/linux/man/1-byobu-tmux/">byobu-tmux</a></b>(1).</p>
 <h2>FILES</h2>
<p><i>~/.byobu/backend</i></p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1), <b><a href="/docs/linux/man/1-byobu-screen/">byobu-screen</a></b>(1), <b><a href="/docs/linux/man/1-byobu-tmux/">byobu-tmux</a></b>(1), <b><a href="/docs/linux/man/1-screen/">screen</a></b>(1), <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1)</dt> 
 
<dt><i>https://byobu.org</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manpage and the utility were written by Dustin Kirkland &lt;kirkland@byobu.org&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>The complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i> on Debian/Ubuntu systems, or in <i>/usr/share/doc/fedora-release-*/GPL</i> on Fedora systems, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
