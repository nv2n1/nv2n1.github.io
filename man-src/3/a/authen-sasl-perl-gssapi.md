---
title: "Authen::SASL::Perl::GSSAPI(3)"
name: "authen-sasl-perl-gssapi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-sasl-perl-gssapi/"
description: "Authen::SASL::Perl::GSSAPI – GSSAPI (Kerberosv5) Authentication class"
---

<p>Authen::SASL::Perl::GSSAPI – GSSAPI (Kerberosv5) Authentication class</p> <h2>VERSION</h2>
<p>version 2.2000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Authen::SASL qw(Perl);
  $sasl = Authen::SASL-&gt;new( mechanism =&gt; 'GSSAPI' );
  $sasl = Authen::SASL-&gt;new( mechanism =&gt; 'GSSAPI',
                             callback =&gt; { pass =&gt; $mycred });
  $sasl-&gt;client_start( $service, $host );</code></pre><h2>DESCRIPTION</h2>
<p>This method implements the client part of the GSSAPI SASL algorithm, as described in RFC 2222 section 7.2.1 resp. draft-ietf-sasl-gssapi-XX.txt.</p>
<p>With a valid Kerberos 5 credentials cache (aka TGT) it allows to connect to <i>service</i>@<i>host</i> given as the first two parameters to Authen::SASL's <b>client_start()</b> method. Alternatively, a GSSAPI::Cred object can be passed in via the Authen::SASL callback hash using the `pass' key.</p>
<p>Please note that this module does not currently implement a SASL security layer following authentication. Unless the connection is protected by other means, such as TLS, it will be vulnerable to man-in-the-middle attacks. If security layers are required, then the Authen::SASL::XS GSSAPI module should be used instead.</p> <h3>CALLBACK</h3>
<p>The callbacks used are:</p>
<dl> 
<dt>authname</dt> 
<dd>The authorization identity to be used in SASL exchange</dd> 
<dt>gssmech</dt> 
<dd>The GSS mechanism to be used in the connection</dd> 
<dt>pass</dt> 
<dd>The GSS credentials to be used in the connection (optional)</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #! /usr/bin/perl -w
 use strict;
use warnings;
 use Net::LDAP 0.33;
 use Authen::SASL 2.10;
 # -------- Adjust to your environment --------
 my $adhost      = 'theserver.bla.net';
 my $ldap_base   = 'dc=bla,dc=net';
 my $ldap_filter = '(&amp;(sAMAccountName=BLAAGROL))';
 my $sasl = Authen::SASL-&gt;new(mechanism =&gt; 'GSSAPI');
 my $ldap;
 eval {
     $ldap = Net::LDAP-&gt;new($adhost,
                            onerror =&gt; 'die')
       or  die &quot;Cannot connect to LDAP host '$adhost': '$@'&quot;;
     $ldap-&gt;bind(sasl =&gt; $sasl);
 };
 if ($@) {
     chomp $@;
     die   &quot;\nBind error         : $@&quot;,
           &quot;\nDetailed SASL error: &quot;, $sasl-&gt;error,
           &quot;\nTerminated&quot;;
 }
 print &quot;\nLDAP bind() succeeded, working in authenticated state&quot;;
 my $mesg = $ldap-&gt;search(base   =&gt; $ldap_base,
                          filter =&gt; $ldap_filter);
 # -------- evaluate $mesg
</pre> <h3>PROPERTIES</h3>
<p>The properties used are:</p>
<dl> 
<dt>maxbuf</dt> 
<dd>The maximum buffer size for receiving cipher text</dd> 
<dt>minssf</dt> 
<dd>The minimum SSF value that should be provided by the SASL security layer. The default is 0</dd> 
<dt>maxssf</dt> 
<dd>The maximum SSF value that should be provided by the SASL security layer. The default is 2**31</dd> 
<dt>externalssf</dt> 
<dd>The SSF value provided by an underlying external security layer. The default is 0</dd> 
<dt>ssf</dt> 
<dd>The actual SSF value provided by the SASL security layer after the SASL authentication phase has been completed. This value is read-only and set by the implementation after the SASL authentication phase has been completed.</dd> 
<dt>maxout</dt> 
<dd>The maximum plaintext buffer size for sending data to the peer. This value is set by the implementation after the SASL authentication phase has been completed and a SASL security layer is in effect.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Authen::SASL, Authen::SASL::Perl</p> <h2>AUTHORS</h2>
<p>Written by Simon Wilkinson, with patches and extensions by Achim Grolms and Peter Marschall.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 Simon Wilkinson, Achim Grolms and Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
