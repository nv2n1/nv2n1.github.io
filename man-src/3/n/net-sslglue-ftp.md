---
title: "Net::SSLGlue::FTP(3)"
name: "net-sslglue-ftp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sslglue-ftp/"
description: "Net::SSLGlue::FTP – extend Net::FTP for FTPS (SSL) and IPv6"
---

<p>Net::SSLGlue::FTP – extend Net::FTP for FTPS (SSL) and IPv6</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SSLGlue::FTP;
    # SSL right from start
    my $ftps = Net::FTP-&gt;new( $host,
        SSL =&gt; 1,
        SSL_ca_path =&gt; ...
    );
    # SSL through upgrade of plain connection
    my $ftp = Net::FTP-&gt;new( $host );
    $ftp-&gt;starttls( SSL_ca_path =&gt; ... );
    # change protection mode to unencrypted|encrypted
    $ftp-&gt;prot('C'); # clear
    $ftp-&gt;prot('P'); # protected</code></pre><h2>DESCRIPTION</h2>
<p>Net::SSLGlue::FTP extends Net::FTP so one can either start directly with SSL or switch later to SSL using starttls method (AUTH TLS command). If IO::Socket::IP or IO::Socket::INET6 are installed it will also transparently use IPv6.</p>
<p>By default it will take care to verify the certificate according to the rules for FTP implemented in IO::Socket::SSL.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>The method &quot;new&quot; of Net::FTP is now able to start directly with SSL when the argument &quot;&lt;SSL =&quot; 1&gt;&gt; is given. One can give the usual &quot;SSL_*&quot; parameter of IO::Socket::SSL to &quot;Net::FTP::new&quot;.</dd> 
<dt>starttls</dt> 
<dd>If the connection is not yet SSLified it will issue the &quot;AUTH TLS&quot; command and change the object, so that SSL will now be used.</dd> 
<dt>peer_certificate ...</dt> 
<dd>Once the SSL connection is established you can use this method to get information about the certificate. See the IO::Socket::SSL documentation.</dd>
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
<p>IO::Socket::SSL, Net::FTP, Net::SSLGlue::Socket</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2013, Steffen Ullrich. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
