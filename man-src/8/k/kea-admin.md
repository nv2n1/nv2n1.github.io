---
title: "kea-admin(8)"
name: "kea-admin"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kea-admin/"
description: "kea-admin – Shell script for managing Kea databases"
---

<p>kea-admin – Shell script for managing Kea databases</p> <h2>SYNOPSIS</h2>
<pre><code>kea-admin [command] [backend] [-h database_host] [-P database_port] [-u database_username] [-p [database_password]] [-n database_name] [-d script_directory] [-v] [-x extra_argument [-x extra_argument ...]] [-4 | -6] [-i input_file] [-o output_file] [-y]</code></pre><h2>DESCRIPTION</h2>
<p><b>kea-admin</b> is a shell script that offers database maintenance. In particular, it features database initialization, database version checking, and database schema upgrading.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b><b>command</b></b></dt> 
<dd>Specifies the command to be issued to the servers. It can be one of the following:</dd>
</dl> <dl> 
<dt><b><b>db-init</b></b></dt> 
<dd>Initializes a new database schema. This is useful during a new Kea installation. The database is initialized to the latest version supported by the version of the software being installed.</dd> 
<dt><b><b>db-version</b></b></dt> 
<dd>Reports the database backend version number. This is not necessarily equal to the Kea version number, as each backend has its own versioning scheme.</dd> 
<dt><b><b>db-upgrade</b></b></dt> 
<dd>Conducts a database schema upgrade. This is useful when upgrading Kea.</dd> 
<dt><b><b>lease-dump</b></b></dt> 
<dd>Dumps the contents of the lease database (for MySQL or PostgreSQL backends) to a CSV (comma-separated values) text file. (Support for the Cassandra backend has been deprecated.) The first line of the file contains the column names. This can be used as a way to switch from a database backend to a memfile backend. It can also be used as a diagnostic tool, as it provides a portable form of the lease data. There are other mandatory arguments that must be used together with this command: either <b>-4</b> or <b>-6</b> must be specified, and either <b>-o</b> or <b>--output</b> must be provided.</dd> 
<dt><b><b>lease-upload</b></b></dt> 
<dd>Uploads leases from a CSV (comma-separated values) text file to a MySQL or a PostgreSQL lease database. The CSV file needs to be in memfile format. There are other mandatory arguments that must be used together with this command: either <b>-4</b> or <b>-6</b> must be specified, and either <b>-i</b> or <b>--input</b> must be provided.</dd> 
<dt><b><b>stats-recount</b></b></dt> 
<dd>Recounts lease statistics for a MySQL or PostgreSQL database.</dd>
</dl>
<dl> 
<dt><b><b>backend</b></b></dt> 
<dd>Specifies the backend type. Currently allowed backends are: memfile, mysql, and pgsql; cql has been deprecated.</dd> 
<dt><b><b>-h|--host hostname</b></b></dt> 
<dd>Specifies the hostname when connecting to a database. The default value is <b>localhost</b>.</dd> 
<dt><b><b>-i|--input input_file</b></b></dt> 
<dd>Specifies the CSV (comma-separated values) text file with the leases to be uploaded; required for <b>lease-upload</b>.</dd> 
<dt><b><b>-P|--port port</b></b></dt> 
<dd>Specifies the port when connecting to a database. If not specified, the default value chosen by the database client is used.</dd> 
<dt><b><b>-u|--user username</b></b></dt> 
<dd>Specifies the username when connecting to a database. The default value is <b>keatest</b>.</dd> 
<dt><b><b>-p|--password password</b></b></dt> 
<dd>Specifies the password when connecting to a database. If only <b>-p</b> or <b>--password</b> is given, the user is prompted for a password. If not specified at all, the <b>KEA_ADMIN_DB_PASSWORD</b> environment variable is checked for a value and used if it exists. Otherwise the default value of <b>1234</b> is used.</dd> 
<dt><b><b>-n|--name database-name</b></b></dt> 
<dd>Specifies the name of the database to connect to. The default value is <b>keatest</b>.</dd> 
<dt><b><b>-d|--directory script-directory</b></b></dt> 
<dd>Specifies the override scripts directory. That script is used during upgrades, database initialization, and possibly other operations. The default value is <b>(prefix)/share/kea/scripts/</b>.</dd> 
<dt><b><b>-o|--output output_file</b></b></dt> 
<dd>Specifies the file to which the lease data will be dumped. Required for <b>lease-dump</b>.</dd> 
<dt><b><b>-v|--version</b></b></dt> 
<dd>Displays the Kea version.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Displays the extended Kea version.</dd> 
<dt><b><b>-4</b></b></dt> 
<dd>Directs <b>kea-admin</b> to lease-dump the DHCPv4 leases. Incompatible with the -6 option.</dd> 
<dt><b><b>-6</b></b></dt> 
<dd>Directs <b>kea-admin</b> to lease-dump the DHCPv6 leases. Incompatible with the -4 option.</dd> 
<dt><b><b>-x|--extra</b></b></dt> 
<dd>Specifies an extra argument to pass to the database command tool e.g. to invoke <b>mysql</b> with the <b>--ssl</b> argument. This can be repeated to pass more than one argument. Quotes are not preserved. Avoid commands containing spaces.</dd> 
<dt><b><b>-y|--yes</b></b></dt> 
<dd>Assume yes on overwriting temporary files.</dd>
</dl><h2>DOCUMENTATION</h2>
<p>Kea comes with an extensive Kea Administrator Reference Manual that covers all aspects of running the Kea software - compilation, installation, configuration, configuration examples, and much more. Kea also features a Kea Messages Manual, which lists all possible messages Kea can print with a brief description for each of them. Both documents are available in various formats (.txt, .html, .pdf) with the Kea distribution. The Kea documentation is available at &lt;https://kea.readthedocs.io&gt;.</p>
<p>Kea source code is documented in the Kea Developer's Guide, available at &lt;https://reports.kea.isc.org/dev_guide/&gt;.</p>
<p>The Kea project website is available at &lt;https://kea.isc.org&gt;.</p> <h2>MAILING LISTS AND SUPPORT</h2>
<p>There are two public mailing lists available for the Kea project. <b>kea-users</b> (kea-users at lists.isc.org) is intended for Kea users, while <b>kea-dev</b> (kea-dev at lists.isc.org) is intended for Kea developers, prospective contributors, and other advanced users. Both lists are available at &lt;https://lists.isc.org&gt;. The community provides best-effort support on both of those lists.</p>
<p>ISC provides professional support for Kea services. See &lt;https://www.isc.org/kea/&gt; for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kea-dhcp4/">kea-dhcp4</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-dhcp6/">kea-dhcp6</a>(8)</b>, <b><a href="/docs/linux/man/8-kea-dhcp-ddns/">kea-dhcp-ddns</a>(8)</b>, <b>kea-ctrl-agent(8)</b>, <b><a href="/docs/linux/man/8-keactrl/">keactrl</a>(8)</b>, <b><a href="/docs/linux/man/8-perfdhcp/">perfdhcp</a>(8)</b>, <b>kea-netconf(8)</b>, Kea Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2019-2025, Internet Systems Consortium</p>
