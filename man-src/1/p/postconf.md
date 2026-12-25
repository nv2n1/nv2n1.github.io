---

title: "postconf(1)"
name: "postconf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postconf/"
description: "postconf – Postfix configuration utility"
---

<p>postconf – Postfix configuration utility</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>Managing main.cf:</p><p>postconf [-dfhHjnopqvx] [-c config_dir] [-C class,...] [parameter ...]</p><p>postconf [-epv] [-c config_dir] parameter=value ...</p><p>postconf -# [-pv] [-c config_dir] parameter ...</p><p>postconf -X [-pv] [-c config_dir] parameter ...</p><p>Managing master.cf service entries:</p><p>postconf -M [-joqvx] [-c config_dir] [service[/type] ...]</p><p>postconf -M [-ev] [-c config_dir] service/type=value ...</p><p>postconf -M# [-v] [-c config_dir] service/type ...</p><p>postconf -MX [-v] [-c config_dir] service/type ...</p><p>Managing master.cf service fields:</p><p>postconf -F [-fhHjoqvx] [-c config_dir] [service[/type[/field]] ...]</p><p>postconf -F [-ev] [-c config_dir] service/type/field=value ...</p><p>Managing master.cf service parameters:</p><p>postconf -P [-fhHjoqvx] [-c config_dir] [service[/type[/parameter]] ...]</p><p>postconf -P [-ev] [-c config_dir] service/type/parameter=value ...</p><p>postconf -PX [-v] [-c config_dir] service/type/parameter ...</p><p>Managing bounce message templates:</p><p>postconf -b [-v] [-c config_dir] [template_file]</p><p>postconf -t [-v] [-c config_dir] [template_file]</p><p>Managing TLS features:</p><p>postconf -T mode [-v] [-c config_dir]</p><p>Managing other configuration:</p><p>postconf -a|-A|-l|-m [-v] [-c config_dir]</p><h2>DESCRIPTION</h2><p>By default, the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command displays the values of <b>main.cf</b> configuration parameters, and warns about possible mis-typed parameter names (Postfix 2.9 and later). The command can also change <b>main.cf</b> configuration parameter values, or display other configuration information about the Postfix mail system.</p>
<p>Options:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>List the available SASL plug-in types for the Postfix SMTP server. The plug-in type is selected with the <b>smtpd_sasl_type</b> configuration parameter by specifying one of the names listed below.</dd>
</dl> <dl> 
<dt><b>cyrus</b></dt> 
<dd>This server plug-in is available when Postfix is built with Cyrus SASL support.</dd> 
<dt><b>dovecot</b></dt> 
<dd>This server plug-in uses the Dovecot authentication server, and is available when Postfix is built with any form of SASL support.</dd>
</dl> <dl> 
 
<dd>This feature is available with Postfix 2.3 and later.</dd> 
<dt><b>-A</b></dt> 
<dd>List the available SASL plug-in types for the Postfix SMTP client. The plug-in type is selected with the <b>smtp_sasl_type</b> or <b>lmtp_sasl_type</b> configuration parameters by specifying one of the names listed below.</dd>
</dl> <dl> 
<dt><b>cyrus</b></dt> 
<dd>This client plug-in is available when Postfix is built with Cyrus SASL support.</dd>
</dl> <dl> 
 
<dd>This feature is available with Postfix 2.3 and later.</dd> 
<dt><b>-b</b> [<i>template_file</i>]</dt> 
<dd>Display the message text that appears at the beginning of delivery status notification (DSN) messages, expanding $<b>name</b> expressions with actual values as described in <b><a href="/docs/linux/man/5-bounce/">bounce</a></b>(5). <p>To override the <b>bounce_template_file</b> parameter setting, specify a template file name at the end of the &quot;<b>postconf</b> <b>-b</b>&quot; command line. Specify an empty file name to display built-in templates (in shell language: &quot;&quot;).</p> <p>This feature is available with Postfix 2.3 and later.</p> </dd> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>The <b>main.cf</b> configuration file is in the named directory instead of the default configuration directory.</dd> 
<dt><b>-C </b><i>class,...</i></dt> 
<dd>When displaying <b>main.cf</b> parameters, select only parameters from the specified class(es):</dd>
</dl> <dl> 
<dt><b>builtin</b></dt> 
<dd>Parameters with built-in names.</dd> 
<dt><b>service</b></dt> 
<dd>Parameters with service-defined names (the first field of a <b>master.cf</b> entry plus a Postfix-defined suffix).</dd> 
<dt><b>user</b></dt> 
<dd>Parameters with user-defined names.</dd> 
<dt><b>all</b></dt> 
<dd>All the above classes.</dd>
</dl> <dl> 
 
