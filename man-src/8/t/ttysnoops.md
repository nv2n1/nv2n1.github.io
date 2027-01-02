---
title: "ttysnoops(8)"
name: "ttysnoops"
section: "8"
letter: "t"
url: "/docs/linux/man/8-ttysnoops/"
description: "ttysnoop – snoop on a user's tty"
---

<p><code>ttysnoop</code> – snoop on a user's tty</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ttysnoop</code></td> <td>[<var>pty</var>]</td> </tr>
</table><table> <tr> <td><code>ttysnoops</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>ttysnoop</code> / <code>ttysnoops</code> client-server combo can be used to snoop (watch) on a user's login tty. The server (<code>ttysnoops</code>) is usually started by <a href="/docs/linux/man/8-getty/">getty</a>(8) or telnetd(8) and reads the file <code>/etc/snooptab</code> to find out which tty's should be cloned and which programs to run on them (usually /bin/login). A tty may be snooped through a pre-determined (ie. fixed) device, or through a dynamically allocated pseudo-tty (pty). This is also specified in the <code>/etc/snooptab</code> file. To connect to the pty, the client <code>ttysnoop</code> should be used. The available pseudo terminals <i>pty</i> are present as sockets in the directory <i>/var/spool/ttysnoop/</i>.</p> <h3>Format of /etc/snooptab</h3>
<p>The <code>/etc/snooptab</code> file may contain comment lines (starting with a '#'), empty lines, or entries for tty's that should be snooped upon. The format of such an entry is as follows:</p> <pre>tty   snoop-device   type   program</pre> <p>where tty is the leaf-name of the tty that should be snooped upon (eg. ttyS2, not /dev/ttyS2) OR the wildcard '*', which matches ANY tty. snoop-device is the device through which tty should be snooped (eg. /dev/tty8) OR the literal constant &quot;socket&quot;. The latter is used to tell ttysnoops that the snoop-device will be a dynamically allocated pty. type specifies the type of program that should be run, currently recognized types are &quot;init&quot;, &quot;user&quot; and &quot;login&quot; although the former two aren't really needed. Finally, program is the full pathname to the program to run when ttysnoops has cloned tty onto snoop-device.</p> <h2>EXAMPLE</h2>
<p>The following example /etc/snooptab file should illustrate the typical use of ttysnoop / ttysnoops:</p> <pre> #
 # example /etc/snooptab
 #
 ttyS0    /dev/tty7    login    /bin/login
 ttyS1    /dev/tty8    login    /bin/login
 #
 # the wildcard tty should always be the last one in the file
 #
 *        socket       login    /bin/login
 #
 # example end
 #</pre> <p>With the above example, whenever a user logs in on /dev/ttyS0 or /dev/ttyS1, either tty will be snooped through /dev/tty7 or /dev/tty8 respectively. Any other tty's will be snooped through a pty that will be allocated at the time of login. The system-administrator can then run ttysnoop <var>pty</var> to snoop through the pty. Note that it is up to the system-administrator to setup getty and/or telnetd so that they execute ttysnoops instead of /bin/login.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-getty/">getty</a>(8), telnetd(8)</p> <h2>FILES</h2>
<p>/etc/snooptab</p> <h2>BUGS</h2>
<p>The program is unable to do any terminal control-code translations for the original tty and the snoop-device. I doubt it will ever do this.</p> <h2>AUTHOR</h2>
<p>Carl Declerck, carl@miskatonic.inbe.net</p>
