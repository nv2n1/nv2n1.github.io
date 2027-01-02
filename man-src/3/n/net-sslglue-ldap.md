---
title: "Net::SSLGlue::LDAP(3)"
name: "net-sslglue-ldap"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sslglue-ldap/"
description: "Net::SSLGlue::LDAP – proper certificate checking for ldaps in Net::LDAP"
---

<p>Net::SSLGlue::LDAP – proper certificate checking for ldaps in Net::LDAP</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SSLGlue::LDAP;
    local %Net::SSLGlue::LDAP = ( SSL_verifycn_name =&gt; $hostname_in_cert );
    my $ldap = Net::LDAP-&gt;new( $hostname, capath =&gt; ... );
    $ldap-&gt;start_tls;</code></pre><h2>DESCRIPTION</h2>
<p>Net::SSLGlue::LDAP modifies Net::LDAP so that it does proper certificate checking using the &quot;ldap&quot; SSL_verify_scheme from IO::Socket::SSL.</p>
<p>Because Net::LDAP does not have a mechanism to forward arbitrary parameters for the construction of the underlying socket these parameters can be set globally when including the package, or with local settings of the %Net::SSLGlue::LDAP::SSLopts variable.</p>
<p>All of the &quot;SSL_*&quot; parameters from IO::Socket::SSL can be used; the following parameter is especially useful:</p>
<dl> 
<dt>SSL_verifycn_name</dt> 
<dd>Usually the name given as the hostname in the constructor is used to verify the identity of the certificate. If you want to check the certificate against another name you can specify it with this parameter.</dd>
</dl>
<p>&quot;SSL_ca_path&quot;, &quot;SSL_ca_file&quot; for IO::Socket::SSL can be set with the &quot;capath&quot; and &quot;cafile&quot; parameters of Net::LDAP::new and &quot;SSL_verify_mode&quot; can be set with &quot;verify&quot;, but the meaning of the values differs (&quot;none&quot; is 0, e.g. disable certificate verification).</p> <h2>SEE ALSO</h2>
<p>IO::Socket::SSL, LWP, Net::LDAP</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2008, Steffen Ullrich. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