<dd>The default is as if &quot;<b>-C all</b>&quot; is specified. <p>This feature is available with Postfix 2.9 and later.</p> </dd> 
<dt><b>-d</b></dt> 
<dd>Print <b>main.cf</b> default parameter settings instead of actual settings. Specify <b>-df</b> to fold long lines for human readability (Postfix 2.9 and later).</dd> 
<dt><b>-e</b></dt> 
<dd>Edit the <b>main.cf</b> configuration file, and update parameter settings with the &quot;<i>name=value</i>&quot; pairs on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line. <p>With <b>-M</b>, edit the <b>master.cf</b> configuration file, and replace one or more service entries with new values as specified with &quot;<i>service/type=value</i>&quot; on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line.</p> <p>With <b>-F</b>, edit the <b>master.cf</b> configuration file, and replace one or more service fields with new values as specified with &quot;<i>service/type/field=value</i>&quot; on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line. Currently, the &quot;command&quot; field contains the command name and command arguments. This may change in the near future, so that the &quot;command&quot; field contains only the command name, and a new &quot;arguments&quot; pseudofield contains the command arguments.</p> <p>With <b>-P</b>, edit the <b>master.cf</b> configuration file, and add or update one or more service parameter settings (-o parameter=value settings) with new values as specified with &quot;<i>service/type/parameter=value</i>&quot; on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line.</p> <p>In all cases the file is copied to a temporary file then renamed into place. Specify quotes to protect special characters and whitespace on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line.</p> <p>The <b>-e</b> option is no longer needed with Postfix version 2.8 and later, as it is assumed whenever a value is specified (empty or non-empty).</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Fold long lines when printing <b>main.cf</b> or <b>master.cf</b> configuration file entries, for human readability. <p>This feature is available with Postfix 2.9 and later.</p> </dd> 
<dt><b>-F</b></dt> 
<dd>Show <b>master.cf</b> per-entry field settings (by default all services and all fields), formatted as &quot;<i>service/type/field=value</i>&quot;, one per line. Specify <b>-Ff</b> to fold long lines. <p>Specify one or more &quot;<i>service/type/field</i>&quot; instances on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line to limit the output to fields of interest. Trailing parameter name or service type fields that are omitted will be handled as &quot;*&quot; wildcard fields.</p> <p>This feature is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>-h</b></dt> 
<dd>Show parameter or attribute values without the &quot;<i>name</i> = &quot; label that normally precedes the value.</dd> 
<dt><b>-H</b></dt> 
<dd>Show parameter or attribute names without the &quot; = <i>value</i>&quot; that normally follows the name. <p>This feature is available with Postfix 3.1 and later.</p> </dd> 
<dt><b>-j</b></dt> 
<dd>JSON output. Format main.cf or master.cf settings as one <b>{&quot;</b><i>key</i><b>&quot;: &quot;</b><i>value</i><b>&quot;}</b> object per line. <p>This feature is available with Postfix 3.11 and later.</p> </dd> 
<dt><b>-l</b></dt> 
<dd>List the names of all supported mailbox locking methods. Postfix supports the following methods:</dd>
</dl> <dl> 
<dt><b>flock</b></dt> 
<dd>A kernel-based advisory locking method for local files only. This locking method is available on systems with a BSD compatible library.</dd> 
<dt><b>fcntl</b></dt> 
<dd>A kernel-based advisory locking method for local and remote files.</dd> 
<dt><b>dotlock</b></dt> 
<dd>An application-level locking method. An application locks a file named <i>filename</i> by creating a file named <i>filename</i><b>.lock</b>. The application is expected to remove its own lock file, as well as stale lock files that were left behind after abnormal program termination.</dd>
</dl> <dl> 
<dt><b>-m</b></dt> 
<dd>List the names of all supported lookup table types. In Postfix configuration files, lookup tables are specified as <i>type</i><b>:</b><i>name</i>, where <i>type</i> is one of the types listed below. The table <i>name</i> syntax depends on the lookup table type as described in the DATABASE_README document.</dd>
</dl> <dl> 
<dt><b>btree</b></dt> 
<dd>A sorted, balanced tree structure. Available on systems with support for Berkeley DB databases.</dd> 
<dt><b>cdb</b></dt> 
<dd>A read-optimized structure with no support for incremental updates. Available on systems with support for CDB databases. <p>This feature is available with Postfix 2.2 and later.</p> </dd> 
<dt><b>cidr</b></dt> 
<dd>A table that associates values with Classless Inter-Domain Routing (CIDR) patterns. This is described in <b><a href="/docs/linux/man/5-cidr_table/">cidr_table</a></b>(5). <p>This feature is available with Postfix 2.2 and later.</p> </dd> 
<dt><b>dbm</b></dt> 
<dd>An indexed file type based on hashing. Available on systems with support for DBM databases.</dd> 
<dt><b>debug</b></dt> 
<dd>An adapter for another table that causes all accesses to be logged. The table name syntax is <i>type</i><b>:</b><i>name</i>. Example usage: <b>debug:hash:/etc/postfix/example</b>. The formats of the log messages are unspecified and subject to change. Warning: If a query or the underlying table contains sensitive information (such as a password), that information might be logged. <p>This feature is available with Postfix 3.11 and later.</p> </dd> 
<dt><b>environ</b></dt> 
<dd>The UNIX process environment array. The lookup key is the environment variable name; the table name is ignored. Originally implemented for testing, someone may find this useful someday.</dd> 
<dt><b>fail</b></dt> 
<dd>A table that reliably fails all requests. The lookup table name is used for logging. This table exists to simplify Postfix error tests. <p>This feature is available with Postfix 2.9 and later.</p> </dd> 
<dt><b>hash</b></dt> 
<dd>An indexed file type based on hashing. Available on systems with support for Berkeley DB databases.</dd> 
<dt><b>inline</b> (read-only)</dt> 
<dd>A non-shared, in-memory lookup table. Example: &quot;<b>inline:{</b> <b></b><i>key</i><b>=</b><i>value</i><b>, { </b><i>key</i><b> = </b><i>text with whitespace</i> <i>or comma</i><b> }}</b>&quot;. Key-value pairs are separated by whitespace or comma; with a key-value pair inside &quot;<b>{}</b>&quot;, whitespace is ignored after the opening &quot;<b>{</b>&quot;, around the &quot;<b>=</b>&quot; between key and value, and before the closing &quot;<b>}</b>&quot;. Inline tables eliminate the need to create a database file for just a few fixed elements. See also the <i>static:</i> map type. <p>This feature is available with Postfix 3.0 and later.</p> </dd> 
<dt><b>internal</b></dt> 
<dd>A non-shared, in-memory hash table. Its content are lost when a process terminates.</dd> 
<dt><b>lmdb</b></dt> 
<dd>OpenLDAP LMDB database (a memory-mapped, persistent file). Available on systems with support for LMDB databases. This is described in <b>lmdb_table</b>(5). <p>This feature is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>ldap</b> (read-only)</dt> 
<dd>LDAP database client. This is described in <b><a href="/docs/linux/man/5-ldap_table/">ldap_table</a></b>(5).</dd> 
<dt><b>memcache</b></dt> 
<dd>Memcache database client. This is described in <b><a href="/docs/linux/man/5-memcache_table/">memcache_table</a></b>(5). <p>This feature is available with Postfix 2.9 and later.</p> </dd> 
<dt><b>mongodb</b></dt> 
<dd>MongoDB database client. This is described in <b>mongodb_table</b>(5). <p>This feature is available with Postfix 3.9 and later.</p> </dd> 
<dt><b>mysql</b> (read-only)</dt> 
<dd>MySQL database client. Available on systems with support for MySQL databases. This is described in <b><a href="/docs/linux/man/5-mysql_table/">mysql_table</a></b>(5).</dd> 
<dt><b>pcre</b> (read-only)</dt> 
<dd>A lookup table based on Perl Compatible Regular Expressions. The file format is described in <b><a href="/docs/linux/man/5-pcre_table/">pcre_table</a></b>(5).</dd> 
<dt><b>pgsql</b> (read-only)</dt> 
<dd>PostgreSQL database client. This is described in <b><a href="/docs/linux/man/5-pgsql_table/">pgsql_table</a></b>(5). <p>This feature is available with Postfix 2.1 and later.</p> </dd> 
<dt><b>pipemap</b> (read-only)</dt> 
<dd>A lookup table that constructs a pipeline of tables. Example: &quot;<b>pipemap:{</b><i>type_1:name_1, ..., type_n:name_n</i><b>}</b>&quot;. Each &quot;pipemap:&quot; query is given to the first table. Each lookup result becomes the query for the next table in the pipeline, and the last table produces the final result. When any table lookup produces no result, the pipeline produces no result. The first and last characters of the &quot;pipemap:&quot; table name must be &quot;<b>{</b>&quot; and &quot;<b>}</b>&quot;. Within these, individual maps are separated with comma or whitespace. <p>This feature is available with Postfix 3.0 and later.</p> </dd> 
<dt><b>proxy</b></dt> 
<dd>Postfix <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) client for shared access to Postfix databases. The table name syntax is <i>type</i><b>:</b><i>name</i>. <p>This feature is available with Postfix 2.0 and later.</p> </dd> 
<dt><b>randmap</b> (read-only)</dt> 
<dd>An in-memory table that performs random selection. Example: &quot;<b>randmap:{</b><i>result_1, ..., result_n</i><b>}</b>&quot;. Each table query returns a random choice from the specified results. The first and last characters of the &quot;randmap:&quot; table name must be &quot;<b>{</b>&quot; and &quot;<b>}</b>&quot;. Within these, individual results are separated with comma or whitespace. To give a specific result more weight, specify it multiple times. <p>This feature is available with Postfix 3.0 and later.</p> </dd> 
<dt><b>regexp</b> (read-only)</dt> 
<dd>A lookup table based on regular expressions. The file format is described in <b><a href="/docs/linux/man/5-regexp_table/">regexp_table</a></b>(5).</dd> 
<dt><b>sdbm</b></dt> 
<dd>An indexed file type based on hashing. Available on systems with support for SDBM databases. <p>This feature is available with Postfix 2.2 and later.</p> </dd> 
<dt><b>socketmap</b> (read-only)</dt> 
<dd>Sendmail-style socketmap client. The table name is <b>inet</b>:<i>host</i>:<i>port</i>:<i>name</i> for a TCP/IP server, or <b>unix</b>:<i>pathname</i>:<i>name</i> for a UNIX-domain server. This is described in <b><a href="/docs/linux/man/5-socketmap_table/">socketmap_table</a></b>(5). <p>This feature is available with Postfix 2.10 and later.</p> </dd> 
<dt><b>sqlite</b> (read-only)</dt> 
<dd>SQLite database. This is described in <b><a href="/docs/linux/man/5-sqlite_table/">sqlite_table</a></b>(5). <p>This feature is available with Postfix 2.8 and later.</p> </dd> 
<dt><b>static</b> (read-only)</dt> 
<dd>A table that always returns its name as lookup result. For example, <b>static:foobar</b> always returns the string <b>foobar</b> as lookup result. Specify &quot;<b>static:{ </b><i>text</i> <i>with whitespace</i><b> }</b>&quot; when the result contains whitespace; this form ignores whitespace after the opening &quot;<b>{</b>&quot; and before the closing &quot;<b>}</b>&quot;. See also the <i>inline:</i> map. <p>The form &quot;<b>static:{</b><i>text</i><b>}</b> is available with Postfix 3.0 and later.</p> </dd> 
<dt><b>tcp</b> (read-only)</dt> 
<dd>TCP/IP client. The protocol is described in <b><a href="/docs/linux/man/5-tcp_table/">tcp_table</a></b>(5).</dd> 
<dt><b>texthash</b> (read-only)</dt> 
<dd>Produces similar results as hash: files, except that you don't need to run the <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) command before you can use the file, and that it does not detect changes after the file is read. <p>This feature is available with Postfix 2.8 and later.</p> </dd> 
<dt><b>unionmap</b> (read-only)</dt> 
<dd>A table that sends each query to multiple lookup tables and that concatenates all found results, separated by comma. The table name syntax is the same as for <b>pipemap</b>. <p>This feature is available with Postfix 3.0 and later.</p> </dd> 
<dt><b>unix</b> (read-only)</dt> 
<dd>A limited view of the UNIX authentication database. The following tables are implemented:</dd>
</dl> <dl> 
<dt><b>unix:passwd.byname</b></dt> 
<dd>The table is the UNIX password database. The key is a login name. The result is a password file entry in <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) format.</dd> 
<dt><b>unix:group.byname</b></dt> 
<dd>The table is the UNIX group database. The key is a group name. The result is a group file entry in <b><a href="/docs/linux/man/5-group/">group</a></b>(5) format.</dd>
</dl> <dl> 
 
