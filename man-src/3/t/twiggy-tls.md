---
title: "Twiggy::TLS(3)"
name: "twiggy-tls"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twiggy-tls/"
description: "Twiggy::TLS – Twiggy server with TLS support."
---

<p>Twiggy::TLS – Twiggy server with TLS support.</p> <h2>SYNOPSIS</h2>
<pre><code>    twiggy --server Twiggy::TLS --tls-key key.pem --tls-cert cert.pem</code></pre><p>See "ATTRIBUTES" for more details.</p><pre><code>    use Twiggy::Server::TLS;
    my $server = Twiggy::Server::TLS-&gt;new(
        host     =&gt; $host,
        port     =&gt; $port,
        tls_key  =&gt; $key_filename,
        tls_cert =&gt; $cert_filename
    );
    $server-&gt;register_service($app);
    AE::cv-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>Twiggy::TLS extends Twiggy with a TLS support.</p> <h2>ATTRIBUTES</h2>
<p>All files must be in PEM format. You can merge multiply entities in a one file (like server key and certificate).</p> <h3>tls_version</h3>
<p>Sets the version of the SSL protocol used to transmit data. The default is &quot;SSLv23:!SSLv2&quot;. See &quot;SSL_version&quot; of IO::Socket::SSL for other values.</p> <h3>tls_ciphers</h3>
<p>This directive describes the list of cipher suites the server supports for establishing a secure connection. Cipher suites are specified in the OpenSSL cipherlist format &lt;http://www.openssl.org/docs/apps/ciphers.html#CIPHER_STRINGS&gt;.</p>
<p>The default is &quot;HIGH:!aNULL:!MD5&quot;.</p> <h3>tls_key</h3>
<p>Path to the server private key file.</p> <h3>tls_cert</h3>
<p>Path to the server certificate file.</p> <h3>tls_verify</h3>
<p>Controls the verification of the peer identity. Possible values are:</p>
<dl> 
<dt>&quot;off&quot;</dt> 
<dd>Default. Disable peer verification.</dd> 
<dt>&quot;on&quot;</dt> 
<dd>Request peer certificate and verify it against CA. You can specify CA certificate with &quot;tls_ca&quot; option.</dd> 
<dt>&quot;optional&quot;</dt> 
<dd>Same as &quot;on&quot;, but allows users that has not passed verification.</dd>
</dl> <h3>tls_ca</h3>
<p>Path to file that contains CA certificate. Used for peer verification.</p> <h2>TLS INFORMATION</h2>
<p>TLS connection information stored in the environment key &quot;psgi.tls&quot;, see Twiggy::TLS::Info.</p> <h2>DEBUGGING</h2>
<p>You can set the &quot;TWIGGY_DEBUG&quot; environment variable to get diagnostic information.</p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Serhii Zasenko</p> <h2>SEE ALSO</h2>
<p>Twiggy</p>
