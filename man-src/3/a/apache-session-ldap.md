---
title: "Apache::Session::LDAP(3)"
name: "apache-session-ldap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-ldap/"
description: "Apache::Session::LDAP – An implementation of Apache::Session"
---

<p>Apache::Session::LDAP – An implementation of Apache::Session</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::Session::LDAP;
  tie %hash, 'Apache::Session::LDAP', $id, {
    ldapServer           =&gt; 'ldap://localhost:389',
    ldapConfBase         =&gt; 'dmdName=applications,dc=example,dc=com',
    ldapBindDN           =&gt; 'cn=admin,dc=example,dc=com',
    ldapBindPassword     =&gt; 'pass',
    ldapObjectClass      =&gt; 'applicationProcess',
    ldapAttributeId      =&gt; 'cn',
    ldapAttributeContent =&gt; 'description',
    ldapVerify           =&gt; 'require',
    ldapCAFile           =&gt; '/etc/ssl/certs/ca-certificates.crt',
  };</code></pre><h2>DESCRIPTION</h2>
<p>This module is an implementation of Apache::Session. It uses an LDAP directory to store datas.</p> <h2>AUTHOR</h2>
<p>Xavier Guimard, &lt;x.guimard@free.fr&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009, 2012 by Xavier Guimard Copyright (C) 2014, 2015 by Clement Oudot</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p>
