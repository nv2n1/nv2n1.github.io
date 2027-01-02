---
title: "estclient(1)"
name: "estclient"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estclient/"
description: "estclient – example EST client application using the granular API"
---

<p>estclient – example EST client application using the granular API</p> <h2>OPTIONS</h2>

<p><b>-v</b></p>
<p>Verbose operation</p>
<p><b>-g</b></p>
<p>Get CA certificate from EST server</p>
<p><b>-e</b></p>
<p>Enroll with EST server and request a cert</p>
<p><b>-q</b></p>
<p>Enroll with EST server and request a cert and a server-side generated private key</p>
<p><b>-a</b></p>
<p>Get CSR attributes from EST server</p>
<p><b>-z</b></p>
<p>Force binding the PoP by including the challengePassword in the CSR</p>
<p><b>-r</b></p>
<p>Re-enroll with EST server and request a cert, must use -c option</p>
<p><b>-c</b> <i>certfile</i></p>
<p>Identity certificate to use for the TLS session</p>
<p><b>-k</b> <i>keyfile</i></p>
<p>Use with -c option to specify private key for the identity cert</p>
<p><b>-x</b> <i>keyfile</i></p>
<p>Use existing private key in the given file for signing the CSR</p>
<p><b>-y</b> <i>csrfile</i></p>
<p>Use existing CSR in the given file</p>
<p><b>-s</b> <i>server</i></p>
<p>Enrollment server IP address</p>
<p><b>-p</b> <i>port</i></p>
<p>TCP port number for enrollment server</p>
<p><b>-o</b> <i>dir</i></p>
<p>Directory where pkcs7 certs will be written</p>
<p><b>-i</b> <i>count</i></p>
<p>Number of enrollments to perform per thread (default=1)</p>
<p><b>-w</b> <i>count</i></p>
<p>Timeout in seconds to wait for server response (default=10)</p>
<p><b>-f</b></p>
<p>Runs EST Client in FIPS MODE = ON</p>
<p><b>-u</b> <i>string</i></p>
<p>Specify user name for HTTP authentication.</p>
<p><b>-h</b> <i>string</i></p>
<p>Specify password for HTTP authentication.</p>
<p><b>-?</b></p>
<p>Print this help message and exit.</p>
<p><b>--keypass_stdin</b></p>
<p>Specify en-/decryption of private key, password read from STDIN</p>
<p><b>--keypass_arg</b></p>
<p>Specify en-/decryption of private key, password read from argument</p>
<p><b>--common-name</b> <i>string</i></p>
<p>Specify the common name to use in the Suject Name field of the new certificate. 127.0.0.1 will be used if this option is not specified</p>
<p><b>--pem-output</b></p>
<p>Convert the new certificate to PEM format</p>
<p><b>--srp</b></p>
<p>Enable TLS-SRP cipher suites. Use with --srp-user and --srp-password options.</p>
<p><b>--srp-user</b> <i>string</i></p>
<p>Specify the SRP user name.</p>
<p><b>--srp-password</b> <i>string</i></p>
<p>Specify the SRP password.</p>
<p><b>--auth-token</b> <i>string</i></p>
<p>Specify the token to be used with HTTP token authentication.</p>
<p><b>--path-seg</b> <i>string</i></p>
<p>Specify the optional path segment to use in the URI.</p>
<p><b>--proxy-server</b> <i>string</i></p>
<p>Proxy server to enable SOCK/HTTP proxy mode.</p>
<p><b>--proxy-port</b> <i>port</i></p>
<p>Proxy port number. Must include proxy-server.</p>
<p><b>--proxy-proto</b> EST_CLIENT_PROXY_PROTO</p>
<p>Proxy protocol.</p>
<p><b>--proxy-auth</b> BASIC|NTLM</p>
<p>Proxy authentication method.</p>
<p><b>--proxy-username</b> <i>string</i></p>
<p>username to pass to proxy server.</p>
<p><b>--proxy-password</b> <i>string</i></p>
<p>password to pass to proxy server.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2012-2018 Cisco Systems, Inc. All rights reserved.</p>
<p>License (BSD-3-Clause):</p>
 <pre>Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions
are met:
Redistributions of source code must retain the above copyright
  notice, this list of conditions and the following disclaimer.
Redistributions in binary form must reproduce the above
  copyright notice, this list of conditions and the following
  disclaimer in the documentation and/or other materials provided
  with the distribution.
Neither the name of the Cisco Systems, Inc. nor the names of its
  contributors may be used to endorse or promote products derived
  from this software without specific prior written permission.
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
&quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE
COPYRIGHT HOLDERS OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT,
INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT,
STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED
OF THE POSSIBILITY OF SUCH DAMAGE.</pre> <h2>AUTHOR</h2>
<p>This manpage is based on estclient's usage output and the included documentation. It was written for the Debian project by Christoph Biedl &lt;debian.axhn@manchmal.in-ulm.de&gt; but may be used by others.</p>
