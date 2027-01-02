---
title: "uhub-passwd(1)"
name: "uhub-passwd"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uhub-passwd/"
description: "uhub-passwd – small utility for manipulating passwords which are used by uhub daemon"
---

<p>uhub-passwd – small utility for manipulating passwords which are used by uhub daemon</p> <h2>SYNOPSIS</h2>
<pre><code>uhub-passwd filename command [...]</code></pre><h2>DESCRIPTION</h2>
<p>uhub is a high performance peer-to-peer hub for the ADC network. Its low memory footprint allows it to handle several thousand users on high-end servers, or a small private hub on embedded hardware.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>create</b></dt> 
 
<dt><b>add</b><i> username password [credentials = user]</i></dt> 
 
<dt><b>del</b><i> username</i></dt> 
 
<dt><b>mod</b><i> username credentials</i></dt> 
 
<dt><b>pass</b><i> username password</i></dt> 
 
<dt><b>list</b></dt> 

</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><b>'filename'</b></dt> 
<dd>is a database file</dd> 
<dt><b>'username'</b></dt> 
<dd>is a nickname (UTF-8, up to 64 bytes)</dd> 
<dt><b>'password'</b></dt> 
<dd>is a password (UTF-8, up to 64 bytes)</dd> 
<dt><b>'credentials'</b></dt> 
<dd>is one of 'admin', 'super', 'op', 'user'</dd>
</dl> <h2>AUTHOR</h2>
<p>This program was written by Jan Vidar Krey &lt;janvidar@extatic.org&gt;</p> <h2>BUG REPORTS</h2>
<p>If you find a bug in uhub please report it to <b>https://github.com/janvidar/uhub/issues</b></p>