<dd>Other table types may exist depending on how Postfix was built.</dd> 
<dt><b>-M</b></dt> 
<dd>Show <b>master.cf</b> file contents instead of <b>main.cf</b> file contents. Specify <b>-Mf</b> to fold long lines for human readability. <p>Specify zero or more arguments, each with a <i>service-name</i> or <i>service-name/service-type</i> pair, where <i>service-name</i> is the first field of a master.cf entry and <i>service-type</i> is one of (<b>inet</b>, <b>unix</b>, <b>fifo</b>, or <b>pass</b>).</p> <p>If <i>service-name</i> or <i>service-name/service-type</i> is specified, only the matching master.cf entries will be output. For example, &quot;<b>postconf -Mf smtp</b>&quot; will output all services named &quot;smtp&quot;, and &quot;<b>postconf -Mf smtp/inet</b>&quot; will output only the smtp service that listens on the network. Trailing service type fields that are omitted will be handled as &quot;*&quot; wildcard fields.</p> <p>This feature is available with Postfix 2.9 and later. The syntax was changed from &quot;<i>name.type</i>&quot; to &quot;<i>name/type</i>&quot;, and &quot;*&quot; wildcard support was added with Postfix 2.11.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>Show only configuration parameters that have explicit <i>name=value</i> settings in <b>main.cf</b>. Specify <b>-nf</b> to fold long lines for human readability (Postfix 2.9 and later). To show settings that differ from built-in defaults only, use the following bash syntax: <pre>    LANG=C comm -23 &lt;(postconf -n) &lt;(postconf -d)</pre> Replace &quot;-23&quot; with &quot;-12&quot; to show settings that duplicate built-in defaults.</dd> 
<dt><b>-o </b><i>name=value</i></dt> 
<dd>Override <b>main.cf</b> parameter settings. This lets you see the effect changing a parameter would have when it is used in other configuration parameters, e.g.: <pre>    postconf -x -o stress=yes</pre> <p>This feature is available with Postfix 2.10 and later.</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Show <b>main.cf</b> parameter settings. This is the default. <p>This feature is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>-P</b></dt> 
<dd>Show <b>master.cf</b> service parameter settings (by default all services and all parameters), formatted as &quot;<i>service/type/parameter=value</i>&quot;, one per line. Specify <b>-Pf</b> to fold long lines. <p>Specify multiple <b>-P</b> options to also list service parameters that are not set in master.cf. This is useful with <b>-x</b> to evaluate the impact of master.cf overrides on other parameter settings.</p> <p>Specify one or more &quot;<i>service/type/parameter</i>&quot; instances on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line to limit the output to parameters of interest. Trailing parameter name or service type fields that are omitted will be handled as &quot;*&quot; wildcard fields.</p> <p>This feature is available with Postfix 2.11 and later.</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Do not log warnings for deprecated or unused parameters. <p>This feature is available with Postfix 3.9 and later.</p> </dd> 
<dt><b>-t</b> [<i>template_file</i>]</dt> 
<dd>Display the templates for text that appears at the beginning of delivery status notification (DSN) messages, without expanding $<b>name</b> expressions. <p>To override the <b>bounce_template_file</b> parameter setting, specify a template file name at the end of the &quot;<b>postconf</b> <b>-t</b>&quot; command line. Specify an empty file name to display built-in templates (in shell language: &quot;&quot;).</p> <p>This feature is available with Postfix 2.3 and later.</p> </dd> 
<dt><b>-T </b><i>mode</i></dt> 
<dd>If Postfix is compiled without TLS support, the <b>-T</b> option produces no output. Otherwise, if an invalid <i>mode</i> is specified, the <b>-T</b> option reports an error and exits with a non-zero status code. The valid modes are:</dd>
</dl> <dl> 
<dt><b>compile-version</b></dt> 
<dd>Output the OpenSSL version that Postfix was compiled with (i.e. the OpenSSL version in a header file). The output format is the same as with the command &quot;<b>openssl version</b>&quot;.</dd> 
<dt><b>run-version</b></dt> 
<dd>Output the OpenSSL version that Postfix is linked with at runtime (i.e. the OpenSSL version in a shared library).</dd> 
<dt><b>public-key-algorithms</b></dt> 
<dd>Output the lower-case names of the supported public-key algorithms, one per-line.</dd>
</dl> <dl> 
 
