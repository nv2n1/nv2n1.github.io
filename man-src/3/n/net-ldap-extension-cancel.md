---
title: "Net::LDAP::Extension::Cancel(3)"
name: "net-ldap-extension-cancel"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-extension-cancel/"
description: "Net::LDAP::Extension::Cancel – LDAP Cancel Operation"
---

<p>Net::LDAP::Extension::Cancel – LDAP Cancel Operation</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Constant qw(LDAP_SUCCESS LDAP_CANCELED)
 use Net::LDAP::Extension::Cancel;
 $ldap = Net::LDAP-&gt;new( 'ldap.mydomain.eg' );
 $ldap-&gt;bind('cn=Joe User,cn=People,dc=example,dc=com',
             password =&gt; 'secret');
 $search = $ldap-&gt;search(
                        base     =&gt; 'c=US',
                        filter   =&gt; '(&amp;(sn=Barr) (o=Texas Instruments))',
                        callback =&gt; \&amp;process_entry, # Call this sub for each entry
                      );
 $mesg = $ldap-&gt;cancel($search);
 die "error :", $mesg-&gt;code(), ": ", $mesg-&gt;error()
   if ($mesg-&gt;code() != LDAP_CANCELED &amp;&amp; mesg-&gt;code() != LDAP_SUCCESS);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Extension::Cancel&quot; implements the &quot;Cancel&quot; extended LDAPv3 operation as described in RFC 3909.</p>
<p>The &quot;Cancel&quot; extended operation is very similar to the &quot;Abandon&quot; standard operation, and has the same call signature. Unlike the &quot;Abandon&quot; operation, it has a response which provides an indication of its outcome.</p>
<p>It implements no object by itself but extends the Net::LDAP object by another method:</p> <h2>METHODS</h2>
<dl> 
<dt>cancel ( OPERATION, OPTIONS )</dt> 
<dd>Cancel an outstanding operation. &quot;OPERATION&quot; may be a number or an object which is a sub-class of Net::LDAP::Message, returned from a previous method call. <p>OPTIONS is a list of key/value pairs. The following keys are recognized:</p> </dd>
</dl> <dl> 
<dt>control =&gt; CONTROL</dt> 
 
<dt>control =&gt; [ CONTROL, .. ]</dt> 
<dd>Control(s) to be passed to the operation.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Extension</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
