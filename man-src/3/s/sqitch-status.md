---
title: "sqitch-status(3)"
name: "sqitch-status"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-status/"
description: "sqitch-status – Show the current deployment status of a database"
---

<p>sqitch-status - Show the current deployment status of a database</p> <h2>Synopsis</h2>
<pre><code>  sqitch status [options] [&lt;database&gt;]</code></pre><h2>Description</h2>
<p>Displays information about the current deployment status of a database. The most recently deployed change information is displayed, as well as any related tags. If there are undeployed changes in the plan, they will be listed. Otherwise, a message will indicate that the database is up-to-date.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--project&quot;</dt> 
<dd>Project for which to retrieve the status. Defaults to the status of the current project, if a plan can be found.</dd> 
<dt>&quot;--show-changes&quot;</dt> 
<dd>Also display a list of deployed changes.</dd> 
<dt>&quot;--show-tags&quot;</dt> 
<dd>Also display a list of applied tags.</dd> 
<dt>&quot;--date-format&quot;</dt> 
 
<dt>&quot;--date&quot;</dt> 
<dd>Format to use for timestamps. Defaults to &quot;iso&quot;. Allowed values:</dd>
</dl> <dl> 
<dt>&quot;iso&quot;</dt> 
 
<dt>&quot;iso8601&quot;</dt> 
<dd>Shows timestamps in ISO-8601 format.</dd> 
<dt>&quot;rfc&quot;</dt> 
 
<dt>&quot;rfc2822&quot;</dt> 
<dd>Show timestamps in RFC-2822 format.</dd> 
<dt>&quot;full&quot;</dt> 
 
<dt>&quot;long&quot;</dt> 
 
<dt>&quot;medium&quot;</dt> 
 
<dt>&quot;short&quot;</dt> 
<dd>Show timestamps in the specified format length, using the system locale's &quot;LC_TIME&quot; category.</dd> 
<dt>&quot;raw&quot;</dt> 
<dd>Show timestamps in raw format, which is strict ISO-8601 in the UTC time zone.</dd> 
<dt>&quot;strftime:$string&quot;</dt> 
<dd>Show timestamps using an arbitrary &quot;strftime&quot; pattern. See &quot;strftime Paterns&quot; in DateTime for comprehensive documentation of supported patterns.</dd> 
<dt>&quot;cldr:$string&quot;</dt> 
<dd>Show timestamps using an arbitrary &quot;cldr&quot; pattern. See &quot;CLDR Paterns&quot; in DateTime for comprehensive documentation of supported patterns.</dd>
</dl> 
<dl> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch status --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch status --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch status --db-name widgets
  sqitch status -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch status --db-username root
  sqitch status --db-user postgres
  sqitch status -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch status --db-host db.example.com
  sqitch status -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch status --db-port 7654
  sqitch status -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd> 
<dt>&quot;--plan-file&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd> <pre>  sqitch status --plan-file my.plan
    </pre> <p>Path to the deployment plan file. Overrides target, engine, and core configuration values. Defaults to <i>$top_dir</i><i>/sqitch.plan</i>.</p> </dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;status.show_changes&quot;</dt> 
<dd>Boolean value indicates whether or not to display changes in the output. Defaults to false.</dd> 
<dt>&quot;status.show_tags&quot;</dt> 
<dd>Boolean value indicates whether or not to display tags in the output. Defaults to false.</dd> 
<dt>&quot;status.date_format&quot;</dt> 
<dd>Format to use for timestamps. Supports the same values as the &quot;--date-format&quot; option.</dd>
</dl> <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
