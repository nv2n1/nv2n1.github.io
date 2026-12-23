---

title: "sessreg(1)"
name: "sessreg"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sessreg/"
description: "sessreg – manage utmpx/wtmpx entries for non-init clients"
---

<p>sessreg – manage utmpx/wtmpx entries for non-init clients</p> <h2>SYNOPSIS</h2>
<pre><code>sessreg [-w wtmpx-file] [-u utmpx-file] [-L
    lastlog-file] [-l line-name] [-h host-name] [-s
    slot-number] [-x Xservers-file] [-t ttys-file] [-V]
    [-a] [-d] user-name</code></pre><h2>DESCRIPTION</h2>
<p><i>Sessreg</i> is a simple program for managing utmpx/wtmpx and lastlog entries for xdm sessions.</p>
<p>This version of <i>sessreg</i> is built using the modern POSIX <b><a href="/docs/linux/man/3-pututxline/">pututxline</a></b>(3c) interfaces, which no longer require the slot-number, ttys-file, or Xservers-file mappings. For compatibility with older versions and other operating systems, the <b>-s</b>, <b>-t</b>, and <b>-x</b> flags are accepted, but ignored.</p> <h2>USAGE</h2>
<p>In Xstartup, place a call like:</p>
<pre>       sessreg -a -l $DISPLAY -x /etc/X11/xdm/Xservers $USER
</pre>
<p>and in Xreset:</p>
<pre>       sessreg -d -l $DISPLAY -x /etc/X11/xdm/Xservers $USER</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> <i>wtmpx-file</i></dt> 
<dd>This specifies an alternate wtmpx file, instead of <b>/var/log/wtmp</b>. The special name &quot;none&quot; disables writing records to the wtmpx file.</dd> 
<dt><b>-u</b> <i>utmpx-file</i></dt> 
<dd>This specifies an alternate utmpx file, instead of <b>/var/run/utmp</b>. The special name &quot;none&quot; disables writing records to the utmpx file.</dd> 
<dt><b>-L</b> <i>lastlog-file</i></dt> 
<dd>This specifies an alternate lastlog file, instead of <b>/var/log/lastlog</b>, if the platform supports lastlog files. The special name &quot;none&quot; disables writing records to the lastlog file.</dd> 
<dt><b>-l</b> <i>line-name</i></dt> 
<dd>This describes the &quot;line&quot; name of the entry. For terminal sessions, this is the final pathname segment of the terminal device filename (e.g. ttyd0). For X sessions, it should probably be the local display name given to the users session (e.g. :0). If none is specified, the terminal name will be determined with <a href="/docs/linux/man/3-ttyname/">ttyname</a>(3) and stripped of leading components.</dd> 
<dt><b>-h</b> <i>host-name</i></dt> 
<dd>This is set to indicate that the session was initiated from a remote host. In typical xdm usage, this options is not used.</dd> 
<dt><b>-s</b> <i>slot-number</i></dt> 
<dd>This option is accepted for compatibility, but does nothing in this version of <i>sessreg</i>.</dd> 
<dt><b>-x</b> <i>Xservers-file</i></dt> 
<dd>This option is accepted for compatibility, but does nothing in this version of <i>sessreg</i>.</dd> 
<dt><b>-t</b> <i>ttys-file</i></dt> 
<dd>This option is accepted for compatibility, but does nothing in this version of <i>sessreg</i>.</dd> 
<dt><b>-V</b></dt> 
<dd>This option causes the command to print its version and exit.</dd> 
<dt><b>-a</b></dt> 
<dd>This session should be added to utmpx/wtmpx.</dd> 
<dt><b>-d</b></dt> 
<dd>This session should be deleted from utmpx/wtmpx. One of -a/-d must be specified.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xdm/">xdm</a></b>(1), <b><a href="/docs/linux/man/5-utmpx/">utmpx</a></b>(5), <b>wtmpx</b>(5)</p> <h2>AUTHOR</h2>
<p>Keith Packard, MIT X Consortium</p>
