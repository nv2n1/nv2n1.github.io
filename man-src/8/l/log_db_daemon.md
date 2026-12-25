---
title: "log_db_daemon(8)"
name: "log_db_daemon"
section: "8"
letter: "l"
url: "/docs/linux/man/8-log_db_daemon/"
description: "log_db_daemon – Database logging daemon for Squid"
---

<p>log_db_daemon – Database logging daemon for Squid</p>
<p>Version 0.5.</p> <h2>SYNOPSIS</h2>
<pre><code>log_db_daemon DSN [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program writes Squid access.log entries to a database. Presently only accepts the <b>squid</b> native log format.</p>
<p>The script has been developed and tested in the following environment:</p>
<dl> 
<dt>squid-2.7 Squid-3.2</dt> 
 
<dt>mysql 5.0.26 and 5.1</dt> 
 
<dt>perl 5.8.8</dt> 
 
<dt>OpenSUSE 10.2</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>DSN</b></dt> 
<dd>Database DSN encoded as a path. This is sent as the access_log file path. <p>Sample configuration: <br/> access_log daemon:/host/database/table/username/password squid</p>  <pre>  to leave a parameter unspecified use a double slash:
  access_log daemon://database/table/username/password squid
    </pre> <p>Default &quot;DBI:mysql:database=squid&quot;</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>Write debug info to stderr.</dd>
</dl> <h2>CONFIGURATION</h2> <h3>Squid configuration</h3>
<p><i>access_log directive</i></p>
<p>The path to the access log file is used to provide the database connection parameters.</p>

<pre>  access_log daemon:/mysql_host:port/database/table/username/password squid
</pre>
<p>The 'daemon' prefix is mandatory and tells squid that the <b>logfile_daemon</b> helper is to be used instead of the normal file logging.</p>
<p>The last parameter tells squid which log format to use when writing lines to the log daemon. Presently <b>squid</b> format is supported.</p>
<dl> 
<dt>mysql_host:port</dt> 
<dd>Host where the mysql server is running. If left empty, 'localhost' is assumed.</dd> 
<dt>database</dt> 
<dd>Name of the database to connect to. If left empty, 'squid_log' is assumed.</dd> 
<dt>table</dt> 
<dd>Name of the database table where log lines are stored. If left empty, 'access_log' is assumed.</dd> 
<dt>username</dt> 
<dd>Username to use when connecting to the database. If left empty, 'squid' is assumed.</dd> 
<dt>password</dt> 
<dd>Password to use when connecting to the database. If left empty, no password is used.</dd>
</dl>
<p>To leave all fields to their default values, you can use a single slash:</p>

<pre>  access_log daemon:/ squid
</pre>
<p>To specify only the database password, which by default is empty, you must leave unspecified all the other parameters by using null strings:</p>

<pre>  access_log daemon://///password squid
</pre>
<p><i>logfile_daemon directive</i></p>
<p>This is the current way of telling squid where the logfile daemon resides.</p>

<pre>  logfile_daemon /path/to/squid/libexec/logfile-daemon_mysql.pl
</pre>
<p>The script must be copied to the location specified in the directive.</p> <h3>Database configuration</h3>
<p>Let's call the database 'squid_log' and the log table 'access_log'. The username and password for the db connection will be both 'squid'.</p>
<p><i>Database</i></p>
<p>Create the database:</p>

<pre>  CREATE DATABASE squid_log;
</pre>
<p><i>User</i></p>
<p>Create the user:</p>

<pre>  GRANT INSERT,SELECT,CREATE ON squid_log.* TO 'squid'@'localhost' IDENTIFIED BY 'squid';
  FLUSH PRIVILEGES;
</pre>
<p>Note that only CREATE, INSERT and SELECT privileges are granted to the 'squid' user. This ensures that the logfile daemon script cannot change or modify the log entries.</p>
<p><i>Table</i></p>
<p>The Daemon will attempt to initialize this table if none exists when it starts.</p>
<p>The table created should look like:</p>

<pre>  CREATE TABLE access_log (
    id                   INTEGER NOT NULL AUTO_INCREMENT PRIMARY KEY,
    time_since_epoch     DECIMAL(15,3),
    time_response        INTEGER,
    ip_client            CHAR(15),
    ip_server            CHAR(15),
    http_status_code     VARCHAR(10),
    http_reply_size      INTEGER,
    http_method          VARCHAR(20),
    http_url             TEXT,
    http_username        VARCHAR(20),
    http_mime_type       VARCHAR(50),
    squid_hier_status    VARCHAR(20),
    squid_request_status VARCHAR(20)
  );
</pre> <h2>DATA EXTRACTION</h2> <h3>Sample queries.</h3>
<dl> 
<dt>Clients accessing the cache</dt> 
<dd> <pre>  SELECT DISTINCT ip_client FROM access_log;
    </pre> </dd> 
<dt>Number of request per day</dt> 
<dd> <pre>  SELECT
    DATE(FROM_UNIXTIME(time_since_epoch)) AS date_day,
    COUNT(*) AS num_of_requests
  FROM access_log
  GROUP BY 1
  ORDER BY 1;
    </pre> </dd> 
<dt>Request status count</dt> 
<dd>To obtain the raw count of each request status:  <pre>  SELECT squid_request_status, COUNT(*) AS n
  FROM access_log
  GROUP BY squid_request_status
  ORDER BY 2 DESC;
    </pre> <p>To calculate the percentage of each request status:</p>  <pre>  SELECT
    squid_request_status,
    (COUNT(*)/(SELECT COUNT(*) FROM access_log)*100) AS percentage
  FROM access_log
  GROUP BY squid_request_status
  ORDER BY 2 DESC;
    </pre> <p>To distinguish only between HITs and MISSes:</p>  <pre>  SELECT
    'hits',
    (SELECT COUNT(*)
    FROM access_log
    WHERE squid_request_status LIKE '%HIT%')
    /
    (SELECT COUNT(*) FROM access_log)*100
    AS percentage
  UNION
  SELECT
    'misses',
    (SELECT COUNT(*)
    FROM access_log
    WHERE squid_request_status LIKE '%MISS%')
    /
    (SELECT COUNT(*) FROM access_log)*100
    AS percentage;
    </pre> </dd> 
<dt>Response time ranges</dt> 
<dd> <pre>  SELECT
    '0..500',
    COUNT(*)/(SELECT COUNT(*) FROM access_log)*100 AS percentage
  FROM access_log
  WHERE time_response &gt;= 0 AND time_response &lt; 500
  UNION
  SELECT
    '500..1000',
    COUNT(*)/(SELECT COUNT(*) FROM access_log)*100 AS percentage
  FROM access_log
  WHERE time_response &gt;= 500 AND time_response &lt; 1000
  UNION
  SELECT
    '1000..2000',
    COUNT(*)/(SELECT COUNT(*) FROM access_log)*100 AS percentage
  FROM access_log
  WHERE time_response &gt;= 1000 AND time_response &lt; 2000
  UNION
  SELECT
    '&gt;= 2000',
    COUNT(*)/(SELECT COUNT(*) FROM access_log)*100 AS percentage
  FROM access_log
  WHERE time_response &gt;= 2000;
    </pre> </dd> 
<dt>Traffic by mime type</dt> 
<dd> <pre>  SELECT
    http_mime_type,
    SUM(http_reply_size) as total_bytes
  FROM access_log
  GROUP BY http_mime_type
  ORDER BY 2 DESC;
    </pre> </dd> 
<dt>Traffic by client</dt> 
<dd> <pre>  SELECT
    ip_client,
    SUM(http_reply_size) AS total_bytes
  FROM access_log
  GROUP BY 1
  ORDER BY 2 DESC;
    </pre> </dd>
</dl> <h2>KNOWN ISSUES</h2> <h3>Speed issues</h3>
<p>The MyISAM storage engine is known to be faster than the InnoDB one, so although it doesn't support transactions and referential integrity, it might be more appropriate in this scenario. You might want to append &quot;ENGINE=MYISAM&quot; at the end of the table creation code in the above SQL script.</p>
<p>Indexes should be created according to the queries that are more frequently run. The DDL script only creates an implicit index for the primary key column.</p> <h3>Table cleanup</h3>
<p>This script currently implements only the &quot;L&quot; (i.e. &quot;append a line to the log&quot;) command, therefore the log lines are never purged from the table. This approach has an obvious scalability problem.</p>
<p>One solution would be to implement e.g. the &quot;rotate log&quot; command in a way that would calculate some summary values, put them in a &quot;summary table&quot; and then delete the lines used to calculate those values.</p>
<p>Similar cleanup code could be implemented in an external script and run periodically independently from squid log commands.</p> <h3>Testing</h3>
<p>This script has only been tested in low-volume scenarios (single client, less than 10 req/s). Tests in high volume environments could reveal performance bottlenecks and bugs.</p> <h2>AUTHOR</h2>
<p>This program was written by <i>Marcello Romani &lt;marcello.romani@libero.it</i>&gt; , <i>Amos Jeffries &lt;amosjeffries@squid-cache.org</i>&gt;</p> <h2>COPYRIGHT</h2>
<pre> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors
 *
 * Squid software is distributed under GPLv2+ license and includes
 * contributions from numerous individuals and organizations.
 * Please see the COPYING and CONTRIBUTORS files for details.
</pre>
<p>Copyright (C) 2008 by Marcello Romani</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list &lt;squid-users@lists.squid-cache.org</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org</i>&gt;</p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list &lt;squid-dev@lists.squid-cache.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p>squid (8), GPL (7),</p>
<p>The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq</p>
<p>The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>
