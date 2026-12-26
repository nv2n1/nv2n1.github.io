---
title: "slapo-syncprov(5)"
name: "slapo-syncprov"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-syncprov/"
description: "slapo-syncprov – Sync Provider overlay to slapd"
---

<p>slapo-syncprov – Sync Provider overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The Sync Provider overlay implements the provider-side support for the LDAP Content Synchronization (RFC4533) as well as syncrepl replication support. The overlay can be used with any backend that maintains entryCSN and entryUUID attributes for its entries. It also creates a contextCSN attribute in the root entry of the database.</p>
<p>The contextCSN is updated for every write operation performed against the database. To reduce database contention, the contextCSN is only updated in memory. The value is written to the database on server shutdown and read into memory on startup, and maintained in memory thereafter. Checkpoints may be configured to write the contextCSN into the underlying database to minimize recovery time after an unclean shutdown.</p>
<p>On databases that support inequality indexing, it is highly recommended to set an eq index on the entryCSN attribute when using this overlay.</p> <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> options apply to the Sync Provider overlay. They should appear after the <b>overlay</b> directive.</p>
<dl> 
<dt><b>syncprov-checkpoint &lt;ops&gt; &lt;minutes&gt;</b></dt> 
<dd>After a write operation has succeeded, write the contextCSN to the underlying database if <b>&lt;ops&gt;</b> write operations or more than <b>&lt;minutes&gt;</b> time have passed since the last checkpoint. Checkpointing is disabled by default.</dd> 
<dt><b>syncprov-sessionlog &lt;ops&gt;</b></dt> 
<dd>Configures an in-memory session log for recording information about write operations made on the database. The <b>&lt;ops&gt;</b> specifies the number of operations that are recorded in the log. All write operations (except Adds) are recorded in the log. When using the session log, it is helpful to set an eq index on the entryUUID attribute in the underlying database.</dd> 
<dt><b>syncprov-sessionlog-source &lt;dn&gt;</b></dt> 
<dd>Should not be set when syncprov-sessionlog is set and vice versa. <p>When accesslog for this database is configured and is logging at this suffix, it can be used as the session log source instead of the in-memory session log mentioned above. This log has the advantage of not starting afresh every time the server is restarted.</p> </dd> 
<dt><b>syncprov-nopresent TRUE | FALSE</b></dt> 
<dd>Specify that the Present phase of refreshing should be skipped. This value should only be set TRUE for a syncprov instance on top of a log database (such as one managed by the accesslog overlay). The default is FALSE.</dd> 
<dt><b>syncprov-reloadhint TRUE | FALSE</b></dt> 
<dd>Specify that the overlay should honor the reloadHint flag in the Sync Control. It must be set TRUE when using the accesslog overlay for delta-based syncrepl replication support. The default is FALSE.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/5-slapo-accesslog/">slapo-accesslog</a></b>(5). OpenLDAP Administrator's Guide.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
