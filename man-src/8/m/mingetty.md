---

title: "mingetty(8)"
name: "mingetty"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mingetty/"
description: "mingetty – minimal getty for consoles"
---

<p>mingetty – minimal getty for consoles</p> <h2>SYNOPSIS</h2>
<pre><code>mingetty [--noclear] [--nonewline] [--noissue] [--nohangup] [--nohostname] [--long-hostname] [--loginprog=/bin/login] [--nice=10] [--delay=5] [--chdir=/home] [--chroot=/chroot] [--autologin username] [--loginpause] tty</code></pre><h2>DESCRIPTION</h2>
<p><b>mingetty</b> is a minimal getty for use on virtual consoles. Unlike <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8), <b>mingetty</b> is not suitable for serial lines. I recommend using <b><a href="/docs/linux/man/8-mgetty/">mgetty</a></b>(8) for this purpose.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--noclear</b></dt> 
<dd>Do not clear the screen before prompting for the login name (the screen is normally cleared).</dd> 
<dt><b>--nonewline</b></dt> 
<dd>Do not print a newline before writing out /etc/issue.</dd> 
<dt><b>--noissue</b></dt> 
<dd>Do not output /etc/issue.</dd> 
<dt><b>--nohangup</b></dt> 
<dd>Do not call vhangup() to disable writing to this tty by other applications.</dd> 
<dt><b>--nohostname</b></dt> 
<dd>Do not print the hostname before the login prompt.</dd> 
<dt><b>--long-hostname</b></dt> 
<dd>By default the hostname is only printed until the first dot. With this option enabled, the full text from gethostname() is shown.</dd> 
<dt><b>--loginprog /bin/login</b></dt> 
<dd>Change the login app.</dd> 
<dt><b>--nice 10</b></dt> 
<dd>Change the priority by calling nice().</dd> 
<dt><b>--delay 5</b></dt> 
<dd>Sleep this many seconds after startup of mingetty.</dd> 
<dt><b>--chdir /home</b></dt> 
<dd>Change into this directory before calling the login prog.</dd> 
<dt><b>--chroot /chroot</b></dt> 
<dd>Call chroot() with this directory name.</dd> 
<dt><b>--autologin username</b></dt> 
<dd>Log the specified user automatically in without asking for a login name and password. Check the -f option from <b>/bin/login</b> for this.</dd> 
<dt><b>--loginpause</b></dt> 
<dd>Wait for any key before dropping to the login prompt. Can be combined with <b>--autologin</b> to save memory by lazily spawning shells.</dd>
</dl> <h2>ISSUE ESCAPES</h2>
<p><b>mingetty</b> recognizes the following escapes sequences which might be embedded in the <i>/etc/issue</i> file:</p>
<dl> 
<dt><b>\d</b></dt> 
<dd>insert current day (localtime),</dd> 
<dt><b>\l</b></dt> 
<dd>insert line on which <b>mingetty</b> is running,</dd> 
<dt><b>\m</b></dt> 
<dd>inserts machine architecture (uname -m),</dd> 
<dt><b>\n</b></dt> 
<dd>inserts machine's network node hostname (uname -n),</dd> 
<dt><b>\o</b></dt> 
<dd>inserts domain name,</dd> 
<dt><b>\r</b></dt> 
<dd>inserts operating system release (uname -r),</dd> 
<dt><b>\t</b></dt> 
<dd>insert current time (localtime),</dd> 
<dt><b>\s</b></dt> 
<dd>inserts operating system name,</dd> 
<dt><b>\u</b></dt> 
<dd>resp. <b>\U</b> the current number of users which are currently logged in. \U inserts &quot;<i>n</i> users&quot;, where as \u only inserts &quot;<i>n</i>&quot;.</dd> 
<dt><b>\v</b></dt> 
<dd>inserts operating system version (uname -v).</dd>
</dl> <h2>EXAMPLE</h2>
<p>&quot;<b>Linux eos i386 #1 Tue Mar 19 21:54:09 MET 1996</b>&quot; was produced by putting &quot;<b>\s \n \m \v</b>&quot; into <i>/etc/issue</i>.</p> <h2>FILES</h2>
<p><i>/etc/issue</i>, <i>/var/run/utmp</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mgetty/">mgetty</a></b>(8), <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Copyright © 1996 Florian La Roche &lt;laroche@redhat.com&gt;. Man-page written by David Frey &lt;David.Frey@eos.lugs.ch&gt; and Florian La Roche.</p>
