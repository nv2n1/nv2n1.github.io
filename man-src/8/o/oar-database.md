---
title: "oar-database(8)"
name: "oar-database"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oar-database/"
description: "oar-database – manage OAR database."
---

<p>oar-database – manage OAR database.</p> <h2>SYNOPSIS</h2>
<p>oar-database --create [OPTIONS]</p><p>oar-database --drop [OPTIONS]</p><p>oar-database --upgrade [OPTIONS]</p><p>oar-database --reset [OPTIONS]</p><p>oar-database --check [OPTIONS]</p><h2>DESCRIPTION</h2>
<p>OAR uses a database for it's persitent data either using the MySQL or PostgreSQL backend (see oar.conf). oar-database is provided to manage that database.</p> <h2>ACTIONS</h2>
<dl> 
<dt><b>--create</b></dt> 
<dd>Create an OAR database: inject schema and default data and create users/roles.</dd> 
<dt><b>--drop</b></dt> 
<dd>Drop an existing OAR database and associated users/roles.</dd> 
<dt><b>--upgrade</b></dt> 
<dd>Upgrade an existing OAR database.</dd> 
<dt><b>--reset</b></dt> 
<dd>Reset an existing OAR database to the state of the fresh new one.</dd> 
<dt><b>--check</b></dt> 
<dd>Check that OAR database is accessible and up to date (schema version).</dd>
</dl> <h2>OPTIONS</h2> <h3>General parameters</h3>
<dl> 
<dt><b>--conf</b>=<i>OAR_CONF_FILE</i></dt> 
<dd>Define the OAR configuration file to use. By default <i>/etc/oar/oar.conf</i> is used. If this file doesn't exist, the default parameters for each value are used.</dd> 
<dt><b>--update-conf</b></dt> 
<dd>The database parameters given in the command line are written to the OAR_CONF_FILE</dd> 
<dt><b>-f,--force-sql</b></dt> 
<dd>Force to continue the execution even if a SQL command fails</dd> 
<dt><b>-y,--force-yes</b></dt> 
<dd>Force oar-database to continue without prompt even if it could be harmful.</dd>
</dl> <h3>Database backend parameters</h3>
<p>These parameters are only required by the <i>--create</i> and <i>--drop</i> actions.</p>
<dl> 
<dt><b>--db-is-local</b></dt> 
<dd>PostgreSQL: use local admin account to execute admin commands. MySQL: use the unix socket connection to execute admin commands.</dd> 
<dt><b>--db-admin-user</b>=<i>DB_ADMIN_USER</i></dt> 
<dd>Set database backend admin username.</dd> 
<dt><b>--db-admin-pass</b>=<i>DB_ADMIN_PASS</i></dt> 
<dd>Set database backend admin password.</dd>
</dl> <h3>OAR database parameters</h3>
<p>If not specified, OAR database parameters are taken from <i>OAR_CONF_FILE</i>. Please prefer setting the configurations in that file instead of using these options.</p>
<dl> 
<dt><b>--db-type</b>=<i>DB_TYPE</i></dt> 
<dd>Database backend to use, <i>mysql</i> or <i>Pg</i> (for PostgreSQL).</dd> 
<dt><b>--db-user</b>=<i>DB_USER</i></dt> 
<dd>Set OAR username to access the database. Override the one set in OAR_CONF_FILE.</dd> 
<dt><b>--db-pass</b>=<i>DB_PASS</i></dt> 
<dd>Set OAR user password to access the database. Override the one set in OAR_CONF_FILE.</dd> 
<dt><b>--db-host</b>=<i>DB_HOST</i></dt> 
<dd>Set the database backend hostname. Override the one set in OAR_CONF_FILE.</dd> 
<dt><b>--db-port</b>=<i>DB_PORT</i></dt> 
<dd>Set the database backend TCP port. Override the one set in OAR_CONF_FILE.</dd> 
<dt><b>--db-name</b>=<i>DB_NAME</i></dt> 
<dd>Set OAR database name. Override the one set in OAR_CONF_FILE.</dd> 
<dt><b>--db-ro-user</b>=<i>DB_RO_USER</i></dt> 
<dd>Set OAR username for read-only access the database. Override the one set in OAR_CONF_FILE.</dd> 
<dt><b>--db-ro-pass</b>=<i>DB_RO_PASS</i></dt> 
<dd>Set OAR user password for read-only access the database. Override the one set in OAR_CONF_FILE.</dd> 
<dt><b>-d,--debug</b></dt> 
<dd>Activate the display of debugging information.</dd> 
<dt><b>-h,--help</b></dt> 
<dd>Display this help.</dd>
</dl> <h2>EXAMPLES</h2> <h3>MySQL</h3>
<p>First you need to specify the database parameters in /etc/oar/oar.conf. These parameters will be used by <b>oar-database</b>.</p>
<p>To create a new database (assuming that the MySQL root password is <b>PASS</b>):</p>
<p><b>oar-database --create --db-admin-user root --db-admin-pass PASS</b></p>
<p>Or if the MySQL server is local and accessible using the unix socket:</p>
<p><b>oar-database --create --db-is-local</b></p>
<p>To upgrade an existing database:</p>
<p><b>oar-database --upgrade</b></p> <h3>PostgreSQL</h3>
<p>First you need to specify the database parameters in /etc/oar/oar.conf. These parameters will be used by <b>oar-database</b>. If your PostgreSQL database is on the local system, you can use the <b>--db-is-local</b> option which will use PostgreSQL unix account (needs root privileges).</p>
<p>To create a new database:</p>
<p><b>oar-database --create --db-is-local</b></p>
<p>To upgrade an existing database:</p>
<p><b>oar-database --upgrade</b></p> <h3>Advanced usages</h3>
<p>To make some tests or to administrate several databases, you can also specify the sql parameters on the command line. For example:</p>
<p><b>oar-database --create --db-type=Pg --db-host=HOST \</b> <br/> <b> --db-user=oar --db-pass=PASS \</b> <br/> <b> --db-admin-user=ADMIN_USER --db-admin-pass=ADMIN_PASS</b></p>
<p>will create the oar database and the oar user on the postgresql system hosted by <b>HOST</b>. The user <b>ADMIN_USER</b> must have the right to create new databases and new roles on this system.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/lib/oar/database/mysql_structure.sql, /usr/lib/oar/database/pg_structure.sql</dt> 
<dd>SQL instructions for creating the structure of the oar database.</dd> 
<dt>/usr/lib/oar/database/mysql_default_admission_rules.sql, /usr/lib/oar/database/pg_default_admission_rules.sql</dt> 
<dd>SQL instructions for inserting the default admission rules in the oar database.</dd> 
<dt>/usr/lib/oar/database/default_data.sql</dt> 
<dd>SQL instructions for inserting the default data in the oar database.</dd> 
<dt>/usr/lib/oar/database/mysql_reset_structure.sql, /usr/lib/oar/database/pg_reset_structure.sql</dt> 
<dd>SQL instruction for emptying an existing oar database.</dd> 
<dt>/usr/lib/oar/database/mysql_structure_upgrade_*.sql, /usr/lib/oar/database/pg_structure_upgrade_*.sql</dt> 
<dd>SQL instructions for upgrading an existing database.</dd>
</dl> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2018 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
