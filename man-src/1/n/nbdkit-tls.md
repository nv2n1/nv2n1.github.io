---
title: "nbdkit-tls(1)"
name: "nbdkit-tls"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-tls/"
description: "nbdkit-tls – authentication and encryption of NBD connections (sometimes called \"SSL\")"
---

<p>nbdkit-tls – authentication and encryption of NBD connections (sometimes called &quot;SSL&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit [--tls=off|on|require]
        [--tls-certificates=/path/to/certificates]
        [--tls-psk=/path/to/pskfile]
        [--tls-verify-peer]
        PLUGIN [...]</code></pre><h2>DESCRIPTION</h2>
<p>TLS (authentication and encryption, sometimes incorrectly called &quot;SSL&quot;) is supported if nbdkit was compiled with GnuTLS. This allows the server to verify that the client is allowed access, and to encrypt the contents of the protocol in transit over the network.</p>
<p>TLS can be disabled or enabled by specifying either <i>--tls=off</i> or <i>--tls=on</i>. With <i>--tls=off</i>, if a client tries to use TLS to connect, it will be rejected by the server (in other words, as if the server doesn't support TLS).</p>
<p><i>--tls=on</i> means that the client may choose to connect either with or without TLS.</p>
<p><i>--tls=require</i> enables TLS <b>and</b> rejects all non-TLS connection attempts. This prevents downgrade attacks where a malicious proxy pretends not to support TLS in order to force either the client or server to communicate in plaintext.</p> <h3>Example</h3>
<p>If certificates have been set up correctly then you should be able to start a TLS server by doing:</p>

<pre> nbdkit --tls=require memory 1G
</pre>
<p>and connect to it by doing:</p>

<pre> nbdinfo nbds://localhost
</pre>
<p>If certificates are in a non-standard directory and you have libnbd ≥ 1.10:</p>

<pre> nbdkit --tls=require --tls-certificates=/certs memory 1G
 nbdinfo nbds://localhost?tls-certificates=/certs
</pre> <h3>TLS with X.509 certificates</h3>
<p>When nbdkit starts up, it loads TLS certificates from some built-in paths, or from the directory specified by the <i>--tls-certificates</i> option.</p>
<p>In this directory, nbdkit expects to find several files:</p>
<dl> 
<dt><i>ca-cert.pem</i></dt> 
<dd>The Certificate Authority certificate.</dd> 
<dt><i>server-cert.pem</i></dt> 
<dd>The server certificate.</dd> 
<dt><i>server-cert-N.pem</i></dt> 
<dd>(Optional) Additional server certificates (where &quot;N&quot; is 0, 1, ...)</dd> 
<dt><i>server-key.pem</i></dt> 
<dd>The server private key.</dd> 
<dt><i>server-key-N.pem</i></dt> 
<dd>(Optional) Additional server private keys (where &quot;N&quot; is 0, 1, ...)</dd> 
<dt><i>ca-crl.pem</i></dt> 
<dd>(Optional) The certificate revocation list.</dd>
</dl>
<p><i>Setting up the Certificate Authority</i></p>
<p>This step only needs to be done once per organization. It may be that your organization already has a CA.</p>

<pre> $ certtool --generate-privkey &gt; ca-key.pem
 $ chmod 0600 ca-key.pem
</pre>
<p>The <i>ca-key.pem</i> file is the CA private key and is <i>extremely</i> sensitive data. With possession of this key, anyone can create certificates pretending to be your organization!</p>
<p>To create the CA certificate file:</p>

<pre> $ cat &gt; ca.info &lt;&lt;EOF
 cn = Name of your organization
 ca
 cert_signing_key
 EOF
 $ certtool --generate-self-signed \
            --load-privkey ca-key.pem \
            --template ca.info \
            --outfile ca-cert.pem
</pre>
<p><i>Issuing a server certificate for the nbdkit server</i></p>
<p>Each nbdkit server (or host) needs a secret key and certificate.</p>

<pre> $ certtool --generate-privkey &gt; server-key.pem
 $ chmod 0600 server-key.pem
</pre>
<p>The server key file is sensitive. Setting the mode to 0600 helps to prevent other users on the same machine from reading it.</p>
<p>The common name (&quot;cn&quot; below) field must be the fully qualified hostname that the client connects to. However most clients and servers including nbdkit support the Subject Alternative Name extension (RFC 2818) which uses the &quot;dns_name&quot; and &quot;ip_address&quot; fields and deprecates &quot;cn&quot;.</p>

<pre> $ cat &gt; server.info &lt;&lt;EOF
 organization = Name of your organization
 cn = nbd-server.example.com
 dns_name = nbd-server
 dns_name = nbd-server.example.com
 ip_address = 10.0.1.2
 ip_address = 2001:24::92
 tls_www_server
 encryption_key
 signing_key
 EOF
 $ certtool --generate-certificate \
            --load-ca-certificate ca-cert.pem \
            --load-ca-privkey ca-key.pem \
            --load-privkey server-key.pem \
            --template server.info \
            --outfile server-cert.pem
</pre>
<p><i>Issuing and checking client certificates</i></p>
<p><b>Note:</b> You don't need to create client certificates unless you want to check and limit which clients can connect to nbdkit. <b>nbdkit does</b> <b>not check client certificates</b> unless you specify the <i>--tls-verify-peer</i> option on the command line. There are other methods for limiting access to nbdkit including <b>nbdkit-ip-filter</b>(1).</p>
<p>For each client you should generate a private key and a client certificate:</p>

<pre> $ certtool --generate-privkey &gt; client-key.pem
 $ chmod 0600 client-key.pem
</pre>
<p>The client key file is sensitive.</p>
<p>The client DNS name (&quot;cn&quot; below) is the client's name for information only.</p>

<pre> $ cat &gt; client.info &lt;&lt;EOF
 country = US
 state = New York
 locality = New York
 organization = Name of your organization
 cn = client.example.com
 tls_www_client
 encryption_key
 signing_key
 EOF
 $ certtool --generate-certificate \
            --load-ca-certificate ca-cert.pem \
            --load-ca-privkey ca-key.pem \
            --load-privkey client-key.pem \
            --template client.info \
            --outfile client-cert.pem
</pre>
<p>Client certificates do <i>not</i> need to be present anywhere on the nbdkit host. You don't need to copy them into nbdkit's TLS certificates directory. The security comes from the fact that the client must present a client certificate signed by the Certificate Authority, and nbdkit can check this because it has the <i>ca-cert.pem</i> file.</p>
<p>To enable checking of client certificates, specify the <i>--tls-verify-peer</i> option on the command line. Clients which don't present a valid certificate (eg. not signed, incorrect signature) are denied. Also denied are clients which present a valid certificate signed by another CA. Also denied are clients with certificates added to the certificate revocation list (<i>ca-crl.pem</i>).</p> <h3>Connecting nbd-client to nbdkit with TLS certificates</h3>
<p>With the TLS certificates files generated above in the current directory (&quot;.&quot;) you can use:</p>

<pre> nbdkit --tls=require --tls-certificates=. --tls-verify-peer memory 1G
 nbd-client /dev/nbd0 \
           -cacertfile ca-cert.pem \
           -certfile client-cert.pem \
           -keyfile client-key.pem
</pre>
<p><i>--tls-verify-peer</i> is only required if you want to check the client certificate. If you want to allow any client to connect then you can omit it.</p> <h3>TLS with Pre-Shared Keys (PSK)</h3>
<p>As a simpler alternative to TLS certificates, you may use pre-shared keys to authenticate clients.</p>
<p>Create a PSK file containing one or more &quot;username:key&quot; pairs. It is easiest to use <b>psktool</b>(1) for this:</p>

<pre> mkdir -m 0700 /tmp/keys
 psktool -u alice -p /tmp/keys/keys.psk
</pre>
<p>The PSK file contains the hex-encoded random keys in plaintext. Any client which can read this file will be able to connect to the server.</p>
<p>Use the nbdkit <i>--tls-psk</i> option to start the server:</p>

<pre> nbdkit --tls=require --tls-psk=/tmp/keys/keys.psk file disk.img
</pre>
<p>This option overrides X.509 certificate authentication.</p>
<p>Clients must supply one of the usernames in the PSK file and the corresponding key in order to connect.</p>
<p>An example of connecting using <b>nbdinfo</b>(1) using an NBD URI is:</p>

<pre> nbdinfo 'nbds://alice@localhost?tls-psk-file=/tmp/keys/keys.psk'
</pre>
<p>An example of connecting using <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) is:</p>

<pre> qemu-img info \
   --object tls-creds-psk,id=tls0,dir=/tmp/keys,username=alice,endpoint=client \
   --image-opts \
   file.driver=nbd,file.host=localhost,file.port=10809,file.tls-creds=tls0,file.export=/
</pre> <h3>Default TLS behaviour</h3>
<p>If nbdkit was compiled without GnuTLS support, then TLS is disabled and TLS connections will be rejected (as if <i>--tls=off</i> was specified on the command line). Also it is impossible to turn on TLS in this scenario. You can tell if nbdkit was compiled without GnuTLS support because &quot;nbdkit --dump-config&quot; will contain &quot;tls=no&quot;.</p>
<p>If TLS certificates cannot be loaded either from the built-in path or from the directory specified by <i>--tls-certificates</i>, then TLS defaults to disabled. Turning TLS on will give a warning (<i>--tls=on</i>) or error (<i>--tls=require</i>) about the missing certificates.</p>
<p>If TLS certificates can be loaded from the built-in path or from the <i>--tls-certificates</i> directory, then TLS will by default be enabled (like <i>--tls=on</i>), but it is not required. Clients can choose whether or not to use TLS and whether or not to present certificates.</p>
<p>TLS client certificates are <i>not</i> checked by default unless you specify <i>--tls-verify-peer</i>.</p>
<p>If the <i>--tls-psk</i> option is used then TLS is enabled (but <i>not</i> required). To ensure that all clients are authorized you must use <i>--tls=require</i>.</p>
<p>Each of these defaults is insecure to some extent (including <i>--tls=on</i> which could be subject to a downgrade attack). If you expect TLS then it is best to specify <i>--tls=require</i>, and if you want to check client certificates, additionally use the <i>--tls-verify-peer</i> option.</p> <h3>Controlling TLS fallback to plaintext</h3>
<p>When <i>--tls=on</i> is used, the connection can fall back to plaintext. You can use <b>nbdkit-tls-fallback-filter</b>(1) to provide safe fallback content to plaintext connections. With this filter the underlying plugin content is only served on secure connections.</p>
<p>Alternatively a plugin may wish to serve different content depending on whether the client is using TLS. The function <b>nbdkit_is_tls</b>(3) can be used during the &quot;.open&quot; callback for that purpose.</p> <h3>NBD URIs for TLS</h3>
<p>Tools such <b>nbdcopy</b>(1), <b>nbdinfo</b>(1) and <b>nbdsh</b>(1) (from <b>libnbd</b>(3)) allow you to use &quot;nbds://&quot; or &quot;nbds+unix://&quot; URIs to connect to nbdkit servers using TLS.</p>
<p>The syntax is fully documented in the NBD URI specification: https://github.com/NetworkBlockDevice/nbd/blob/master/doc/uri.md. This section contains an outline. You can also find further examples in <b>nbd_connect_uri</b>(3).</p>
<p>Use the nbdkit <i>--print-uri</i> option to print the URI when nbdkit starts up.</p>
<dl> 
<dt><b>nbds://</b>example.com</dt> 
<dd>Connect over TCP with TLS, to &quot;example.com&quot; port 10809. If the server does not support TLS then this will fail.</dd> 
<dt><b>nbds+unix:///?socket=</b>SOCKET</dt> 
<dd>As above, but connect over a Unix domain socket called <i>SOCKET</i>.</dd> 
<dt><b>nbds+unix:///?socket=</b>SOCKET<b>&amp;tls-certificates=</b>DIR</dt> 
<dd>As above, but specify the directory <i>DIR</i> containing TLS certificates (used by the client to verify the server, and to present client authentication to the server). Note this requires libnbd ≥ 1.10.</dd> 
<dt><b>nbds+unix:///?socket=</b>SOCKET<b>&amp;tls-psk-file=</b>FILENAME</dt> 
<dd>As above, but use TLS with Pre-Shared Keys (PSK), stored in the secrets file <i>FILENAME</i>.</dd> 
<dt><b>nbds+unix://</b>alice<b>@/?socket=</b>SOCKET<b>&amp;tls-psk-file=</b>FILENAME</dt> 
<dd>As above, but use &quot;alice&quot; as the username.</dd>
</dl> <h3>Default location of certificates</h3>
<p>Without <i>--tls-certificates</i> nbdkit and libnbd look in several locations for certificates.</p>
<p>If nbdkit is started as a non-root user (note this does not include use of the <i>-u</i> or <i>-g</i> options), nbdkit looks in each of these paths in turn:</p>

<pre> $HOME/.pki/nbdkit/
 $HOME/.config/pki/nbdkit/
</pre>
<p>If nbdkit is started as root:</p>

<pre> $sysconfdir/pki/nbdkit/
</pre>
<p>where $sysconfdir is set when nbdkit is compiled, usually <i>/etc</i>. (Use &quot;nbdkit --dump-config&quot; and look at the &quot;root_tls_certificates_dir&quot; setting to get the actual directory built into the binary.)</p>
<p>In libnbd the paths are different. For non-root:</p>

<pre> $HOME/.pki/libnbd/
 $HOME/.config/pki/libnbd/
</pre>
<p>For root:</p>

<pre> $sysconfdir/pki/libnbd/
</pre>
<p>In nbdkit you can override these directories by using <i>--tls-certificates=/path/to/certificates</i>.</p>
<p>In libnbd you can use <b>nbd_set_tls_certificates</b>(3). In libnbd ≥ 1.10 you can append &quot;&amp;tls-certificates=/path/to/certificates&quot; to URIs.</p> <h3>Choice of TLS algorithms</h3>
<p>TLS has a bewildering choice of algorithms that can be used. These are controlled by the TLS priority string, described in full in the section &quot;Priority strings&quot; in the GnuTLS manual</p>
<p>If not set anywhere, this defaults to &quot;NORMAL&quot; which, to quote the GnuTLS documentation:</p>

<p>&quot;&quot;NORMAL&quot; means all &quot;secure&quot; ciphersuites. The 256-bit ciphers are included as a fallback only. The ciphers are sorted by security margin.&quot;</p>
<p>The nbdkit default can also be set either at &quot;./configure&quot; time or at run time.</p>
<p>You can set the TLS priority so that it can be read from a file:</p>

<pre> ./configure --with-tls-priority=@SYSTEM
</pre>
<p>which means use the policy from <i>/etc/crypto-policies/config</i>, or</p>

<pre> ./configure --with-tls-priority=@NBDKIT,SYSTEM
</pre>
<p>which means use the policy from <i>/etc/crypto-policies/local.d/nbdkit.config</i> and fall back to <i>/etc/crypto-policies/config</i> if the first file does not exist.</p>
<p>At run time, the TLS priority string can be overridden using the nbdkit <i>--tls-priority</i> option.</p> <h3>Debugging TLS connections</h3>
<p>Encrypted connections makes snooping on network traffic with Wireshark impossible, by design.</p>
<p>The TLS library used by nbdkit, called gnutls, supports the &quot;SSLKEYLOGFILE&quot; standard: https://web.archive.org/web/20200118013150/https://developer.mozilla.org/en-US/docs/Mozilla/Projects/NSS/Key_Log_Format</p>
<p>Before running nbdkit set the environment variable to point to a log file (note it will append to the file if it already exists):</p>

<pre> SSLKEYLOGFILE=/tmp/keylog nbdkit [...]
</pre>
<p>In Wireshark go to Edit → Preferences → Protocols → TLS and set (Pre)-Master-Secret log filename to the log file name. Wireshark should be able to see the unencrypted traffic. For further information read: https://wiki.wireshark.org/TLS#using-the-pre-master-secret</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-luks-filter</b>(1), <b>nbdkit-tls-fallback-filter</b>(1), <b>nbdkit_is_tls</b>(3), <b>nbdkit_peer_tls_dn</b>(3), <b>nbdkit_peer_tls_issuer_dn</b>(3), <b>nbdcopy</b>(1), <b>nbdfuse</b>(1), <b>nbdinfo</b>(1), <b>nbdsh</b>(1), <b>nbd_connect_uri</b>(3), <b>nbd_set_tls</b>(3), <b>nbd_set_tls_certificates</b>(3), <b>psktool</b>(1), https://github.com/NetworkBlockDevice/nbd/blob/master/doc/proto.md, https://github.com/NetworkBlockDevice/nbd/blob/master/doc/uri.md, https://nbd.sourceforge.io/.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p>
<p>Pino Toscano</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
