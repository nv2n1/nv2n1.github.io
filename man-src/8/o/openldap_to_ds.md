---
title: "openldap_to_ds(8)"
name: "openldap_to_ds"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openldap_to_ds/"
description: "openldap_to_ds"
---

<p>openldap_to_ds</p> <h2>SYNOPSIS</h2>
<pre><code>openldap_to_ds [-h] [-v] [--confirm] [--ignore-overlay [IGNORE_OVERLAY ...]] [--ignore-schema-oid [IGNORE_SCHEMA_OID ...]] [--ignore-attribute [IGNORE_ATTRIBUTE ...]] [-D BINDDN] [-w BINDPW] [-W] [-y PWDFILE] [-Z] instance slapd_config [slapd_ldif ...]</code></pre><h2>DESCRIPTION</h2>
<p>Migrate from OpenLDAP to 389 Directory Server.</p>
<p>This command automates the process of converting an OpenLDAP server to a 389 Directory Server instance. This is a &quot;best effort&quot; as OpenLDAP and 389 Directory Server are not identical, so some features still may require hand migration, or can not be migrated at all. This tool intends to migrate the majority of major content such as database data, index configuration, schema and some overlays (plugins).</p>
<p>Content we can migrate:</p>
<p>* Schema * Database content (from ldif backup) * Database indexes * MemberOf Overlay (memberof) * Referential Integrity Overlay (refint) * Attribute Unique Overlay (unique)</p>
<p>Some content that can *not* be migrated include some overlays (plugins), access controls and replication configuration. Examples of plugins that can not be migrated:</p>
<p>* Access/Audit logging (built into 389-ds by default) * Chaining (Requires manual migration, may not be equivalent) * Constraints (No equivalent plugin) * Dynamic Directory Services (Requires manual migration to Class of Service Plugin) * Dynamic Groups/Lists (Requires manual migration to Roles Plugin) * Proxy Cache (No equivalent plugin, 389-ds supports read-only replicas) * Password Policy (Built into 389-ds, requires manual migration) * Rewrite/Remap (No equivalent plugin) * Sync Provider (Requires manual migration to Replication OR Content Sync Plugin) * Value Sorting (No equivalent plugin)</p>
<p>This must be run on the server running the 389 Directory Instance as it requires filesystem access. You must run this tool as either root or dirsrv users.</p>
<p>The following is required from your openldap instance:</p>
<p> <br/> * slapd.d configuration directory in ldif/dynamic format <br/> * (optional) ldif file backup of the database from slapcat</p>
<p>These can be created on the OpenLDAP host and copied to the 389 Directory Server host. No destructive actions are applied to the OpenLDAP instance.</p>
<p>If you are already using the ldif/dynamic format from /etc/openldap/slapd.d, you should take a copy of this to use in the migration.</p>
<p> <br/> cp -a /etc/openldap/slapd.d /root/slapd.d</p>
<p>If you are using the slapd.conf configuration file, you can convert this to the dynamic configuration without affecting your running instance with:</p>
<p> <br/> slaptest -f /etc/openldap/slapd.conf -F /root/slapd.d</p>
<p>To optionally allow your database content to be migrated you may create an ldif backup of the content that 389 Directory Server can import. You must run this for each backend (suffix) of your instance with the command:</p>
<p> <br/> # If using slapd.conf config format <br/> slapcat -f /etc/openldap/slapd.conf -b SUFFIX -l /root/suffix.ldif <br/> # If using slapd.d config format <br/> slapcat -F /etc/openldap/slapd.d -b SUFFIX -l /root/suffix.ldif</p>
<p>You must already have a 389 Directory Server you want to import into. You can create this with the `dscreate` tool. Data and configuration in this instance WILL be modified or removed (ie potentially destructive actions).</p>
<p>It is strongly advised you test this tool on a non-production system first to be sure the process and changes are understood.</p>
<p>This only needs to be run on the first-instance in a 389 Directory Server topology. All other replicas should be configured from this instance post migration.</p>

<dl> 
<dt><b>instance</b></dt> 
<dd>The name of the 389-ds instance to have openldap data migrated into  </dd> 
<dt><b>slapd_config</b></dt> 
<dd>The path to the openldap slapd.d configuration that will be migrated  </dd> 
<dt><b>slapd_ldif</b></dt> 
<dd>The path to exported database ldifs to be imported.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose operation tracing during command execution  </dd> 
<dt><b>--confirm</b></dt> 
<dd>Confirm that you want to apply these migration actions to the 389-ds instance. By default no actions are taken.  </dd> 
<dt><b>--ignore-overlay</b> <i>[IGNORE_OVERLAY ...]</i></dt> 
<dd>Ignore the following openldap overlays from having their configuration migrated to equivalent 389-ds plugins. Valid options are memberof, refint, unique.  </dd> 
<dt><b>--ignore-schema-oid</b> <i>[IGNORE_SCHEMA_OID ...]</i></dt> 
<dd>Ignore the following openldap schema attribute or class OIDS from being migrated to 389-ds. This *may* create inconsistent schema which could cause the migration to fail. Use with caution.  </dd> 
<dt><b>--ignore-attribute</b> <i>[IGNORE_ATTRIBUTE ...]</i></dt> 
<dd>Ignore the following attributes from entries that are loaded from the ldif. For example, you may not want to import userPassword hashes.  </dd> 
<dt><b>-D</b> <i>BINDDN</i>, <b>--binddn</b> <i>BINDDN</i></dt> 
<dd>The 389 Directory Server account to bind as for executing migration operations  </dd> 
<dt><b>-w</b> <i>BINDPW</i>, <b>--bindpw</b> <i>BINDPW</i></dt> 
<dd>Password for binddn  </dd> 
<dt><b>-W</b>, <b>--prompt</b></dt> 
<dd>Prompt for password for the bind DN  </dd> 
<dt><b>-y</b> <i>PWDFILE</i>, <b>--pwdfile</b> <i>PWDFILE</i></dt> 
<dd>Specifies a file containing the password for the binddn  </dd> 
<dt><b>-Z</b>, <b>--starttls</b></dt> 
<dd>Connect to 389 Directory Server with StartTLS  </dd>
</dl> <h2>AUTHOR</h2>
<pre>&quot;Red Hat, Inc., and William Brown&quot; &lt;389-devel@lists.fedoraproject.org&gt;</pre>
