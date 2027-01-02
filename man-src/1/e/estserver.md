---
title: "estserver(1)"
name: "estserver"
section: "1"
letter: "e"
url: "/docs/linux/man/1-estserver/"
description: "estserver – example EST server application using OpenSSL CA"
---

<p>estserver – example EST server application using OpenSSL CA</p> <h2>OPTIONS</h2>

<p><b>-v</b></p>
<p>Verbose operation</p>
<p><b>-c</b> <i>file</i></p>
<p>PEM file to use for server cert</p>
<p><b>-k</b> <i>file</i></p>
<p>PEM file to use for server key</p>
<p><b>-r</b> <i>value</i></p>
<p>HTTP realm to present to clients. Max is 32 characters.</p>
<p><b>-l</b></p>
<p>Enable CRL checks</p>
<p><b>-t</b></p>
<p>Enable check for binding client PoP to the TLS UID</p>
<p><b>-m</b> <i>seconds</i></p>
<p>Simulate manual CA enrollment</p>
<p><b>-n</b></p>
<p>Disable HTTP authentication (TLS client auth required)</p>
<p><b>-o</b></p>
<p>Disable HTTP authentication when TLS client auth succeeds</p>
<p><b>-h</b></p>
<p>Use HTTP Digest auth instead of Basic auth</p>
<p><b>-b</b></p>
<p>Use HTTP Basic auth. Causes explicit call to set Basic auth</p>
<p><b>-p</b> <i>num</i></p>
<p>TCP port number to listen on</p>
<p><b>-d</b> <i>seconds</i></p>
<p>Sleep timer to auto-shut the server</p>
<p><b>-f</b></p>
<p>Runs EST Server in FIPS MODE = ON</p>
<p><b>-6</b></p>
<p>Enable IPv6</p>
<p><b>-w</b></p>
<p>Dump the CSR to '/tmp/csr.p10' allowing for manual attribute capture on server</p>
<p><b>-?</b></p>
<p>Print this help message and exit</p>
<p><b>--keypass_stdin</b></p>
<p>Specify en-/decryption of private key, password read from STDIN</p>
<p><b>--keypass_arg</b></p>
<p>Specify en-/decryption of private key, password read from argument</p>
<p><b>--srp</b> <i>file</i></p>
<p>Enable TLS-SRP authentication of client using the specified SRP parameters file</p>
<p><b>--enforce-csr</b></p>
<p>Enable CSR attributes enforcement. The client must provide all the attributes in the CSR.</p>
<p><b>--token</b> <i>value</i></p>
<p>Use HTTP Bearer Token auth.</p>
<p><b>--enhcd_cert_auth</b></p>
<p>Enable Enhanced Certificate Auth mode</p>
<p><b>--enhcd_cert_local_nid</b> <i>nid</i></p>
<p>Sets the local PKI domain subject field NID to grab from the peer cert. If not set the commonName NID will be used</p>
<p><b>--cert_auth_ah_pwd</b> <i>value</i></p>
<p>Specify the auth header password to use in Enhanced Certificate Auth mode</p>
<p><b>--cert_auth_csr_check_on</b></p>
<p>Enable the CSR check during Enhanced Cert Auth</p>
<p><b>--enhcd_cert_mfg_name</b> <i>name</i></p>
<p>Sets name of the manufacturer to be registered This name is required when registering a manufacturer</p>
<p><b>--enhcd_cert_mfg_truststore</b> <i>file</i></p>
<p>Specifies a truststore file for an Enhanced Certificate Auth manufacturer to select the subject field based upon. This truststore is required when registering a manufacturer</p>
<p><b>--enhcd_cert_mfg_nid</b> <i>nid</i></p>
<p>Sets the subject field NID to grab from the peer cert when that cert came from the manufacturer. If not set the commonName NID will be used</p>
<p><b>--enable-brski</b></p>
<p>Enable BRSKI bootstrapping support.</p>
<p><b>--perf-timers-on</b></p>
<p>Enable the performance timers in server</p> <h2>COPYRIGHT &amp; LICENSE</h2>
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
<p>This manpage is based on estserver's usage output and the included documentation. It was written for the Debian project by Christoph Biedl &lt;debian.axhn@manchmal.in-ulm.de&gt; but may be used by others.</p>
