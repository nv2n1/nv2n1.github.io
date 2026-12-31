---

title: "inetutils-hostname(1)"
name: "inetutils-hostname"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inetutils-hostname/"
description: "hostname – show or set the system host name"
---

<p><code>hostname</code> – show or set the system host name</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>hostname</code></td> <td>[<var>option ...</var>] [<var>name</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Show the system's host name, or set it if <var>name</var> is specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code>, <code>--aliases</code></dt> 
<dd>Also show aliases for the host name.</dd> 
<dt><code>-d</code>, <code>--domain</code></dt> 
<dd>Show the DNS domain name.</dd> 
<dt><code>-f</code>, <code>--fqdn</code>, <code>--long</code></dt> 
<dd>Show the DNS host name or FQDN.</dd> 
<dt><code>-F</code>, <code>--file</code> <var>file</var></dt> 
<dd>Set the host name or NIS domain name from <var>file</var>.</dd> 
<dt><code>-i</code>, <code>--ip-addresses</code></dt> 
<dd>Show the addresses for the host name.</dd> 
<dt><code>-s</code>, <code>--short</code></dt> 
<dd>Show the short host name.</dd> 
<dt><code>-y</code>, <code>--yp</code>, <code>--nis</code></dt> 
<dd>Show the NIS/YP domain name.</dd> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Give this help list.</dd> 
<dt><code>--usage</code></dt> 
<dd>Give a short usage message.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print program version.</dd>
</dl>
