---
title: "certmap.conf(5)"
name: "certmap-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-certmap-conf/"
description: "/etc/dirsrv/config/certmap.conf – Configuration file for TLS client authentication in 389 Directory Server."
---

<p>/etc/dirsrv/config/certmap.conf – Configuration file for TLS client authentication in 389 Directory Server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/dirsrv/config/certmap.conf</code></pre><h2>DESCRIPTION</h2>
<p>certmap.conf</p>
<p>This file configures how a certificate is mapped to an LDAP entry. See the documentation for more information on this file: https://access.redhat.com/documentation/en-us/red_hat_directory_server/10/html/configuration_command_and_file_reference/configuration_file_reference#certmap_conf</p>
 <h2>SYNTAX</h2>
<p>The format of this file is as follows: <br/> certmap &lt;name&gt; &lt;issuerDN&gt; <br/> &lt;name&gt;:&lt;prop1&gt; [&lt;val1&gt;] <br/> &lt;name&gt;:&lt;prop2&gt; [&lt;val2&gt;]</p>
<p>Notes:</p>
<p> <br/> 1. Mapping can be defined per issuer of a certificate. If mapping doesn't <br/> exists for a particular 'issuerDN' then the server uses the default <br/> mapping.</p>
<p> <br/> 2. There must be an entry for &lt;name&gt;=default and issuerDN &quot;default&quot;. <br/> This mapping is the default mapping.</p>
<p> <br/> 3. '#' can be used to comment out a line.</p>
<p> <br/> 4. DNComps &amp; FilterComps are used to form the base DN and filter responsible for <br/> performing an LDAP search while mapping the certificate to a user entry.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>DNComps</dt> 
<dd>The DNComps parameter determines how Directory Server generates the base DN used to search for a user in the directory. This setting accepts a comma separated list of attributes to form a DN. However, the order of the attributes in the DNComps parameter must match the order in the subject of the certificate. For example, if your certificate's subject is &quot;e=user_name@example.com,cn=user_name,o=Example Inc.,c=US&quot;, and you want Directory Server to use &quot;cn=user_name,o=Example Inc.,c=US&quot; as the base DN when searching for the user, set the DNComps parameter to &quot;cn, o, c&quot;. <p>Comment out or do not set this parameter, if either the subject field of the certificate matches exactly the DN of the user in Directory Server or if you want to use the setting from the CmapLdapAttr parameter.</p> <p>If the value is empty, it will search the entire LDAP tree by using the FilterComps parameter.</p>  </dd> 
<dt>FilterComps</dt> 
<dd>This parameter sets which attributes from the subject field of the certificate Directory Server uses to generate the search filter to locate the user. <p>Set this parameter to a comma-separated list of attributes used in the certificate's subject. Directory Server will use these attributes in an AND operation in the filter.</p> <p>Note - Certificate Subjects use the e attribute for the email address, which does not exist in the default Directory Server schema. For this reason, Directory Server automatically maps this attribute to the mail attribute. This means, if you use the mail attribute in the FilterComps parameter, Directory Server reads the value of the e attribute from the subject of the certificate.</p> <p>For example, if the subject of a certificate is &quot;e=user_name@example.com,cn=user_name,dc=example,dc=com,o=Example Inc.,c=US&quot; and you want to dynamically generate the &quot;(&amp;(mail=username@domain)(cn=user_name))&quot; filter, set the FilterComps parameter to &quot;mail, cn&quot;.</p> <p>If the parameter is commented out or set to an empty value, the (objectclass=*) filter will be used.</p>  </dd> 
<dt>verifycert</dt> 
<dd>Directory Server always verifies if the certificate has been issued by a trusted Certificate Authority (CA). However, if you additionally set the verifycert parameter to on, Directory Server additionally verifies that the certificate matches the Distinguished Encoding Rules (DER)-formatted certificate stored in the userCertificate binary attribute of the user. <p>If you do not set this parameter, verifycert is disabled</p>  </dd> 
<dt>CmapLdapAttr</dt> 
<dd>If your user entries contain an attribute that stores the subject DN of the user certificate, set the CmapLdapAttr to this attribute name. Directory Server will use this attribute and the subject DN to locate the user. In this case the no filter is generated based on the attributes in the FilterComps parameter.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>certmap default default <br/> default:DNComps cn, o, c <br/> #default:FilterComps e, uid <br/> #default:verifycert on <br/> #default:CmapLdapAttr certSubjectDN</p>
<p>certmap example o=Example Inc.,c=US <br/> example:DNComps</p>
 <h2>AUTHOR</h2>
<p>certmap.conf was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc.</p>
