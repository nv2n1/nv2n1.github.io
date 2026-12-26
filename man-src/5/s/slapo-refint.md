---
title: "slapo-refint(5)"
name: "slapo-refint"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-refint/"
description: "slapo-refint – Referential Integrity overlay to slapd"
---

<p>slapo-refint – Referential Integrity overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The Referential Integrity overlay can be used with a backend database such as <b><a href="/docs/linux/man/5-slapd-mdb/">slapd-mdb</a></b>(5) to maintain the cohesiveness of a schema which utilizes reference attributes.</p>
<p>Integrity is maintained by updating database records which contain the named attributes to match the results of a <b>modrdn</b> or <b>delete</b> operation. For example, if the integrity attribute were configured as <b>manager</b>, deletion of the record &quot;uid=robert,ou=people,dc=example,dc=com&quot; would trigger a search for all other records which have a <b>manager</b> attribute containing that DN. Entries matching that search would have their <b>manager</b> attribute removed. Or, renaming the same record into &quot;uid=george,ou=people,dc=example,dc=com&quot; would trigger a search for all other records which have a <b>manager</b> attribute containing that DN. Entries matching that search would have their <b>manager</b> attribute deleted and replaced by the new DN.</p>
<p><b>rootdn</b> must be set for the database. refint runs as the rootdn to gain access to make its updates. <b>rootpw</b> is not needed.</p> <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> options apply to the Referential Integrity overlay. They should appear after the <b>overlay</b> directive.</p>
<dl> 
<dt><b>refint_attributes &lt;attribute&gt; [...]</b></dt> 
<dd>Specify one or more attributes for which integrity will be maintained as described above.</dd> 
<dt><b>refint_nothing &lt;string&gt;</b></dt> 
<dd>Specify an arbitrary value to be used as a placeholder when the last value would otherwise be deleted from an attribute. This can be useful in cases where the schema requires the existence of an attribute for which referential integrity is enforced. The attempted deletion of a required attribute will otherwise result in an Object Class Violation, causing the request to fail. The string must be a valid DN.</dd> 
<dt><b>refint_modifiersname &lt;DN&gt;</b></dt> 
<dd>Specify the DN to be used as the modifiersName of the internal modifications performed by the overlay. It defaults to &quot;<i>cn=Referential Integrity Overlay</i>&quot;.</dd>
</dl>
<p>Modifications performed by this overlay are not propagated during replication. This overlay must be configured identically on replication consumers in order to maintain full synchronization with the provider.</p>
 <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