<dd>This feature is available with Postfix 3.1 and later.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. Multiple <b>-v</b> options make the software increasingly verbose.</dd> 
<dt><b>-x</b></dt> 
<dd>Expand <i>$name</i> in <b>main.cf</b> or <b>master.cf</b> parameter values. The expansion is recursive. <p>This feature is available with Postfix 2.10 and later.</p> </dd> 
<dt><b>-X</b></dt> 
<dd>Edit the <b>main.cf</b> configuration file, and remove the parameters named on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line. Specify a list of parameter names, not &quot;<i>name=value</i>&quot; pairs. <p>With <b>-M</b>, edit the <b>master.cf</b> configuration file, and remove one or more service entries as specified with &quot;<i>service/type</i>&quot; on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line.</p> <p>With <b>-P</b>, edit the <b>master.cf</b> configuration file, and remove one or more service parameter settings (-o parameter=value settings) as specified with &quot;<i>service/type/parameter</i>&quot; on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line.</p> <p>In all cases the file is copied to a temporary file then renamed into place. Specify quotes to protect special characters on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line.</p> <p>There is no <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command to perform the reverse operation.</p> <p>This feature is available with Postfix 2.10 and later. Support for -M and -P was added with Postfix 2.11.</p> </dd> 
<dt><b>-#</b></dt> 
<dd>Edit the <b>main.cf</b> configuration file, and comment out the parameters named on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line, so that those parameters revert to their default values. Specify a list of parameter names, not &quot;<i>name=value</i>&quot; pairs. <p>With <b>-M</b>, edit the <b>master.cf</b> configuration file, and comment out one or more service entries as specified with &quot;<i>service/type</i>&quot; on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line.</p> <p>In all cases the file is copied to a temporary file then renamed into place. Specify quotes to protect special characters on the <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command line.</p> <p>There is no <b><a href="/docs/linux/man/1-postconf/">postconf</a></b>(1) command to perform the reverse operation.</p> <p>This feature is available with Postfix 2.6 and later. Support for -M was added with Postfix 2.11.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2><p>Problems are reported to the standard error stream.</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Directory with Postfix configuration files.</dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The following <b>main.cf</b> parameters are especially relevant to this program.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>bounce_template_file (empty)</b></dt> 
<dd>Pathname of a configuration file with bounce message templates.</dd>
</dl> <h2>FILES</h2>
<pre>/etc/postfix/main.cf, Postfix configuration parameters
/etc/postfix/master.cf, Postfix master daemon configuration</pre> <h2>SEE ALSO</h2>
<pre>bounce(5), bounce template file format
master(5), master.cf configuration file syntax
postconf(5), main.cf configuration file syntax</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf</b> <b>html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
