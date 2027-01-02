---
title: "fgetty(8)"
name: "fgetty"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fgetty/"
description: "fgetty – a small getty for linux"
---

<p>fgetty – a small getty for linux</p> <h2>SYNOPSIS</h2>
<pre><code>fgetty tty [--noclear] [--long-hostname]</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>fgetty</b> is normally invoked by <i><a href="/docs/linux/man/8-init/">init</a>(8)</i>, opens a tty port, prompts for a login name and invokes the /bin/login command.</p> <h2>OPTIONS</h2>
<p><b>--noclear</b> makes fgetty not clear the screen before displaying the login prompt.</p>
<p><b>--long-hostname</b> makes fgetty display the full hostname in the login prompt.</p> <h2>FILES</h2>
<table> <tr> <td>/etc/issue</td> <td> printed before the login prompt</td> </tr> <tr> <td>/etc/inittab</td> <td> <i><a href="/docs/linux/man/8-init/">init</a></i>(8) configuration file</td> </tr> <tr> <td>/var/run/utmp</td> <td> the system status file</td> </tr>
</table> <h2>ISSUE ESCAPES</h2>
<p>The issue-file (<i>/etc/issue</i> or the file may contain certain escape codes to display the system name, date and time etc. All escape codes consist of a backslash (\) immediately followed by one of the letters explained below.</p>
<dl> 
<dt>d</dt> 
<dd>the current date. (eg: 2002-01-19)</dd> 
<dt>s</dt> 
<dd>the system name, the name of the operating system. (eg: Linux)</dd> 
<dt>l</dt> 
<dd>the name of the current tty line. (eg: tty3)</dd> 
<dt>m</dt> 
<dd>the architecture identifier of the machine (eg: i586)</dd> 
<dt>n</dt> 
<dd>the nodename of the machine, also known as the hostname. (eg: sirius)</dd> 
<dt>o</dt> 
<dd>the domainname of the machine. (eg: (none))</dd> 
<dt>r</dt> 
<dd>the release number of the OS. (eg: 2.4.3-i)</dd> 
<dt>t</dt> 
<dd>the current time. (eg: 14:51:51)</dd> 
<dt>u</dt> 
<dd>the number of current users logged in. (eg: 4)</dd> 
<dt>U</dt> 
<dd>the string &quot;1 user&quot; or &quot;&lt;n&gt; users&quot;, where &lt;n&gt; is the number of current users logged in. (eg: 4 users)</dd> 
<dt>v</dt> 
<dd>Insert the version of the OS. (eg: #2 Fre Jan 18 23:05:45 CET 2002)</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<table> <tr> <td>HOST</td> <td> is set to your hostname</td> </tr> <tr> <td>TERM</td> <td> is set to linux</td> </tr> <tr> <td>TTY</td> <td> is set to the current tty line</td> </tr>
</table> <h2>RETURN VALUES</h2>
<table> <tr> <td><b>1</b> </td> <td>could not chown/chmod tty device</td> </tr> <tr> <td><b>3</b> </td> <td>could not open tty device</td> </tr> <tr> <td><b>4</b> </td> <td>not a typewriter</td> </tr> <tr> <td><b>5</b> </td> <td>vhangup failed</td> </tr> <tr> <td><b>6</b> </td> <td>could not open tty (can't happen)</td> </tr> <tr> <td><b>7</b> </td> <td>dup failed</td> </tr> <tr> <td><b>8</b> </td> <td>could not exec login</td> </tr> <tr> <td><b>9</b> </td> <td>read returned an unexpected error</td> </tr> <tr> <td><b>10</b> </td> <td>unprintable character in login name</td> </tr> <tr> <td><b>11</b> </td> <td>login name too long (&gt;40)</td> </tr> <tr> <td><b>13</b> </td> <td>user name started with a dash</td> </tr> <tr> <td><b>23</b> </td> <td>received SIGQUIT</td> </tr>
</table> <h2>AUTHOR</h2>
<p>Felix von Leitner &lt;felix-fgetty@fefe.de&gt;</p>
<p>Homepage: http://www.fefe.de/fgetty/</p>
