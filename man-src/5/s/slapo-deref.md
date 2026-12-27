---
title: "slapo-deref(5)"
name: "slapo-deref"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-deref/"
description: "slapo-deref – Dereference Control overlay to slapd"
---

<p>slapo-deref – Dereference Control overlay to slapd</p> <h2>SYNOPSIS</h2>
<p>/etc/ldap/slapd.conf</p><dl> 
<dt>/etc/ldap/slapd.d</dt> 

</dl><h2>DESCRIPTION</h2>
<p>This overlay implements the draft Dereference control. The overlay can be used with any backend or globally for all backends.</p>
 <h2>EXAMPLES</h2>
<pre>  database mdb
  ...
  overlay deref</pre>
<p>Given these entries:</p>
<pre>  dn: cn=Howard Chu,ou=people,dc=example,dc=org
  objectClass: inetOrgPerson
  cn: Howard Chu
  sn: Chu
  uid: hyc
  dn: cn=Pierangelo Masarati,ou=people,dc=example,dc=org
  objectClass: inetOrgPerson
  cn: Pierangelo Masarati
  sn: Masarati
  uid: ando
  dn: cn=Test Group,ou=groups,dc=example,dc=org
  objectClass: groupOfNames
  cn: Test Group
  member: cn=Howard Chu,ou=people,dc=example,dc=org
  member: cn=Pierangelo Masarati,ou=people,dc=example,dc=org</pre>
<p>A search could be performed with a Dereference request control value specified as</p>

<pre>  { member, uid }</pre>
<p>I.e.,</p>
<pre>  ldapsearch -x -b dc=example,dc=org -E 'deref=member:uid'</pre>
<p>and the &quot;cn=Test Group&quot; entry would be returned with the response control value</p>
<pre>  { { member, cn=Howard Chu,ou=people,dc=example,dc=org,
      { { uid, [hyc] } } },
    { member, cn=Pierangelo Masarati,ou=people,dc=example,dc=org,
      { { uid, [ando] } } } }</pre>
 <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd> 
<dt>/etc/ldap/slapd.d</dt> 
<dd>default slapd configuration directory</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5).</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p>
<p>IETF LDAP Dereference Control proposal by P. Masarati, H. Chu, in IETF document &quot;draft-masarati-ldap-deref-00.txt&quot;.</p> <h2>AUTHOR</h2>
<p>Pierangelo Masarati</p>
