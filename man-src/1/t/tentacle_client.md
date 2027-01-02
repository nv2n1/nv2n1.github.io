---
title: "tentacle_client(1)"
name: "tentacle_client"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tentacle_client/"
description: "tentacle_client – a client file transfer protocol"
---

<p>tentacle_client – a client file transfer protocol</p> <h2>SYNOPSIS</h2>
<p>tentacle_client &lt;options&gt; Tentacle is a client/server file transfer protocol that aims to be:</p><table> <tr> <td>-</td> <td>Executable programs or shell commands</td> </tr> <tr> <td>-</td> <td>System calls (functions provided by the kernel)</td> </tr> <tr> <td>-</td> <td>Library calls (functions within program libraries)</td> </tr>
</table><p>Tentacle was created to replace more complex tools like SCP and FTP for simple file transfer/retrieval, and switch from authentication mechanisms like .netrc, interactive logins and SSH keys to X.509 certificates. Simple password authentication over a SSL secured connection is supported too.</p><p>The client and server (TCP port 41121) are designed to be run from the command line or called from a shell script, and no configuration files are needed.</p><p>Tentacle is now the default file transfer method for Pandora FMS and Babel Enterprise.</p><p>Tentacle is implemented in Perl and ANSI C (Windows platforms included).</p><p>You can download it and get more information at the official Sourceforge website http://tentacled.sourceforge.net/.</p><h2>OPTIONS</h2>
<p>Tentacle Client options : <br/> <b>-a</b> <i>address</i> <b>:</b> Server address (default 127.0.0.1). <br/> <b>-c :</b> Enable SSL without a client certificate. <br/> <b>-e</b> <i>cert</i> <b>:</b> OpenSSL certificate file. Enables SSL. <br/> <b>-f</b> <i>ca</i> <b>:</b> Verify that the peer certificate is signed by a ca. <br/> <b>-g :</b> Get files from the server. <br/> <b>-h :</b> Show help. <br/> <b>-k</b> <i>key</i> <b>:</b> OpenSSL private key file. <br/> <b>-p</b> <i>port</i> <b>:</b> Server port (default 41121). <br/> <b>-q :</b> Quiet. Do now print error messages. <br/> <b>-r</b> <i>number</i> <b>:</b> Number of retries for network operations (default 3). <br/> <b>-t</b> <i>time</i> <b>:</b> Time-out for network operations in seconds (default 1s). <br/> <b>-v :</b> Be verbose. <br/> <b>-w :</b> Prompt for OpenSSL private key password. <br/> <b>-x</b> <i>pwd</i> <b>:</b> Server password. <br/>
</p>

 <h2>EXAMPLES</h2>
<dl> 
<dt><b>tentacle_client -a</b><i> 192.168.1.1</i><b> -v</b><i> /bin/bash</i></dt> 
<dd>Simple file transfer with maximum file size set to 1MB</dd> 
<dt><b>tentacle_client -a</b><i> 192.168.1.1</i><b> -x</b><i> password</i><b> -v</b><i> /bin/bash</i></dt> 
<dd>Simple file transfer with password authentication (not secure)</dd> 
<dt><b>tentacle_client -a</b><i> 192.168.1.1</i><b> -x</b><i> password</i><b> -e</b><i> cert.pem</i><b> -k</b><i> key.pem</i><b> -v</b><i> /bin/bash</i></dt> 
<dd>Secure file transfer with client certificate and password authentication  </dd>
</dl> <h2>NOTES</h2>
<p>Tentacle requires Perl 5.8 or higher to works</p>
 <h2>SEE ALSO</h2>
<p>tentacle_server(1), pandora_server(1), pandora_agent(1)</p>
