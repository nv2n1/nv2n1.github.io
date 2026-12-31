---

title: "ldclt(1)"
name: "ldclt"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldclt/"
description: "ldclt – load test program for LDAP"
---

<p>ldclt – load test program for LDAP</p> <h2>SYNOPSIS</h2>
<pre><code>ldclt [-qQvV] [-E &lt;max errors&gt;] [-b &lt;base DN&gt;] [-h &lt;host&gt;] [-p &lt;port&gt;] [-t &lt;timeout&gt;] [-D &lt;bind DN&gt;] [-w &lt;passwd&gt;] [-o &lt;SASL option&gt;] [-e &lt;execParams&gt;] [-a &lt;max pending&gt;] [-n &lt;nb threads&gt;] [-i &lt;nb times&gt;] [-N &lt;nb samples&gt;] [-I &lt;err number&gt;] [-T &lt;total&gt;] [-r &lt;low&gt; -R &lt;high&gt;] [-f &lt;filter&gt;] [-s &lt;scope&gt;] [-S &lt;consumer&gt;] [-P&lt;supplier port&gt;] [-W &lt;waitsec&gt;] [-Z &lt;certfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is a LDAP client targeted to validate the reliability of the product under a wide variety of stress conditions.</p> <h2>OPTIONS</h2>
<p>The valid options are:</p>
<dl> 
<dt><b><b>-a</b></b></dt> 
<dd>Asynchronous mode, with max pending operations.</dd> 
<dt><b><b>-b</b></b></dt> 
<dd>Give the base DN to use. Default &quot;dc=example,dc=com&quot;.</dd> 
<dt><b><b>-D</b></b></dt> 
<dd>Bind DN. See <b>-w</b></dd> 
<dt><b><b>-E</b></b></dt> 
<dd>Max errors allowed. Default 1000.</dd> 
<dt><b><b>-f</b></b></dt> 
<dd>Filter for searches.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Host to connect. Default &quot;localhost&quot;.</dd> 
<dt><b><b>-H</b></b></dt> 
<dd>Ldap URL to connect to. Example, ldap://localhost:389. This takes precedence over -h and -p.</dd> 
<dt><b><b>-i</b></b></dt> 
<dd>Number of times inactivity allowed. Default 3 (30 seconds)</dd> 
<dt><b>-I</b></dt> 
<dd>Ignore errors (cf. <b>-E</b>). Default none.</dd> 
<dt><b><b>-n</b></b></dt> 
<dd>Number of threads. Default 10.</dd> 
<dt><b><b>-N</b></b></dt> 
<dd>Number of samples (10 seconds each). Default infinite.</dd> 
<dt><b><b>-o</b></b></dt> 
<dd>SASL Option.</dd> 
<dt><b><b>-p</b></b></dt> 
<dd>Server port. Default 389.</dd> 
<dt><b><b>-P</b></b></dt> 
<dd>Supplier port (to check replication). Default 16000.</dd> 
<dt><b><b>-q</b></b></dt> 
<dd>Quiet mode. See option <b>-I</b>.</dd> 
<dt><b><b>-Q</b></b></dt> 
<dd>Super quiet mode.</dd> 
<dt><b><b>-r</b></b></dt> 
<dd>Range's low value.</dd> 
<dt><b><b>-R</b></b></dt> 
<dd>Range's high value.</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>Scope. May be base, subtree or one. Default subtree.</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>Consumer to check.</dd> 
<dt><b><b>-t</b></b></dt> 
<dd>LDAP operations timeout. Default 30 seconds.</dd> 
<dt><b><b>-T</b></b></dt> 
<dd>Total number of operations per thread. Default infinite.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Very verbose.</dd> 
<dt><b><b>-w</b></b></dt> 
<dd>Bind passwd. See <b>-D</b>.</dd> 
<dt><b><b>-W</b></b></dt> 
<dd>Wait between two operations. Default 0 seconds.</dd> 
<dt><b><b>-Z</b></b></dt> 
<dd>certfile. Turn on SSL and use certfile as the certificate DB</dd> 
<dt><b><b>-e</b></b></dt> 
<dd>Execution parameters:</dd>
<dd><b>add</b> ldap_add() entries. <br/> <b>append</b> entries to the genldif file. <br/> <b>ascii</b> use ascii 7-bits strings. <br/> <b>attreplace=name:mask</b> replace attribute of existing entry. <br/> <b>attrlist=name:name:name</b> specify list of attribs to retrieve <br/> <b>attrsonly=0|1</b> ldap_search() parameter. Set 0 to read values. <br/> <b>bindeach</b> ldap_bind() for each operation. <br/> <b>bindonly</b> only bind/unbind, no other operation is performed. <br/> <b>close</b> will close() the fd, rather than ldap_unbind(). <br/> <b>cltcertname=name</b> name of the SSL client certificate <br/> <b>commoncounter</b> all threads share the same counter. <br/> <b>counteach</b> count each operation not only successful ones. <br/> <b>delete</b> ldap_delete() entries. <br/> <b>dontsleeponserverdown</b> will loop very fast if server down. <br/> <b>emailPerson</b> objectclass=emailPerson (<b>-e</b> add only). <br/> <b>esearch</b> exact search. <br/> <b>genldif=filename</b> generates a ldif file <br/> <b>imagesdir=path</b> specify where are the images. <br/> <b>incr</b> incremental values. <br/> <b>inetOrgPerson</b> objectclass=inetOrgPerson (<b>-e</b> add only). <br/> <b>keydbfile=file</b> filename of the key database <br/> <b>keydbpin=password</b> password for accessing the key database <br/> <b>noglobalstats</b> don't print periodical global statistics <br/> <b>noloop</b> does not loop the incremental numbers. <br/> <b>object=filename</b> build object from input file <br/> <b>person</b> objectclass=person (<b>-e</b> add only). <br/> <b>random</b> random filters, etc... <br/> <b>randomattrlist=name:name:name</b> random select attrib in the list <br/> <b>randombase</b> random base DN. <br/> <b>randombaselow=value</b> low value for random generator. <br/> <b>randombasehigh=value</b> high value for random generator. <br/> <b>randombinddn</b> random bind DN. <br/> <b>randombinddnfromfile=fine</b> retrieve bind DN &amp; passwd from file <br/> <b>randombinddnlow=value</b> low value for random generator. <br/> <b>randombinddnhigh=value</b> high value for random generator. <br/> <b>rdn=attrname:value</b> alternate for <b>-f</b>. <br/> <b>referral=on|off|rebind</b> change referral behaviour. <br/> <b>scalab01</b> activates scalab01 scenario. <br/> <b>scalab01_cnxduration</b> maximum connection duration. <br/> <b>scalab01_maxcnxnb</b> modem pool size. <br/> <b>scalab01_wait</b> sleep() between 2 attempts to connect. <br/> <b>smoothshutdown</b> main thread waits till the worker threads exit. <br/> <b>string</b> create random strings rather than random numbers. <br/> <b>v2</b> ldap v2. <br/> <b>withnewparent</b> rename with newparent specified as argument. <br/> <b>randomauthid</b> random SASL Authid. <br/> <b>randomauthidlow=value</b> low value for random SASL Authid. <br/> <b>randomauthidhigh=value</b> high value for random SASL Authid.</dd></dl> <h2>EXAMPLES</h2>
<p>To populate a database with 1000 user objects create a file template.ldif containing:</p>
 <pre>objectClass: top
objectclass: person
objectClass: organizationalPerson
objectClass: inetorgperson
objectClass: posixAccount
objectClass: shadowAccount
sn: user[A]
cn: user[A]
givenName: user[A]
description: description[A]
userPassword: password[A]
mail: user[A]@example.com
uidNumber: 1[A]
gidNumber: 1[A]
shadowMin: 0
shadowMax: 99999
shadowInactive: 30
shadowWarning: 7
homeDirectory: /home/uid[A]</pre> 
<p>This can now be loaded to the database using:</p>
 <pre>ldclt -h localhost -p 389 -D &quot;cn=Directory Manager&quot; -w password -b &quot;ou=people,dc=example,dc=com&quot; -I 68 -e add,commoncounter -e &quot;object=/tmp/template.ldif,rdn=uid:user[A=INCRNNOLOOP(0;999;4)]&quot;</pre> 
<p>Using these created users you can test binding to the accounts with:</p>
 <pre>ldclt -h localhost -p 389 -e bindeach,bindonly -D uid=user0XXX,dc=example,dc=com -w password0XXX -e randombinddn,randombinddnlow=0,randombinddnhigh=0999 -e esearch -f &quot;(&amp;(objectClass=posixAccount)(uid=user*)(uidNumber=*)(gidNumber=*))&quot;</pre>  <h2>AUTHOR</h2>
<p>ldclt was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Sun Microsystems, Inc. Used by permission. <br/> Copyright © 2018 Red Hat, Inc. <br/> This manual page was written by Michele Baldessari &lt;michele@pupazzo.org&gt;, for the Debian project (but may be used by others). <br/> This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.</p>
