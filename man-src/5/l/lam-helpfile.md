---
title: "lam-helpfile(5)"
name: "lam-helpfile"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lam-helpfile/"
description: "lam-helpfile – LAM help message file"
---

<p>lam-helpfile – LAM help message file</p> <h2>DESCRIPTION</h2>
<p>The <i>lam-helpfile</i> provides detailed error messages and suggestions for help on how to fix common problems. In many places in LAM, when an error occurs, this help file is consulted to display a detailed message of what the error was and, when possible, suggestions on how to fix the problem. It consists of much of the information from the LAM FAQ (particularly in dealing with getting LAM up and running)</p>
<p>At present, the following LAM tools use this help file (it is expected that more will use it in future releases. If you have suggestions for locations where more detailed error messages would be helpful, please let us know):</p>

<pre>hboot
lamboot
lamexec
lamhalt
lamnodes
lamwipe
mpicc (hcc)
mpiCC (hcp)
mpif77 (hf77)
mpirun
recon
tkill
tping</pre> <h2>STRUCTURE AND SYNTAX</h2>
<p>The help file is multiple blocks of help text separated by single line delimiters. The delimiter lines are of the format:</p>
<dl> 
<dt>-*-programname:topicname-*-</dt> 

</dl>
<p>Where <i>programname</i> is the general name of the program (or group of programs) that this help message applies to, and <i>topicname</i> is the specific topic that this message applies two.</p>
<p>The special keyword <i>ALL</i> can be used for either the <i>programname</i> or the <i>topicname</i> in some cases; this is usually a &quot;wildcard&quot; value where little specific information is available.</p>
<p>Within the block of the message, lines that begin with a &quot;#&quot; are treated as comments; they are not printed out.</p>
<p>Three special escape sequences can be used within the help message:</p>
<dl> 
<dt>%N</dt> 
<dd>Where N is a number from 1 to the number of arguments that the help message is invoked with. The &quot;%N&quot; string is replaced with the value of the Nth argument from the argument list. The arguments are passed from the LAM binaries themselves; they cannot be edited. The comments in the default LAM help file explain how many arguments each message is invoked with, and what each argument is.</dd> 
<dt>%perror</dt> 
<dd>Shows the result of the Unix <a href="/docs/linux/man/3-perror/">perror</a>(3) function.</dd> 
<dt>%terror</dt> 
<dd>Shows the result of the LAM terror() function, which is essentially a wrapper around the Unix <a href="/docs/linux/man/3-perror/">perror</a>(3) function.</dd>
</dl> <h2>LOCATION OF HELP FILE</h2>
<p>The exact location of the help file is configurable. This allows system administrators and/or users to customize the help file for their particular environment.</p>
<p>When LAM attempts to print an error message from the help file, it looks for the help file in the following locations (in order):</p>

<pre>$HOME/lam-helpfile
$HOME/lam-7.1.4-helpfile
$HOME/etc/lam-helpfile
$HOME/etc/lam-7.1.4-helpfile
$LAMHELPDIR/lam-helpfile
$LAMHELPDIR/lam-7.1.4-helpfile
$LAMHOME/etc/lam-helpfile
$LAMHOME/etc/lam-7.1.4-helpfile
$TROLLIUSHOME/etc/lam-helpfile
$TROLLIUSHOME/etc/lam-7.1.4-helpfile
$SYSCONFDIR/lam-helpfile
$SYSCONFDIR/lam-7.1.4-helpfile</pre>
<p>Note the variable $LAMHELPDIR; this variable can be set according to platform, for example, to provide operating system-specific information, or information specific to particular groups of machines, etc. It can also be set to provide help messages in different languages.</p>
<p><i>$SYSCONFIDIR</i> is typically <i>$prefix/etc</i>, where <i>$prefix</i> is the location to where LAM was installed; it was the option supplied to ./configure when LAM was built (or /usr/local/lam-7.1.4, by default). However, note that the value of <i>$SYSCONFDIR</i> can be overridden when LAM is configured with the <i>--sysconfdir</i> switch.</p> <h2>EXAMPLES</h2>
<p>The following is an example customization of the help for the hboot and lamboot programs, when the user supplies a host file name that is not found.</p>

<pre>-*-boot:open-hostfile-*-
%1 could not open the hostfile &quot;%2&quot; for the following reason:
	%perror
Things to check:
	- ensure that the file exists
	  try &quot;ls -l %2&quot;
	- ensure that you have read permissions on the file
	  try &quot;cat %2&quot;
You may not need to specify a host file at all; the system
administrators have defined the all of Beowulf cluster host names in
the LAM default host name list.  If you wish to use all of the Beowulf
nodes, simply execute:
	%1 -v
If you have any problems with LAM, please send mail to:
	lam-admin@your.domain.com</pre> <h2>FILES</h2>
<dl> 
<dt>$LAMHOME/etc/lam-7.1.4-helpfile</dt> 
<dd>default LAM help file</dd>
</dl> <h2>SEE ALSO</h2>
<p>hboot(1), lamboot(1), lamexec(1), lamhalt(1), lamnodes(1), lamwipe(1), <a href="/docs/linux/man/1-mpicc/">mpicc</a>(1), <a href="/docs/linux/man/1-mpicc/">mpiCC</a>(1), <a href="/docs/linux/man/1-mpif77/">mpif77</a>(1), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), recon(1), tkill(1), tping(1), <a href="/docs/linux/man/3-perror/">perror</a>(3)</p>
