---
title: "Apache::Session::Browseable::Store::LDAP(3)"
name: "apache-session-browseable-store-ldap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-store-ldap/"
description: "Apache::Session::Browseable::Store::LDAP – Use LDAP to store persistent objects"
---

<p>Apache::Session::Browseable::Store::LDAP – Use LDAP to store persistent objects</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Browseable::Store::LDAP;
 my $store = new Apache::Session::Browseable::Store::LDAP;
 $store-&gt;insert($ref);
 $store-&gt;update($ref);
 $store-&gt;materialize($ref);
 $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the storage interface of Apache::Session. The serialized objects are stored in an LDAP directory file using the Net::LDAP Perl module.</p> <h2>OPTIONS</h2>
<p>This module requires one argument in the usual Apache::Session style. The keys ldapServer, ldapBase, ldapBindDN, ldapBindPassword are required. The key ldapPort, ldapObjectClass, ldapAttributeId, ldapAttributeContent, ldapAttributeIndex, and ldapRaw are optional. Example:</p>

<pre> tie %s, 'Apache::Session::Browseable::LDAP', undef,
    {
        ldapServer           =&gt; 'localhost',
        ldapBase             =&gt; 'dc=example,dc=com',
        ldapBindDN           =&gt; 'cn=admin,dc=example,dc=com',
        ldapBindPassword     =&gt; 'pass',
        Index                =&gt; 'uid ipAddr',
        ldapObjectClass      =&gt; 'applicationProcess',
        ldapAttributeId      =&gt; 'cn',
        ldapAttributeContent =&gt; 'description',
        ldapAttributeIndex   =&gt; 'ou',
        ldapRaw              =&gt; '(?i:^jpegPhoto|;binary)',
    };
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 281:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Clément'. Assuming UTF-8</dd>
</dl>
