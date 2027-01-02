---
title: "dircproxy-crypt(1)"
name: "dircproxy-crypt"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dircproxy-crypt/"
description: "dircproxy-crypt – Generate encrypted password for dircproxy"
---

<p><b>dircproxy-crypt</b> - Generate encrypted password for <b>dircproxy</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>dircproxy-crypt [-hv] [password]...</code></pre><h2>DESCRIPTION</h2>
<p><b>dircproxy-crypt</b> generates encrypted passwords for the <b>dircproxy</b>(1) configuration file. These passwords are used in the '<b>password</b>' configuration option of a connection class, and are compared to the password you configure your IRC client to use.</p>
<p>If you do not supply any plain text passwords to encrypt on the command line then <b>dircproxy-crypt</b>, when run, will ask you for one on standard input. It will display the encrypted version of each password, created using your system's <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) function and a random salt, on standard output.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Displays a brief help message detailing the command-line arguments, then exits.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays the <b>dircproxy</b> version number that this version of <b>dircproxy-crypt</b> comes with, then exits.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dircproxy</b>(1) <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3)</p>
 <h2>BUGS</h2>
<p>Please submit and review bug reports at:</p>
<p><i>http://bugzilla.dircproxy.net/</i></p>
 <h2>AUTHOR</h2>
<p>Written by Scott James Remnant &lt;scott@netsplit.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Scott James Remnant. All Rights Reserved. <b>dircproxy</b> is distributed under the <i>GNU General Public</i> <i>License</i>.</p>
