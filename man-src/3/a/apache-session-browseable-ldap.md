---
title: "Apache::Session::Browseable::LDAP(3)"
name: "apache-session-browseable-ldap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-ldap/"
description: "Apache::Session::Browseable::LDAP – An implementation of Apache::Session::LDAP"
---

<p>Apache::Session::Browseable::LDAP – An implementation of Apache::Session::LDAP</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::Session::Browseable::LDAP;
  tie %hash, 'Apache::Session::Browseable::LDAP', $id, {
    ldapServer           =&gt; 'ldap://localhost:389',
    ldapConfBase         =&gt; 'dmdName=applications,dc=example,dc=com',
    ldapBindDN           =&gt; 'cn=admin,dc=example,dc=com',
    ldapBindPassword     =&gt; 'pass',
    Index                =&gt; 'uid ipAddr',
    ldapObjectClass      =&gt; 'applicationProcess',
    ldapAttributeId      =&gt; 'cn',
    ldapAttributeContent =&gt; 'description',
    ldapAttributeIndex   =&gt; 'ou',
    ldapVerify           =&gt; 'require',
    ldapCAFile           =&gt; '/etc/ssl/certs/ca-certificates.crt',
    ldapTimeout          =&gt; 10,
  };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses an LDAP directory to store datas.</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
