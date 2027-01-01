---
title: "afp_signature.conf(5)"
name: "afp_signature-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-afp_signature-conf/"
description: "afp_signature.conf – Configuration file used by afpd to specify server signature"
---

<p>afp_signature.conf – Configuration file used by afpd to specify server signature</p> <h2>Description</h2>
<p><b>afp_signature.conf</b> is the configuration file used by <b>afpd</b> to store a server signature automatically. The configuration lines are composed like:</p>
<dl> 
 
<dd> <pre>&quot;server-name&quot; hexa-string
</pre> </dd>
</dl>
<p>The first field is the server name. Server names must be quoted if they contain spaces. The second field is the hexadecimal string of 32 characters for a 16-byte server signature.</p>
<p>All leading spaces and tabs are ignored. Blank lines are ignored. The lines prefixed with # are ignored. Any illegal lines are ignored.</p>
<p>The server signature is a unique 16-byte identifier used to prevent users from logging on to the same server twice.</p>
<p>Netatalk 2.0 and earlier generated a server signature by using <i>gethostid()</i>. This led to a problem where multiple servers could end up with the same signature because the hostid is not unique enough.</p>
<p>Current netatalk generates the signature from random numbers and saves it into afp_signature.conf upon initial startup. For subsequent starts, it is read from this file.</p> <p><i></i><b>NOTE:</b><i></i><b> This file should not be thoughtlessly edited or copied onto another</b> <b>server.</b></p>
<p>If you want to set the signature intentionally, use the option “signature =” in afp.conf. In this case, afp_signature.conf is not used.</p> <h2>Examples</h2> <h3>Example: afp_signature.conf</h3>
<dl> 
 
<dd> <pre># This is a comment.
&quot;My Server&quot; 74A0BB94EC8C13988B2E75042347E528
</pre> </dd>
</dl> <h2>See also</h2>
<p><a href="/docs/linux/man/8-afpd/">afpd</a>(8), afp.conf(5), <a href="/docs/linux/man/1-asip-status/">asip-status</a>(1)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
