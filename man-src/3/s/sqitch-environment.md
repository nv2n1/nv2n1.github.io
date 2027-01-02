---
title: "sqitch-environment(3)"
name: "sqitch-environment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-environment/"
description: "sqitch-environment – Environment variables recognized by Sqitch"
---

<p>sqitch-environment - Environment variables recognized by Sqitch</p> <h2>Description</h2>
<p>Sqitch supports a number of environment variables that affect its functionality. This document lists them all, along with brief descriptions of their purposes and pointers to relevant documentation.</p> <h3>Sqitch Environment</h3>
<dl> 
<dt>&quot;SQITCH_CONFIG&quot;</dt> 
<dd>Path to the project configuration file. Overrides the default, which is <i>./sqitch.conf</i>. See sqitch-config for details.</dd> 
<dt>&quot;SQITCH_USER_CONFIG&quot;</dt> 
<dd>Path to the user's configuration file. Overrides the default, which is <i>./.sqitch/sqitch.conf</i>. See sqitch-config for details.</dd> 
<dt>&quot;SQITCH_SYSTEM_CONFIG&quot;</dt> 
<dd>Path to the system's configuration file. Overrides the default, which is a file named &quot;sqitch.conf&quot; in the directory identified by &quot;sqitch --etc&quot;. See sqitch-config for details.</dd> 
<dt>&quot;SQITCH_TARGET&quot;</dt> 
<dd>The name or URI of the database target to connect to. Overrides values stored in the configuration, but not command-line options or arguments.</dd> 
<dt>&quot;SQITCH_USERNAME&quot;</dt> 
<dd>Username to use when connecting to a database, for those database engines that support authentication. Overrides values stored in a target URI or the configuration. See sqitch-authentication for details.</dd> 
<dt>&quot;SQITCH_PASSWORD&quot;</dt> 
<dd>Password to use when connecting to a database, for those database engines that support authentication. Overrides values stored in a target URI or the configuration. See sqitch-authentication for details.</dd> 
<dt>&quot;SQITCH_FULLNAME&quot;</dt> 
<dd>Full name of the current user. Used to identify the user adding a change to a plan file or deploying a change. Supersedes the &lt;user.name&gt; sqitch-config variable.</dd> 
<dt>&quot;SQITCH_EMAIL&quot;</dt> 
<dd>Email address of the current user. Used to identify the user adding a change to a plan file or deploying a change. Supersedes the &quot;user.email&quot; sqitch-config variable.</dd> 
<dt>&quot;SQITCH_ORIG_SYSUSER&quot;</dt> 
<dd>Username from the original system. Intended for use by scripts that run Sqitch from another host, where the originating host username should be passed to the execution host, such as this Docker script &lt;https://github.com/sqitchers/docker-sqitch/blob/main/docker-sqitch.sh&gt;.</dd> 
<dt>&quot;SQITCH_ORIG_FULLNAME&quot;</dt> 
<dd>Full name of the original system user. Intended for use by scripts that run Sqitch from another host, where the originating host user's identity should be passed to the execution host, such as this Docker script &lt;https://github.com/sqitchers/docker-sqitch/blob/main/docker-sqitch.sh&gt;. This value will be used only when neither the $SQITCH_FULLNAME nor the &quot;user.name&quot; sqitch-config variable is set.</dd> 
<dt>&quot;SQITCH_ORIG_EMAIL&quot;</dt> 
<dd>Email address of the original user. Intended for use by scripts that run Sqitch on a separate host, where the originating host user's identity should be passed to the execution host, such as this Docker script &lt;https://github.com/sqitchers/docker-sqitch/blob/main/docker-sqitch.sh&gt;. This value will be used only when neither the $SQITCH_EMAIL nor the &quot;user.email&quot; sqitch-config variable is set.</dd> 
<dt>&quot;SQITCH_EDITOR&quot;</dt> 
<dd>The editor that Sqitch will launch when the user needs to edit some text (a change note, for example). If unset, the &quot;core.editor&quot; configuration variable will be used. If it's not set, $VISUAL or $EDITOR will be consulted (in that order). Finally, if none of these are set, Sqitch will invoke &quot;notepad.exe&quot; on Windows and &quot;vi&quot; elsewhere.</dd> 
<dt>&quot;SQITCH_PAGER&quot;</dt> 
<dd>The pager program that Sqitch will use when a command (like &quot;sqitch log&quot;) produces multi-page output. If unset, the &quot;core.pager&quot; configuration variable will be used. If this is also not set, the &quot;PAGER&quot; environment variable will be used. Finally, if none of these are set, Sqitch will attempt to find and use one of the commonly used pager programs like &quot;less&quot; and &quot;more&quot;.</dd>
</dl> <h3>Engine Environments</h3>
<p>In addition to Sqitch's environment variables, some of the database engines support environment variables of their own. These are not comprehensive for all variables supported by a database engine, but document those supported by Sqitch's implementation for each engine.</p>
<p><i>PostgreSQL, YugabyteDB, CockroachDB</i></p>
<p>All the usual PostgreSQL environment variables &lt;https://www.postgresql.org/docs/current/static/libpq-envars.html&gt; should be implicitly used. However, the following variables are explicitly recognized by Sqitch:</p>
<dl> 
<dt>&quot;PGUSER&quot;</dt> 
<dd>The username to use to connect to the server. Superseded by $SQITCH_USERNAME and the target URI username.</dd> 
<dt>&quot;PGPASSWORD&quot;</dt> 
<dd>The password to use to connect to the server. Superseded by $SQITCH_PASSWORD and the target URI password.</dd> 
<dt>&quot;PGHOST&quot;</dt> 
<dd>The PostgreSQL server host to connect to. Superseded by the target URI host name.</dd> 
<dt>&quot;PGPORT&quot;</dt> 
<dd>The PostgreSQL server port to connect to. Superseded by the target URI port.</dd> 
<dt>&quot;PGDATABASE&quot;</dt> 
<dd>The name of the database to connect to. Superseded by the target URI database name.</dd>
</dl>
<p><i>SQLite</i></p>
<p>SQLite provides no environment variable support.</p>
<p><i>MySQL</i></p>
<p>Sqitch recognizes and takes advantage of the following MySQL environment variables &lt;https://dev.mysql.com/doc/refman/5.7/en/environment-variables.html&gt;:</p>
<dl> 
<dt>&quot;MYSQL_PWD&quot;</dt> 
<dd>The password to use to connect to the server. Superseded by $SQITCH_PASSWORD and the target URI password.</dd> 
<dt>&quot;MYSQL_HOST&quot;</dt> 
<dd>The MySQL server host to connect to. Superseded by the target URI host name.</dd> 
<dt>&quot;MYSQL_TCP_PORT&quot;</dt> 
<dd>The MySQL server port to connect to. Superseded by the target URI port.</dd>
</dl>
<p><i>Oracle</i></p>
<p>Sqitch's Oracle engine supports a few environment variables:</p>
<dl> 
<dt>&quot;ORACLE_HOME&quot;</dt> 
<dd>Required to point to the Oracle home directory, and contain both the SQL*Plus client and the shared libraries with which the Perl Oracle driver was compiled.</dd> 
<dt>&quot;TNS_ADMIN&quot;</dt> 
<dd>The directory in which the Oracle networking interface will find its configuration files, notably <i>tnsnames.ora</i>. Defaults to &quot;$ORACLE HOME/network/admin&quot; if not set.</dd> 
<dt>&quot;TWO_TASK&quot;</dt> 
<dd>The name of the Oracle database to connect to. Superseded by the target URI.</dd> 
<dt>&quot;LOCAL&quot;</dt> 
<dd>The name of the Oracle database to connect to. Windows only. Superseded by the target URI.</dd> 
<dt>&quot;ORACLE_SID&quot;</dt> 
<dd>The System Identifier (SID) representing the Oracle database to connect to. Superseded by the target URI, &quot;TWO_TASK&quot; and &quot;LOCAL&quot; on Windows.</dd>
</dl>
<p>In addition, the Oracle engine in Sqitch explicitly overrides the &quot;NLS_LANG&quot; and &quot;SQLPATH&quot; environment variables. The former is set to &quot;AMERICAN_AMERICA.AL32UTF8&quot; to ensure that all database connections use the UTF-8 encoding. The latter is set to an empty string, to prevent SQL*Plus executing SQL scripts unexpectedly.</p>
<p><i>Firebird</i></p>
<p>The Sqitch Firebird engine supports the following environment variables:</p>
<dl> 
<dt>&quot;ISC_USER&quot;</dt> 
<dd>The username to use to connect to Firebird. Superseded by $SQITCH_USERNAME and the target URI username.</dd> 
<dt>&quot;ISC_PASSWORD&quot;</dt> 
<dd>The password to use to connect to Firebird. Superseded by $SQITCH_PASSWORD and the target URI password.</dd>
</dl>
<p><i>Vertica</i></p>
<p>Sqitch provides explicit support for the following Vertica environment variables &lt;https://www.vertica.com/docs/8.1.x/HTML/index.htm#Authoring/ConnectingToVertica/vsql/vsqlEnvironmentVariables.htm&gt;:</p>
<dl> 
<dt>&quot;VSQL_USER&quot;</dt> 
<dd>The username to use to connect to the server. Superseded by $SQITCH_USERNAME and the target URI username.</dd> 
<dt>&quot;VSQL_PASSWORD&quot;</dt> 
<dd>The password to use to connect to the server. Superseded by $SQITCH_PASSWORD and the target URI password.</dd> 
<dt>&quot;VSQL_HOST&quot;</dt> 
<dd>The Vertica server host to connect to. Superseded by the target URI host name.</dd> 
<dt>&quot;VSQL_PORT&quot;</dt> 
<dd>The Vertica server port to connect to. Superseded by the target URI port.</dd> 
<dt>&quot;VSQL_DATABASE&quot;</dt> 
<dd>The name of the database to connect to. Superseded by the target URI database name.</dd>
</dl>
<p><i>Exasol</i></p>
<p>The Sqitch Exasol engine supports no special environment variables. It does, however, override THE &quot;SQLPATH&quot; environment variable, to prevent EXAplus executing SQL scripts unexpectedly.</p>
<p><i>Snowflake</i></p>
<p>Sqitch provides explicit support for the following Snowflake environment variables &lt;https://docs.snowflake.com/en/user-guide/snowsql-start.html#connection-syntax&gt;:</p>
<dl> 
<dt>&quot;SNOWSQL_ACCOUNT&quot;</dt> 
<dd>The name assigned to the snowflake account. Superseded by the target URI host name.</dd> 
<dt>&quot;SNOWSQL_USER&quot;</dt> 
<dd>The username to use to connect to the server. Superseded by $SQITCH_USERNAME and the target URI username.</dd> 
<dt>&quot;SNOWSQL_PWD&quot;</dt> 
<dd>The password to use to connect to the server. Superseded by $SQITCH_PASSWORD and the target URI password.</dd> 
<dt>&quot;SNOWSQL_PRIVATE_KEY_PASSPHRASE&quot;</dt> 
<dd>The passphrase for the private key file when using key pair authentication. See sqitch-authentication for details.</dd> 
<dt>&quot;SNOWSQL_ROLE&quot;</dt> 
<dd>The role to use when connecting to the server. Superseded by the target URI database &quot;role&quot; query parameter.</dd> 
<dt>&quot;SNOWSQL_DATABASE&quot;</dt> 
<dd>The name of the database to connect to. Superseded by the target URI database name.</dd> 
<dt>&quot;SNOWSQL_WAREHOUSE&quot;</dt> 
<dd>The warehouse to use. Superseded by the target URI database &quot;warehouse&quot; query parameter.</dd> 
<dt>&quot;SNOWSQL_HOST&quot;</dt> 
<dd>The Snowflake server host to connect to. Superseded by the target URI host name. Deprecated by Snowflake.</dd> 
<dt>&quot;SNOWSQL_REGION&quot;</dt> 
<dd>The Snowflake region. Superseded by the target URI host name. Deprecated by Snowflake.</dd>
</dl>
<p><i>ClickHouse</i></p>
<p>The Sqitch ClickHouse engine supports the following environment variables:</p>
<dl> 
<dt>&quot;CLICKHOUSE_USER&quot;</dt> 
<dd>The username to use to connect to ClickHouse. Superseded by $SQITCH_USERNAME and the target URI username.</dd> 
<dt>&quot;CLICKHOUSE_PASSWORD&quot;</dt> 
<dd>The password to use to connect to ClickHouse. Superseded by $SQITCH_PASSWORD and the target URI password.</dd> 
<dt>&quot;CLICKHOUSE_HOST&quot;</dt> 
<dd>The ClickHouse server host to connect to. Superseded by the target URI host name.</dd>
</dl> <h2>See Also</h2>
<ul> <li>sqitch-configuration</li> <li>sqitch-config</li> <li>sqitch-authentication</li>
</ul> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
