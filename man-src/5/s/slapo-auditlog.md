---
title: "slapo-auditlog(5)"
name: "slapo-auditlog"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-auditlog/"
description: "slapo-auditlog – Audit Logging overlay to slapd"
---

<p>slapo-auditlog – Audit Logging overlay to slapd</p> <h2>SYNOPSIS</h2>
<p>/etc/ldap/slapd.conf</p><dl> 
<dt>/etc/ldap/slapd.d</dt> 

</dl><h2>DESCRIPTION</h2>
<p>The Audit Logging overlay can be used to record all changes on a given backend database to a specified log file. Changes are logged as standard LDIF, with an additional comment header providing six fields of information about the change. A second comment header is added at the end of the operation to note the termination of the change.</p>
<p>For Add and Modify operations the identity comes from the modifiersName associated with the operation. This is usually the same as the requestor's identity, but may be set by other overlays to reflect other values.</p> <h2>CONFIGURATION</h2>
<p>This <b>slapd.conf</b> option applies to the Audit Logging overlay. It should appear after the <b>overlay</b> directive.</p>
<dl> 
<dt><b>auditlog &lt;filename&gt;</b></dt> 
<dd>Specify the fully qualified path for the log file.</dd> 
<dt><b>olcAuditlogFile &lt;filename&gt;</b></dt> 
<dd>For use with <b>cn=config</b></dd>
</dl> <h2>COMMENT FIELD INFORMATION</h2>
<p>The first field is the operation type. <br/> The second field is the timestamp of the operation in seconds since epoch. <br/> The third field is the suffix of the database. <br/> The fourth field is the recorded modifiersName. <br/> The fifth field is the originating IP address and port. <br/> The sixth field is the connection number. A connection number of -1 indicates an internal slapd operation.</p> <h2>EXAMPLE</h2>
<p>The following LDIF could be used to add this overlay to <b>cn=config</b> (adjust to suit)</p>
 <pre>dn: olcOverlay=auditlog,olcDatabase={1}mdb,cn=config
changetype: add
objectClass: olcOverlayConfig
objectClass: olcAuditLogConfig
olcOverlay: auditlog
olcAuditlogFile: /tmp/auditlog.ldif</pre> <h2>EXAMPLE CHANGELOG</h2> <pre># modify 1614223245 dc=example,dc=com cn=admin,dc=example,dc=com IP=[::1]:47270 conn=1002
dn: uid=joepublic,ou=people,dc=example,dc=com
changetype: modify
replace: displayName
displayName: Joe Public
-
replace: entryCSN
entryCSN: 20210225032045.045229Z#000000#001#000000
-
replace: modifiersName
modifiersName: cn=admin,dc=example,dc=com
-
replace: modifyTimestamp
modifyTimestamp: 20210225032045Z
-
# end modify 1614223245
</pre> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd> 
<dt>/etc/ldap/slapd.d</dt> 
<dd>default slapd configuration directory</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a>(5).</b></p>
