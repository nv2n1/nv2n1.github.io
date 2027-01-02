---
title: "Net::SSLGlue::SMTP(3)"
name: "net-sslglue-smtp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sslglue-smtp/"
description: "Net::SSLGlue::SMTP – make Net::SMTP able to use SSL"
---

<p>Net::SSLGlue::SMTP – make Net::SMTP able to use SSL</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SSLGlue::SMTP;
    my $smtp_ssl = Net::SMTP-&gt;new( $host,
        SSL =&gt; 1,
        SSL_ca_path =&gt; ...
    );
    my $smtp_plain = Net::SMTP-&gt;new( $host );
    $smtp_plain-&gt;starttls( SSL_ca_path =&gt; ... );</code></pre><h2>DESCRIPTION</h2>
<p>Net::SSLGlue::SMTP extends Net::SMTP so one can either start directly with SSL or switch later to SSL using the STARTTLS command.</p>
<p>By default it will take care to verify the certificate according to the rules for SMTP implemented in IO::Socket::SSL.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>The method &quot;new&quot; of Net::SMTP is now able to start directly with SSL when the argument &quot;&lt;SSL =&quot; 1&gt;&gt; is given. In this case it will not create an IO::Socket::INET object but an IO::Socket::SSL object. One can give the usual &quot;SSL_*&quot; parameter of IO::Socket::SSL to &quot;Net::SMTP::new&quot;.</dd> 
<dt>starttls</dt> 
<dd>If the connection is not yet SSLified it will issue the STARTTLS command and change the object, so that SSL will now be used. The usual &quot;SSL_*&quot; parameter of IO::Socket::SSL will be given.</dd> 
<dt>peer_certificate ...</dt> 
<dd>Once the SSL connection is established the object is derived from IO::Socket::SSL so that you can use this method to get information about the certificate. See the IO::Socket::SSL documentation.</dd>
</dl>
<p>All of these methods can take the &quot;SSL_*&quot; parameter from IO::Socket::SSL to change the behavior of the SSL connection. The following parameters are especially useful:</p>
<dl> 
<dt>SSL_ca_path, SSL_ca_file</dt> 
<dd>Specifies the path or a file where the CAs used for checking the certificates are located. This is typically &quot;etc/ssl/certs&quot; on UNIX systems.</dd> 
<dt>SSL_verify_mode</dt> 
<dd>If set to 0, verification of the certificate will be disabled. By default it is set to 1 which means that the peer certificate is checked.</dd> 
<dt>SSL_verifycn_name</dt> 
<dd>Usually the name given as the hostname in the constructor is used to verify the identity of the certificate. If you want to check the certificate against another name you can specify it with this parameter.</dd>
</dl> <h2>SEE ALSO</h2>
<p>IO::Socket::SSL, Net::SMTP</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2008, Steffen Ullrich. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
