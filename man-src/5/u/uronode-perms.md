---
title: "uronode.perms(5)"
name: "uronode-perms"
section: "5"
letter: "u"
url: "/docs/linux/man/5-uronode-perms/"
description: "uronode.perms – URONode permissions file."
---

<p>uronode.perms – URONode permissions file.</p> <h2>DESCRIPTION</h2>
<p><b>URONode.perms</b> file is read at program startup with the knowledge of users username (call), connection type (AX.25, NET/ROM, ROSE, TCP/IP), peers IP address (for TCP/IP) and port name (for AX.25). The first entry matching this information is taken and user is asked for password and given permissions according to it.</p>
<p>The lines within <b>uronode.perms</b> must either be a comment line, which starts with a # in the first column, or a permission entry in the following format, each field being delimited by white space:</p>

<p>username type portname password permissions</p>
<p>The field descriptions are:</p>

<dl> 
<dt><b>username</b></dt> 
<dd>This is matched against users username (call) without SSID. An asterisk (*) matches any username.</dd> 
<dt><b>type</b></dt> 
<dd>This is matched against the type of the connection to user. Possible values for this field are:</dd>
</dl> <dl> 
<dt><b>*</b></dt> 
<dd>matches any type of connection.</dd> 
<dt><b>ax25</b></dt> 
<dd>matches users coming in with AX.25 and FlexNet.</dd> 
<dt><b>netrom</b></dt> 
<dd>matches users coming in with NET/ROM.</dd> 
<dt><b>rose</b></dt> 
<dd>matches users coming in with ROSE.</dd> 
<dt><b>local</b></dt> 
<dd>matches TCP/IP connections where users host is in &quot;local&quot; network as defined in uronode.conf(5).</dd> 
<dt><b>ampr</b></dt> 
<dd>matches TCP/IP connections where users host is in amprnet (44.0.0.0/8).</dd> 
<dt><b>inet</b></dt> 
<dd>matches TCP/IP connections where users host is neither in &quot;local&quot; network nor in amprnet.</dd> 
<dt><b>host</b></dt> 
<dd>matches users starting URONode from shell.</dd>
</dl> <dl> 
<dt><b>portname</b></dt> 
<dd>If user is coming in with AX.25 this field is matched against the local port name the user is coming in via. An asterisk (*) matches any port name.</dd> 
<dt><b>password</b></dt> 
<dd>If the previous three fields match and this field is not a single asterisk (*) the user is asked for a password. The password is then matched against this field.</dd> 
<dt><b>permissions</b></dt> 
<dd>This field represents a a bitmask of operations the user is permitted to do. It is a sum of the values listed here:</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>permits logging in even if no other permissions are given.</dd> 
<dt><b>2</b></dt> 
<dd>permits outgoing AX.25 and Flexnet connects.</dd> 
<dt><b>4</b></dt> 
<dd>permits outgoing NET/ROM connects.</dd> 
<dt><b>8</b></dt> 
<dd>permits telneting to hosts in the &quot;local&quot; network as defined in uronode.conf(5).</dd> 
<dt><b>16</b></dt> 
<dd>permits telneting to hosts in amprnet.</dd> 
<dt><b>32</b></dt> 
<dd>permits telneting to hosts neither in the &quot;local&quot; network nor in amprnet.</dd> 
<dt><b>64</b></dt> 
<dd>ANSI Color flag. Enable per interface to allow the user to have ANSI color graphics on their terminal. A &quot;*&quot; for the interface will flag color ON for all interfaces for that callsign. Suggested to leave OFF unless requested by the end user... but looks kewl in a shell terminal.</dd> 
<dt><b>128</b></dt> 
<dd>permits outgoing ROSE connects.</dd> 
<dt><b>256</b></dt> 
<dd>The no-escape flag. Disables the escape mechanism for this user.</dd>
</dl> <h2>FILES</h2>
<p>/usr/local/etc/ax25/uronode.perms</p> <h2>SEE ALSO</h2>
<p><b>uronode</b>(8), <b>uronode.conf</b>(5), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4).</p>
