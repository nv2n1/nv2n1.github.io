---
title: "nbdkit_peer_tls_issuer_dn(3)"
name: "nbdkit_peer_tls_issuer_dn"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_peer_tls_issuer_dn/"
description: "nbdkit_peer_tls_dn, nbdkit_peer_tls_issuer_dn – read the client TLS X.509 Distinguished Name"
---

<p>nbdkit_peer_tls_dn, nbdkit_peer_tls_issuer_dn – read the client TLS X.509 Distinguished Name</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 char *nbdkit_peer_tls_dn (void);
 char *nbdkit_peer_tls_issuer_dn (void);</code></pre><h2>DESCRIPTION</h2>
<p>If all of these conditions are met:</p>
<ul> <li>the client connects over TLS (see <b><a href="/docs/linux/man/1-nbdkit-tls/">nbdkit-tls</a></b>(1))</li> <li>the TLS connection is using X.509 certificates</li> <li>the client presents a client certificate</li> <li>the nbdkit <i>--tls-verify-peer</i> option is used</li>
</ul>
<p>then these APIs can be used to get the Distinguished Name (DN) of the certificate or the certificate's issuer. The issuer is the Certificate Authority (CA) that issued the client certificate.</p>
<p>The DN is returned as a string of the form &quot;CN=xx,O=yy,[...]C=zz&quot; (see RFC 4514 for the exact format).</p>
<p>If the DN is not available, &quot;&quot; is returned (this is not an error).</p>
<p><b><a href="/docs/linux/man/1-nbdkit-ip-filter/">nbdkit-ip-filter</a></b>(1) can be used to filter client connections by the DN.</p> <h3>EXAMPLE CERTIFICATE AND DISTINGUISHED NAME</h3>
<p>Please see <b><a href="/docs/linux/man/1-nbdkit-tls/">nbdkit-tls</a></b>(1) for details of how to generate client certificates. Following those instructions, if you were to generate a client certificate from this <i>client.info</i> input:</p>

<pre> country = US
 state = New York
 locality = New York
 organization = BigCo
 cn = client.example.com
 tls_www_client
 encryption_key
 signing_key
</pre>
<p>and sign it with this Certificate Authority <i>ca.info</i>:</p>

<pre> cn = BigCo
 ca
 cert_signing_key
</pre>
<p>then the client certificate DN would be:</p>

<pre> CN=client.example.com,O=BigCo,L=New York,ST=New York,C=US
</pre>
<p>and the issuer DN would be:</p>

<pre> CN=BigCo
</pre> <h2>RETURN VALUE</h2>
<p>On success both of these functions return a TLS Distinguished Name as a string, or &quot;&quot;. The caller must free this string.</p>
<p>If there is an error they call <b>nbdkit_error</b>(3) and return &quot;NULL&quot;.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.peer_tls_dn : unit -&gt; string
 NBDKit.peer_tls_issuer_dn : unit -&gt; string
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 dn = nbdkit.peer_tls_dn()
 dn = nbdkit.peer_tls_issuer_dn()
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_peer_tls_dn&quot; and &quot;nbdkit_peer_tls_issuer_dn&quot; were added in nbdkit 1.40.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-nbdkit-tls/">nbdkit-tls</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit-ip-filter/">nbdkit-ip-filter</a></b>(1), <b>nbdkit_is_tls</b>(3), <b>nbdkit_peer_name</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
