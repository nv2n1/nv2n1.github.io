---
title: "slapo-translucent(5)"
name: "slapo-translucent"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-translucent/"
description: "slapo-translucent – Translucent Proxy overlay to slapd"
---

<p>slapo-translucent – Translucent Proxy overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The Translucent Proxy overlay can be used with a backend database such as <b><a href="/docs/linux/man/5-slapd-mdb/">slapd-mdb</a></b>(5) to create a &quot;translucent proxy&quot;. Entries retrieved from a remote LDAP server may have some or all attributes overridden, or new attributes added, by entries in the local database before being presented to the client.</p>
<p>A <b>search</b> operation is first populated with entries from the remote LDAP server, the attributes of which are then overridden with any attributes defined in the local database. Local overrides may be populated with the <b>add</b>, <b>modify ,</b> and <b>modrdn</b> operations, the use of which is restricted to the root user.</p>
<p>A <b>compare</b> operation will perform a comparison with attributes defined in the local database record (if any) before any comparison is made with data in the remote database.</p> <h2>CONFIGURATION</h2>
<p>The Translucent Proxy overlay uses a proxied database, typically a (set of) remote LDAP server(s), which is configured with the options shown in <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5), <b><a href="/docs/linux/man/5-slapd-meta/">slapd-meta</a></b>(5) or similar. These <b>slapd.conf</b> options are specific to the Translucent Proxy overlay; they must appear after the <b>overlay</b> directive that instantiates the <b>translucent</b> overlay.</p>
<dl> 
<dt><b>translucent_strict</b></dt> 
<dd>By default, attempts to delete attributes in either the local or remote databases will be silently ignored. The <b>translucent_strict</b> directive causes these modifications to fail with a Constraint Violation.</dd> 
<dt><b>translucent_no_glue</b></dt> 
<dd>This configuration option disables the automatic creation of &quot;glue&quot; records for an <b>add</b> or <b>modrdn</b> operation, such that all parents of an entry added to the local database must be created by hand. Glue records are always created for a <b>modify</b> operation.</dd> 
<dt><b>translucent_local &lt;attr[,attr...]&gt;</b></dt> 
<dd>Specify a list of attributes that should be searched for in the local database when used in a search filter. By default, search filters are only handled by the remote database. With this directive, search filters will be split into a local and remote portion, and local attributes will be searched locally.</dd> 
<dt><b>translucent_remote &lt;attr[,attr...]&gt;</b></dt> 
<dd>Specify a list of attributes that should be searched for in the remote database when used in a search filter. This directive complements the <b>translucent_local</b> directive. Attributes may be specified as both local and remote if desired.</dd>
</dl>
<p>If neither <b>translucent_local</b> nor <b>translucent_remote</b> are specified, the default behavior is to search the remote database with the complete search filter. If only <b>translucent_local</b> is specified, searches will only be run on the local database. Likewise, if only <b>translucent_remote</b> is specified, searches will only be run on the remote database. In any case, both the local and remote entries corresponding to a search result will be merged before being returned to the client.</p>

<dl> 
<dt><b>translucent_bind_local</b></dt> 
<dd>Enable looking for locally stored credentials for simple bind when binding to the remote database fails. Disabled by default.  </dd> 
<dt><b>translucent_pwmod_local</b></dt> 
<dd>Enable RFC 3062 Password Modification extended operation on locally stored credentials. The operation only applies to entries that exist in the remote database. Disabled by default.  </dd>
</dl> <h2>ACCESS CONTROL</h2>
<p>Access control is delegated to either the remote DSA(s) or to the local database backend for <b>auth</b> and <b>write</b> operations. It is delegated to the remote DSA(s) and to the frontend for <b>read</b> operations. Local access rules involving data returned by the remote DSA(s) should be designed with care. In fact, entries are returned by the remote DSA(s) only based on the remote fraction of the data, based on the identity the operation is performed as. As a consequence, local rules might only be allowed to see a portion of the remote data.</p>
 <h2>CAVEATS</h2>
<p>The Translucent Proxy overlay will disable schema checking in the local database, so that an entry consisting of overlay attributes need not adhere to the complete schema.</p>
<p>Because the translucent overlay does not perform any DN rewrites, the local and remote database instances must have the same suffix. Other configurations will probably fail with No Such Object and other errors.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/5-slapd-ldap/">slapd-ldap</a></b>(5).</p>
