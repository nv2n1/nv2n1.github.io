---
title: "Apache::Session::Store::LDAP(3)"
name: "apache-session-store-ldap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-store-ldap/"
description: "Apache::Session::Store::LDAP – Use LDAP to store persistent objects"
---

<p>Apache::Session::Store::LDAP – Use LDAP to store persistent objects</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache::Session::Store::LDAP;
 my $store = new Apache::Session::Store::LDAP;
 $store-&gt;insert($ref);
 $store-&gt;update($ref);
 $store-&gt;materialize($ref);
 $store-&gt;remove($ref);</code></pre><h2>DESCRIPTION</h2>
<p>This module fulfills the storage interface of Apache::Session. The serialized objects are stored in an LDAP directory file using the Net::LDAP Perl module.</p> <h2>OPTIONS</h2>
<p>This module requires one argument in the usual Apache::Session style. The keys ldapServer, ldapBase, ldapBindDN, ldapBindPassword are required. The keys ldapPort, ldapObjectClass, ldapAttributeId, ldapAttributeContent are optional. Example:</p>

<pre> tie %s, 'Apache::Session::LDAP', undef,
    {
        ldapServer           =&gt; 'localhost',
        ldapBase             =&gt; 'dc=example,dc=com',
        ldapBindDN           =&gt; 'cn=admin,dc=example,dc=com',
        ldapBindPassword     =&gt; 'pass',
        ldapObjectClass      =&gt; 'applicationProcess',
        ldapAttributeId      =&gt; 'cn',
        ldapAttributeContent =&gt; 'description',
    };
</pre> <h2>AUTHOR</h2>
<p>Xavier Guimard, &lt;guimard@&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009, 2012 by Xavier Guimard Copyright (C) 2014, 2015 by Clement Oudot</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
