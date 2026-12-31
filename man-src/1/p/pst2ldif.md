---

title: "pst2ldif(1)"
name: "pst2ldif"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pst2ldif/"
description: "pst2ldif – extract contacts from an MS Outlook .pst file in .ldif format"
---

<p>pst2ldif – extract contacts from an MS Outlook .pst file in .ldif format</p> <h2>SYNOPSIS</h2>
<pre><code>pst2ldif [-V] [-b ldap-base] [-c class] [-d debug-file] [-l extra-line] [-o] [-h] pstfilename</code></pre><h2>OPTIONS</h2>
<p>-V</p>
<p>Show program version. Subsequent options are then ignored.</p>
<p>-b <i>ldap-base</i></p>
<p>Sets the ldap base value used in the dn records. You probably want to use something like &quot;o=organization, c=US&quot;.</p>
<p>-c <i>class</i></p>
<p>Sets the objectClass values for the contact items. This class needs to be defined in the schema used by your LDAP server, and at a minimum it must contain the ldap attributes given below. This option may be specified multiple times to generate entries with multiple object classes.</p>
<p>-d <i>debug-file</i></p>
<p>Specify name of debug log file. The log file is now an ascii file, instead of the binary file used in previous versions.</p>
<p>-l <i>extra-line</i></p>
<p>Specify an extra line to be added to each ldap entry. This option may be specified multiple times to add multiple lines to each ldap entry.</p>
<p>-o</p>
<p>Use the old ldap schema, rather than the default new ldap schema. The old schema generates multiple postalAddress attributes for a single entry. The new schema generates a single postalAddress (and homePostalAddress when available) attribute with $ delimiters as specified in RFC4517. Using the old schema also generates two extra leading entries, one for &quot;dn:ldap base&quot;, and one for &quot;dn: cn=root, ldap base&quot;.</p>
<p>-h</p>
<p>Show summary of options. Subsequent options are then ignored.</p> <h2>DESCRIPTION</h2>
<p><b>pst2ldif</b> reads the contact information from an MS Outlook .pst file and produces a .ldif file that may be used to import those contacts into an LDAP database. The following ldap attributes are generated for the old ldap schema:</p>
<p>cn</p>
<p>givenName</p>
<p>sn</p>
<p>personalTitle</p>
<p>company</p>
<p>mail</p>
<p>postalAddress</p>
<p>l</p>
<p>st</p>
<p>postalCode</p>
<p>c</p>
<p>homePhone</p>
<p>telephoneNumber</p>
<p>facsimileTelephoneNumber</p>
<p>mobile</p>
<p>description</p><p>The following attributes are generated for the new ldap schema:</p><p>cn</p>
<p>givenName</p>
<p>sn</p>
<p>title</p>
<p>o</p>
<p>mail</p>
<p>postalAddress</p>
<p>homePostalAddress</p>
<p>l</p>
<p>st</p>
<p>postalCode</p>
<p>c</p>
<p>homePhone</p>
<p>telephoneNumber</p>
<p>facsimileTelephoneNumber</p>
<p>mobile</p>
<p>description</p>
<p>labeledURI</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 by 510 Software Group &lt;carl@five-ten-sg.com&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>You should have received a copy of the GNU General Public License along with this program; see the file COPYING. If not, please write to the Free Software Foundation, 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>VERSION</h2>
<p>0.6.76</p>
