---
title: "mariadb-upgrade(1)"
name: "mariadb-upgrade"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-upgrade/"
description: "mariadb-upgrade – check tables for MariaDB upgrade (mariadb-upgrade is now a symlink to mariadb-upgrade)"
---

<p>mariadb-upgrade – check tables for MariaDB upgrade (mariadb-upgrade is now a symlink to mariadb-upgrade)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-upgrade [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-upgrade</b> examines all tables in all databases for incompatibilities with the current version of the MariaDB Server. <b>mariadb-upgrade</b> also upgrades the system tables so that you can take advantage of new privileges or capabilities that might have been added.</p>
<p><b>mariadb-upgrade</b> should be executed each time you upgrade MariaDB.</p>
<p>If a table is found to have a possible incompatibility, <b>mariadb-upgrade</b> performs a table check. If any problems are found, a table repair is attempted.</p>

<p><br/>
<b>Note</b>
</p><p>On Windows Server 2008 and Windows Vista, you must run <b>mariadb-upgrade</b> with administrator privileges. You can do this by running a Command Prompt as Administrator and running the command. Failure to do so may result in the upgrade failing to execute correctly.</p>
 
<p><br/>
<b>Caution</b>
</p><p>You should always back up your current MariaDB installation <i>before</i> performing an upgrade.</p>
 <p>To use <b>mariadb-upgrade</b>, make sure that the server is running, and then invoke it like this:</p>
 <pre>shell&gt; <b>mariadb-upgrade [</b><b></b><i>options</i><b>]</b></pre> <p>After running <b>mariadb-upgrade</b>, stop the server and restart it so that any changes made to the system tables take effect.</p>
<p><b>mariadb-upgrade</b> executes the following commands to check and repair tables and to upgrade the system tables:</p>
 <pre>mariadb-check --all-databases --check-upgrade --auto-repair
mariadb &lt; <i>fix_priv_tables</i>
mariadb-check --all-databases --check-upgrade --fix-db-names --fix-table-names</pre> <p>Notes about the preceding commands:</p>

<p>•Because <b>mariadb-upgrade</b> invokes <b>mariadb-check</b> with the <b>--all-databases</b> option, it processes all tables in all databases, which might take a long time to complete. Each table is locked and therefore unavailable to other sessions while it is being processed. Check and repair operations can be time-consuming, particularly for large tables.</p>

<p>•For details about what checks the <b>--check-upgrade</b> option entails, see the description of the FOR UPGRADE option of the CHECK TABLE statement.</p>

<p>•<i>fix_priv_tables</i> represents a script generated internally by <b>mariadb-upgrade</b> that contains SQL statements to upgrade the tables in the mysql database.</p>
<p>All checked and repaired tables are marked with the current MariaDB version number. This ensures that next time you run <b>mariadb-upgrade</b> with the same version of the server, it can tell whether there is any need to check or repair the table again.</p>
<p><b>mariadb-upgrade</b> also saves the MariaDB version number in a file named mariadb-upgrade_info in the data directory. This is used to quickly check whether all tables have been checked for this release so that table-checking can be skipped. To ignore this file and perform the check regardless, use the <b>--force</b> option.</p>
<p>For this reason, <b>mariadb-upgrade</b> needs to be run as a user with write access to the data directory.</p>
<p>If you install MariaDB from RPM packages on Linux, you must install the server and client RPMs. <b>mariadb-upgrade</b> is included in the server RPM but requires the client RPM because the latter includes <b>mariadb-check</b>.</p>
<p><b>mariadb-upgrade</b> supports the following options, which can be specified on the command line or in the [mariadb-upgrade] and [client] option file groups. Other options are passed to <b>mariadb-check</b>. For example, it might be necessary to specify the <b>--password[=</b><b></b><i>password</i><b>]</b> option. <b>mariadb-upgrade</b> also supports the options for processing option files.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a short help message and exit.</p> 
<p>•<b>--basedir=</b><b></b><i>path</i></p><p>Old option accepted for backward compatibility but ignored.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i></p><p>Old option accepted for backward compatibility but ignored.</p> 
<p>•<b>--check-if-upgrade-is-needed</b></p><p>Exit with a status code indicating if an upgrade is needed. Returns 0 if upgrade needed or current version couldn't be determined, 1 when no action required.</p> 
<p>•<b>--datadir=</b><b></b><i>path</i></p><p>Old option accepted for backward compatibility but ignored.</p> 
<p>•<b>--debug=</b><b></b><i>path</i>, <b>-# </b><i>path</i></p><p>For debug builds, output debug log.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b>, <b>-T</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--default-character-set=</b><b></b><i>name</i></p><p>Old option accepted for backward compatibility but ignored.</p> 
<p>•<b>--force</b></p><p>Ignore the mariadb-upgrade_info file and force execution of <b>mariadb-check</b> even if <b>mariadb-upgrade</b> has already been executed for the current version of MariaDB.</p> 
<p>•<b>--host</b></p><p>Connect to MariaDB on the given host.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-upgrade</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--silent</b></p><p>Print less information.</p> 
<p>•<b>--socket=</b><b></b><i>path</i>, <b>-S </b><b></b><i>path</i></p><p>For connections to localhost, the Unix socket file to use, or, on Windows, the name of the named pipe to use.</p> 
<p>•<b>--ssl</b></p><p>Enable SSL for connection (automatically enabled with other flags). Disable with <b>--skip-ssl</b>.</p> 
<p>•<b>--ssl-ca=</b><i>name</i></p><p>CA file in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-capath=</b><i>name</i></p><p>CA directory (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-cert=</b><i>name</i></p><p>X509 cert in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-cipher=</b><i>name</i></p><p>SSL cipher to use (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-key=</b><i>name</i></p><p>X509 key in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-crl=</b><i>name</i></p><p>Certificate revocation list (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-crlpath=</b><i>name</i></p><p>Certificate revocation list path (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-verify-server-cert</b></p><p>Verify server's &quot;Common Name&quot; in its cert against hostname used when connecting. This option is disabled by default.</p> 
<p>•<b>--tmpdir=</b><b></b><i>path</i>, <b>-t </b><b></b><i>path</i></p><p>The path name of the directory to use for creating temporary files.</p> 
<p>•<b>--upgrade-system-tables</b>, <b>-s </b></p><p>Only upgrade the system tables in the mysql database. Tables in other databases are not checked or touched.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server and not using the current login.</p> 
<p>•<b>--verbose</b></p><p>Display more output about the process. Using it twice will print connection arguments; using it 3 times will print out all CHECK, RENAME and ALTER TABLE commands used during the check phase; using it 4 times (added in MariaDB 10.0.14) will also write out all mariadb-check commands used; using it 5 times will print all the mariadb commands used and their results while running mariadb-fix-privilege-tables script.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Output version information and exit.</p> 
<p>•<b>--version-check</b>, <b>-k</b></p><p>Run this program only if its 'server version' matches the version of the server to which it's connecting. Note: the 'server version' of the program is the version of the MariaDB server with which it was built/distributed. Defaults to on; use <b>--skip-version-check</b> to disable.</p> 
<p>•<b>--write-binlog</b></p><p>Cause binary logging to be enabled while <b>mariadb-upgrade</b> runs.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
