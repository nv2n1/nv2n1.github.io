---
title: "estclient_brski(1)"
name: "estclient_brski"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estclient_brski/"
description: "estclient_brski – example EST client application using Bootstrapping Remote Secure Key Infrastructure"
---

<p>estclient_brski – example EST client application using Bootstrapping Remote Secure Key Infrastructure</p> <h2>OPTIONS</h2>

<p><b>-s</b> <i>server</i></p>
<p>Enrollment server IP address</p>
<p><b>-p</b> <i>port#</i></p>
<p>TCP port# for enrollment server</p>
<p><b>-z</b></p>
<p>Force binding the PoP by including the challengePassword in the CSR</p>
<p><b>-u</b></p>
<p>Specify user name for HTTP authentication.</p>
<p><b>-h</b></p>
<p>Specify password for HTTP authentication.</p>
<p><b>-f</b></p>
<p>Runs EST BRSKI Client in FIPS MODE = ON</p>
<p><b>-c</b> <i>certfile</i></p>
<p>Identity certificate to use for the TLS session</p>
<p><b>-k</b> <i>keyfile</i></p>
<p>Use with -c option to specify private key for the identity cert</p>
<p><b>--srp</b></p>
<p>Enable TLS-SRP cipher suites. Use with --srp-user and --srp-password options.</p>
<p><b>--srp-user</b> <i>string</i></p>
<p>Specify the SRP user name.</p>
<p><b>--srp-password</b> <i>string</i></p>
<p>Specify the SRP password.</p>
<p><b>--auth-token</b> <i>string</i></p>
<p>Specify the token to be used with HTTP token authentication.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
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
<p>This manpage is based on estclient_brski's usage output and the included documentation. It was written for the Debian project by Christoph Biedl &lt;debian.axhn@manchmal.in-ulm.de&gt; but may be used by others.</p>
