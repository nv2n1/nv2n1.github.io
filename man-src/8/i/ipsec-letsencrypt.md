---
title: "ipsec-letsencrypt(8)"
name: "ipsec-letsencrypt"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-letsencrypt/"
description: "ipsec-letsencrypt – invoke Opportunistic Encryption utilities"
---

<p>ipsec-letsencrypt – invoke Opportunistic Encryption utilities</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec letsencrypt [--client] [--server] [--test]
    [--disable] [--help]
  
  [--generate-certificate hostname]
    [--renew hostname]</code></pre><h2>EXAMPLES</h2>
<p><b>ipsec letsencrypt</b> { --client | --server | --test | --disable | --help }</p>
<p><b>ipsec letsencrypt</b> { --generate-certificate | --renew } <i>hostname</i></p> <h2>DESCRIPTION</h2>
<p><i>Letsencrypt</i> The command creates a secure Opportunistic Connection between the hosts commonly referred to as client and server. The client connects to the server and remains anonymous, whereas the server is authenticated before connecting to it. The server is not anonymous. The server uses Let's Encrypt certificates for authentication and encryption purposes.</p>
<p>The option <b>--client</b> is used for initial client setup.</p>
<p>The option <b>--server</b> is used for initial server setup.</p>
<p>The option <b>--test</b> is used for testing the configuration/connection.</p>
<p>The option <b>--generate-certificate </b><b></b><i>hostname</i> is used for generating the certificate for the hostname.</p>
<p>The option <b>--renew </b><b></b><i>hostname</i> is used for updating the generated certificate, it keeps the private key same.</p>
<p>The option <b>--disable</b> is used for disabling IPsec service.</p>
<p>The option <b>--help</b> is used for displaying all the available options.</p> <h2>SEE ALSO</h2>
<p><b>ipsec.conf</b>(5)</p> <h2>HISTORY</h2>
<p>Original Program written by &lt;<b>Rishabh</b>[1]&gt;.</p> <h2>AUTHOR</h2>
<p>Rishabh</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Rishabh</dd>
</dl>
<p>https://github.com/Rishabh04-02/</p>
