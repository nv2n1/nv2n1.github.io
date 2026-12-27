---
title: "postfix-non-bdb(1)"
name: "postfix-non-bdb"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postfix-non-bdb/"
description: "postfix-non-bdb – Postfix non-Berkeley-DB migration"
---

<p>postfix-non-bdb – Postfix non-Berkeley-DB migration</p> <h2>SYNOPSIS</h2>
<pre><code>postfix non-bdb subcommand</code></pre><h2>DESCRIPTION</h2><p>The &quot;<b>postfix non-bdb </b><i>subcommand</i>&quot; feature edits main.cf and master.cf, to manage the migration of an existing Postfix configuration that uses Berkeley DB type &quot;hash:&quot; or &quot;btree:&quot; tables (which are no longer supported on some OS distributions), to supported types such as &quot;cdb:&quot; or &quot;lmdb:&quot;.</p>
<p>The following subcommands are available:</p>
<dl> 
<dt><b>status</b></dt> 
<dd>Reports the non-Berkeley-DB migration status, without making any changes.</dd> 
<dt><b>disable</b></dt> 
<dd>Edits main.cf and master.cf, to turn off the <b>enable-redirect</b> and <b>enable-reindex</b> features. <p>This will break integration with other software such as mailman versions from before May 2025 when they want to use &quot;postmap hash:/path/to/file&quot;, for example, to update a mailman-maintained table.</p> </dd> 
<dt><b>enable-redirect</b> (aliasing)</dt> 
<dd>Edits main.cf and master.cf, to enable redirection (aliasing) from Berkeley DB types &quot;hash&quot; and &quot;btree&quot; to the non-Berkeley-DB types specified with $default_database_type and $default_cache_db_type. Custom redirection may be configured with non_bdb_custom_mapping. <p>This configuration will not automatically create non-Berkeley-DB indexed database files. Instead, Postfix programs will log an error as they fail to open an indexed database file, and will leave it to the system administrator to run <a href="/docs/linux/man/1-postmap/">postmap</a>(1) or <a href="/docs/linux/man/1-postalias/">postalias</a>(1) to create that file.</p> <p>This will fix integration with other software such as mailman versions from before May 2025 when they want to use &quot;postmap hash:/path/to/file&quot;, for example, to update a mailman-maintained table.</p> <p>This subcommand will not make any changes when default_database_type or default_cache_db_type specify a hash: or btree: type.</p> </dd> 
<dt><b>enable-reindex</b></dt> 
<dd>Edits main.cf and master.cf, to implement <b>enable-redirect</b>, and to automatically create a non-Berkeley-DB indexed database file when a daemon program wants to access a file that does not yet exist. This uses the nbdb_reindexd(8) daemon to run <a href="/docs/linux/man/1-postmap/">postmap</a>(1) or <a href="/docs/linux/man/1-postalias/">postalias</a>(1) as described in &quot;SECURITY&quot; below. <p>This subcommand immediately generates non-Berkeley-DB indexed files for unprivileged command-line programs that cannot send requests to the nbdb_reindexd(8) daemon server. This involves &quot;hash:&quot; and &quot;btree:&quot; tables that are used by <a href="/docs/linux/man/1-postqueue/">postqueue</a>(1) and <a href="/docs/linux/man/1-sendmail/">sendmail</a>(1) as specified in authorized_flush_users and authorized_mailq_users, and by <a href="/docs/linux/man/1-sendmail/">sendmail</a>(1) and <a href="/docs/linux/man/1-postdrop/">postdrop</a>(1) as specified in authorized_submit_users and local_login_sender_maps.</p> <p>This subcommand will not make any changes when default_database_type or default_cache_db_type specify a hash: or btree: type.</p> <p><i>NOTE: </i><b>enable-reindex</b><i> should be used only temporarily</i> <i>to generate most of the non-Berkeley-DB indexed files that Postfix</i> <i>needs. Leaving this enabled may expose the system to</i> <i>privilege-escalation attacks. There are no security</i> <i>concerns for using </i><b>enable-redirect</b>.</p> </dd>
</dl> <h2>SECURITY</h2>

<p>The nbdb_reindexd(8) daemon automatically generates a non-Berkeley-DB indexed file only if the database pathname matches the directory prefixes specified with non_bdb_migration_allow_root_prefixes (for files that must be owned by root), or with non_bdb_migration_allow_user_prefixes (for files that must be owned by a non-root user). Additional restrictions on file and directory ownership and permissions are documented in nbdb_reindexd(8).</p> <h2>CONFIGURATION PARAMETERS</h2>

<p>The &quot;<b>postfix non-bdb </b><i>subcommand</i>&quot; feature updates the following configuration parameter:</p>
<dl> 
<dt><b>non_bdb_migration_level (disable)</b></dt> 
<dd>The non-Berkeley-DB migration service level.</dd>
</dl>
<p>Other relevant parameters:</p>
<dl> 
<dt><b>non_bdb_custom_mapping (empty)</b></dt> 
<dd>When non-Berkeley-DB migration is enabled, an optional mapping from a hash: or btree: type to a non-Berkeley-DB type.</dd> 
<dt><b>non_bdb_migration_allow_root_prefixes (see 'postconf -d non_bdb_migration_allow_root_prefixes' output)</b></dt> 
<dd>A list of trusted pathname prefixes that must be matched when the non-Berkeley-DB migration service (<b>nbdb_reindexd</b>(8)) needs to run <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) or <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) commands with &quot;root&quot; privilege.</dd> 
<dt><b>non_bdb_migration_allow_user_prefixes (see 'postconf -d non_bdb_migration_allow_user_prefixes' output)</b></dt> 
<dd>A list of trusted pathname prefixes that must be matched when the non-Berkeley-DB migration service (<b>nbdb_reindexd</b>(8)) needs to run <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) or <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) commands with non-root privilege.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>nbdb_reindexd(8) reindexing service</pre> <h2>README FILES</h2>

<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>NON_BERKELEYDB_README, migration guide</pre> <h2>LICENSE</h2>

<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The &quot;<b>postfix non-bdb</b>&quot; command was introduced with Postfix version 3.11.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
porcupine.org</pre>
