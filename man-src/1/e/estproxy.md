---
title: "estproxy(1)"
name: "estproxy"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estproxy/"
description: "estproxy – example EST proxy application acting as an RA"
---

<p>estproxy – example EST proxy application acting as an RA</p> <h2>OPTIONS</h2>

<p><b>-v</b></p>
<p>Verbose operation</p>
<p><b>-n</b></p>
<p>Disable HTTP authentication</p>
<p><b>-h</b></p>
<p>Use HTTP Digest auth instead of Basic auth</p>
<p><b>-t</b></p>
<p>Enable PoP check of TLS UID</p>
<p><b>-c</b> <i>file</i></p>
<p>PEM file to use for server cert</p>
<p><b>-k</b> <i>file</i></p>
<p>PEM file to use for server key</p>
<p><b>-s</b> <i>server</i></p>
<p>Upstream server IP address</p>
<p><b>-p</b> <i>port#</i></p>
<p>Upstream server TCP port#</p>
<p><b>-l</b> <i>port#</i></p>
<p>Downstream client TCP port# to listen on</p>
<p><b>-r</b> <i>value</i></p>
<p>HTTP realm to present to clients</p>
<p><b>-d</b> <i>seconds</i></p>
<p>Sleep timer to auto-shut the server</p>
<p><b>-f</b></p>
<p>Runs EST Proxy in FIPS MODE = ON</p>
<p><b>-6</b></p>
<p>Enable IPv6</p>
<p><b>-w</b> <i>count</i></p>
<p>Timeout in seconds to wait for server response (default=10)</p>
<p><b>--srp</b> <i>file</i></p>
<p>Enable TLS-SRP authentication of client using the specified SRP parameters file</p>
<p><b>--enhcd_cert_auth</b></p>
<p>Enable Enhanced Certificate Auth mode</p>
<p><b>--cert_auth_ah_pwd</b> <i>value</i></p>
<p>Specify the auth header password to use in Enhanced Certificate Auth mode</p>
<p><b>--cert_auth_csr_check_on</b></p>
<p>Enable the CSR check during Enhanced Cert Auth</p>
<p><b>--enhcd_cert_local_nid</b> <i>nid</i></p>
<p>Sets the local PKI domain subject field NID to grab from the peer cert. If not set the commonName NID will be used</p>
<p><b>--enhcd_cert_mfg_name</b> <i>name</i></p>
<p>Sets name of the manufacturer to be registered This name is required when registering a manufacturer</p>
<p><b>--enhcd_cert_mfg_truststore</b> <i>file</i></p>
<p>Specifies a truststore file for an Enhanced Certificate Auth manufacturer to select the subject filed based upon. This truststore is required when registering a manufacturer</p>
<p><b>--enhcd_cert_mfg_nid</b> <i>nid</i></p>
<p>Sets the subject field NID to grab from the peer cert when that cert came from the manufacturer. If not set the commonName NID will be used</p>
<p><b>--path-seg</b> <i>value</i></p>
<p>Sets the value of the path segment to be injected into the proxy context</p>
<p><b>--perf-timers-on</b></p>
<p>Enable the performance timers in proxy</p> <h2>COPYRIGHT &amp; LICENSE</h2>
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
<p>This manpage is based on estproxy's usage output and the included documentation. It was written for the Debian project by Christoph Biedl &lt;debian.axhn@manchmal.in-ulm.de&gt; but may be used by others.</p>
