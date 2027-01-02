---
title: "tlswrapper(1)"
name: "tlswrapper"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tlswrapper/"
description: "tlswrapper – TLS encryption wrapper"
---

<p>tlswrapper – TLS encryption wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>tlswrapper [ options ] prog</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tlswrapper</b> is a TLS encryption wrapper between remote client and local program <i>prog</i>. Systemd.socket/inetd/tcpserver/... creates the server connection, <b>tlswrapper</b> encrypts/decrypts data stream and reads/writes data from/to the program <i>prog</i> as follows:</p>
<p>Internet &lt;--&gt; systemd.socket/inetd/tcpserver/... &lt;--&gt; <b>tlswrapper</b> &lt;--&gt; <i>prog</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. No error messages.</dd> 
<dt><b>-Q</b></dt> 
<dd>Normal mode (default). The <b>tlswrapper</b> prints only fatal messages, which means system errors (e.g. memory allocation problems), configuration errors (e.g. syntax errors) and problems with PEM certificates (missing files, etc... ). In this mode the <b>tlswrapper</b> doesn't print any information about TLS connections.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. The <b>tlswrapper</b> prints also information/warnings/errors about TLS connection, but after TLS handshake is successfully done. In this mode TLS errors before the complete TLS handshake are suppressed.</dd> 
<dt><b>-vv</b></dt> 
<dd>Debug mode. The <b>tlswrapper</b> prints also debug information about TLS connection, including all TLS connection warnings/errors.</dd> 
<dt><b>-vvv</b></dt> 
<dd>Tracing mode. The <b>tlswrapper</b> prints also tracing messages, useful for bug hunting.</dd> 
<dt><b>-f <i>certfile</i></b></dt> 
<dd>Add a file containing key+certificate(s) in PEM format.</dd> 
<dt><b>-d <i>certdir</i></b></dt> 
<dd>Add a directory containing multiple key+certificate(s) files in PEM format. The file in the directory is selected by hostname extracted from SNI extension. Warning: For security reasons <b>tlswrapper</b> does not allow dots immediately after slashes in certdir name. It changes these dots to colons before attempting to open the PEM file.</dd> 
<dt><b>-a <i>anchorfile</i></b></dt> 
<dd>Enable client certificate authentication. Use CA trust anchor <i>anchorfile</i>. Only one -a option supported.</dd> 
<dt><b>-c <i>cipher</i></b></dt> 
<dd>Add symmetric encryption <i>cipher</i>. See ALGORITHMS. (default: -c CHACHA20_POLY1305_SHA256 -c AES_256_GCM_SHA384 -c AES_128_GCM_SHA256). The cipher preference depends on the -c option order.</dd> 
<dt><b>-e <i>ephemeral</i></b></dt> 
<dd>Add ephemeral algorithm <i>ephemeral</i>. See ALGORITHMS. (default: -e x25519 -e secp256r1). The algorithm preference currently <b>doesn't</b> depend on the -e option order. Right now we use a fixed preference order x25519, secp256r1, secp384r1, secp521r1.</dd> 
<dt><b>-m</b></dt> 
<dd>The minimal TLS version. See ALGORITHMS. (default: tls12).</dd> 
<dt><b>-M</b></dt> 
<dd>The maximal TLS version. See ALGORITHMS. (default: tls12).</dd> 
<dt><b>-t <i>seconds</i></b></dt> 
<dd>Set the network timeout to seconds <i>seconds</i>. (default 60).</dd> 
<dt><b>-T <i>seconds</i></b></dt> 
<dd>Set the TLS handshake timeout to seconds <i>seconds</i>. (default 30).</dd> 
<dt><b>-u <i>user</i></b></dt> 
<dd>Run program <i>prog</i> under a specified <i>user</i>'s uid and gid. The account must resolve to non-zero uid and non-zero gid; accounts with uid 0 or gid 0 are rejected.</dd> 
<dt><b>-U <i>ASN.1 object</i></b></dt> 
<dd>Extract the user from <i>ASN.1 object</i> from the client certificate and run program <i>prog</i> under the resolved user's uid and gid. Certificate-selected accounts must resolve to non-zero uid and non-zero gid; accounts with uid 0 or gid 0 are rejected. Supported <i>ASN.1 object</i> objects are 'commonName' and 'emailAddress'.</dd> 
<dt><b>-p <i>version</i></b></dt> 
<dd>Enable incoming proxy-protocol version <i>version</i> string. The <b>tlswrapper</b> receives the proxy-protocol header from the upstream proxy and extracts client connection information. Supported versions: 1.</dd> 
<dt><b>-s</b></dt> 
<dd>Enforce TLS server preferences. (default).</dd> 
<dt><b>-S</b></dt> 
<dd>Don't enforce TLS server preferences.</dd> 
<dt><b>-J <i>jaildir</i></b></dt> 
<dd>Chroot network-process and key-process into a specified <i>jaildir</i> (default: /var/lib/tlswrapper/empty).</dd> 
<dt><b>-j <i>jailuser</i></b></dt> 
<dd>Run network-process and key-process under a specified <i>jailuser</i>'s uid and gid. The account must resolve to non-zero uid and non-zero gid; accounts with uid 0 or gid 0 are rejected. If unset run network-process and key-process under random uid and gid.</dd> 
<dt><b>-n</b></dt> 
<dd>Enable delayed encryption. This is useful for protocols which uses STARTTLS. <b>tlswrapper</b> provides the child with a control pipe on filedescriptor 5 for child-to-parent signalling and a control pipe on filedescriptor 6 for parent-to-child acknowledgement. The child process starts communication in plaintext and encryption starts when the child writes a one-byte zero-valued control signal on filedescriptor 5 after emitting any protocol-specific cleartext response (for SMTP, `220 ready to start TLS\r\n`) on the normal data channel. <b>tlswrapper</b> acknowledges the transition with a one-byte zero-valued signal on filedescriptor 6. See e.g. tlswrapper-smtp(1).</dd> 
<dt><b>-N</b></dt> 
<dd>Disable delayed encryption (default).</dd> 
<dt><i>prog</i></dt> 
<dd>program</dd>
</dl> <h2>SECURITY</h2>
<p><b>Separate process for every connection</b></p>
<p>The <b>tlswrapper</b> is executed from systemd.socket/inetd/tcpserver/... which runs separate instance of <b>tlswrapper</b> for each TLS connection. It ensures that a vulnerability in the code (e.g. bug in the TLS library) can't be used to compromise the memory of another connection.</p>
<p><b>Separate process for network connection and separate process for secret-key operation</b></p>
<p>To protect against secret-information leaks to the network connection (such as Heartbleed) <b>tlswrapper</b> runs two independent processes for every TLS connection. One process holds secret-keys and runs secret-keys operations and second talks to the network. Processes communicate with each other through UNIX pipes.</p>
<p><b>JAIL - Privilege separation, filesystem isolation, limits</b></p>
<p>The <b>tlswrapper</b> processes run under dedicated non-zero uid to prohibit kill, ptrace, etc. Is chrooted into an empty, unwritable directory to prohibit filesystem access. Sets ulimits to prohibit new files, sockets, etc. Sets ulimits to prohibit forks.</p>
<p><b>PEM files</b></p>
<p>The <b>tlswrapper</b> uses for simplicity both secret-key and certificates in one PEM file. When the server starts, runs two independent UNIX processes, one for network communication, second for secret-key operations. The network-process is immediately jailed and starts TLS handshake. Secret-key-process starts under root privileges, waits when network-process receives SNI extension from client-hello packet. Then the network-process assembles the PEM filename and sends the name to the secret-key-process. Secret-key-process loads the PEM file and immediately is jailed and drops its privileges. From here on both processes run jailed (see JAIL above). Note that PEM files are loaded under root privileges, but parsed in jailed unprivileged process. It ensures that a vulnerability in the parsing code can't be used to gain root privileges/information. Warning: For security reasons <b>tlswrapper</b> does not allow dots immediately after slashes in file names. It changes these dots to colons before attempting to open the PEM file.</p>
<p><b>TLS library</b></p>
<p>The <b>tlswrapper</b> uses BearSSL. BearSSL is an implementation of the SSL/TLS protocol (RFC 5246) written in C. It aims at offering the following features: <br/> - Be correct and secure. In particular, insecure protocol versions and choices of algorithms are not supported, by design; cryptographic algorithm implementations are constant-time by default. <br/> - Be small, both in RAM and code footprint. For instance, a minimal server implementation may fit in about 20 kilobytes of compiled code and 25 kilobytes of RAM. <br/> - Be highly portable. BearSSL targets not only big operating systems like Linux and Windows, but also small embedded systems and even special contexts like bootstrap code. <br/> - Be feature-rich and extensible. SSL/TLS has many defined cipher suites and extensions; BearSSL should implement most of them, and allow extra algorithm implementations to be added afterwards, possibly from third parties.</p> <h2>ALGORITHMS</h2>
<table border="1" style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;">TLS version (-m option -M option)</td> </tr> <tr> <td>tls10</td> <td>TLS 1.0</td> <td>optional</td> </tr> <tr> <td>tls11</td> <td>TLS 1.1</td> <td>optional</td> </tr> <tr> <td>tls12</td> <td>TLS 1.2</td> <td>default</td> </tr> <tr> <td>tls13</td> <td>TLS 1.3</td> <td>not supported</td> </tr>
</table>
<table border="1" style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;">ciphers (-c option)</td> </tr> <tr> <td>CHACHA20_POLY1305_SHA256</td> <td>ChaCha20+Poly1305 encryption (TLS 1.2+)</td> <td>default</td> </tr> <tr> <td>AES_256_GCM_SHA384</td> <td>AES-256/GCM encryption (TLS 1.2+)</td> <td>default</td> </tr> <tr> <td>AES_128_GCM_SHA256</td> <td>AES-128/GCM encryption (TLS 1.2+)</td> <td>default</td> </tr> <tr> <td>AES_256_CBC_SHA384</td> <td>AES-256/CBC + SHA-384 (TLS 1.2+)</td> <td>optional</td> </tr> <tr> <td>AES_128_CBC_SHA256</td> <td>AES-128/CBC + SHA-256 (TLS 1.2+)</td> <td>optional</td> </tr> <tr> <td>AES_256_CBC_SHA</td> <td>AES-256/CBC + SHA-1</td> <td>optional</td> </tr> <tr> <td>AES_128_CBC_SHA</td> <td>AES-128/CBC + SHA-1</td> <td>optional</td> </tr>
</table>
<table border="1" style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;">ephemeral (-e option)</td> </tr> <tr> <td>x25519</td> <td>ECDHE using X25519</td> <td>default</td> </tr> <tr> <td>secp256r1</td> <td>ECDHE using NIST P-256</td> <td>default</td> </tr> <tr> <td>secp384r1</td> <td>ECDHE using NIST P-384</td> <td>optional</td> </tr> <tr> <td>secp521r1</td> <td>ECDHE using NIST P-521</td> <td>optional</td> </tr>
</table> <h2>EXAMPLES</h2>
<p>Run tlswrapper using tcpserver/busybox/inetd on port 443.</p> <pre>tcpserver -HRDl0 0 443 tlswrapper [ options ] prog
busybox tcpsvd 0 443 tlswrapper [ options ] prog
inetd.conf line: https stream tcp nowait root /usr/bin/tlswrapper tlswrapper [ options ] prog</pre> <p>Simple usage, use one '/etc/.../rsa.pem' certificate:</p> <pre> ... tlswrapper -f '/etc/.../rsa.pem' ...</pre> <p>Use '/etc/.../ecdsa.pem' certificate and fall-back to '/etc/.../rsa.pem' certificate, if the client doesn't support previous one.</p> <pre> ... tlswrapper -f '/etc/.../ecdsa.pem' -f '/etc/.../rsa.pem' ...</pre> <p>Use certificate '/etc/.../rsa.d/{hostname}' where {hostname} is extracted from the SNI extension:</p> <pre> ... tlswrapper -d '/etc/.../rsa.d/' ...</pre> <p>Use certificate '/etc/.../ecdsa.d/{hostname}' where {hostname} is extracted from the SNI extension, and fall-back to '/etc/.../rsa.d/{hostname}', if the client doesn't support previous one.</p> <pre> ... tlswrapper -d '/etc/.../ecdsa.d/' -d '/etc/.../rsa.d/' ...</pre> <p>Use certificate '/etc/.../ecdsa.d/{hostname}' where {hostname} is extracted from the SNI extension, and fall-back to '/etc/.../rsa.pem', if the client doesn't support previous one.</p> <pre> ... tlswrapper -d '/etc/.../ecdsa.d/' -f '/etc/.../rsa.pem' ...</pre> <p>Enable TLS 1.0 - TLS 1.2 and all supported algorithms:</p> <pre> ... tlswrapper -m tls10 \
                -M tls12 \
                -c CHACHA20_POLY1305_SHA256 \
                -c AES_256_GCM_SHA384 \
                -c AES_128_GCM_SHA256 \
                -c AES_256_CBC_SHA384 \
                -c AES_128_CBC_SHA256 \
                -c AES_256_CBC_SHA \
                -c AES_128_CBC_SHA \
                -e x25519 \
                -e secp256r1 \
                -e secp384r1 \
                -e secp521r1 \
                ...</pre> <p>Enable TLS 1.0 - TLS 1.2 and all supported algorithms, but different order (prefer AES128):</p> <pre> ... tlswrapper -m tls10 \
                -M tls12 \
                -c CHACHA20_POLY1305_SHA256 \
                -c AES_128_GCM_SHA256 \
                -c AES_128_CBC_SHA256 \
                -c AES_128_CBC_SHA \
                -c AES_256_GCM_SHA384 \
                -c AES_256_CBC_SHA384 \
                -c AES_256_CBC_SHA \
                -e x25519 \
                -e secp256r1 \
                -e secp384r1 \
                -e secp521r1 \
                ...</pre> <p>Enable only 256-bit symmetric ciphers:</p> <pre> ... tlswrapper -c CHACHA20_POLY1305_SHA256 \
                -c AES_256_GCM_SHA384 \
                -c AES_256_CBC_SHA384 \
                -c AES_256_CBC_SHA \
                ...</pre> <p>Enable client certificate authentication:</p> <pre> ... tlswrapper -a anchorCA.pem -f rsa.pem ...</pre> <p>Enable client certificate authentication, and run program under user extracted from client cert. from commonName:</p> <pre> ... tlswrapper -a anchorCA.pem -U commonName -f rsa.pem ...</pre> <p>Enable client certificate authentication, and run program under user extracted from client cert. from emailAddress:</p> <pre> ... tlswrapper -a anchorCA.pem -U emailAddress -f rsa.pem ...</pre> <h2>SEE ALSO</h2>
<p><b>tlswrapper-tcp</b>(1), <b>tlswrapper-smtp</b>(1), <b><a href="/docs/linux/man/5-systemd-socket/">systemd.socket</a></b>(5), <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8), <b><a href="/docs/linux/man/1-tcpserver/">tcpserver</a></b>(1)</p>
