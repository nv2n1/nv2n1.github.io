---

title: "zone2sql(1)"
name: "zone2sql"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zone2sql/"
description: "zone2sql – convert BIND zones to SQL"
---

<p>zone2sql – convert BIND zones to SQL</p> <h2>SYNOPSIS</h2>
<pre><code>zone2sql {--named-conf=PATH,--zone-file=PATH [--zone-name=NAME]} [Options]</code></pre><h2>DESCRIPTION</h2>
<p><b>zone2sql</b> parses BIND named.conf files and zonefiles and outputs SQL on standard output, which can then be fed to your database.</p>
<p><b>zone2sql</b> understands the BIND master file extension <b>$GENERATE</b> and will also honour <b>$ORIGIN</b> and <b>$TTL</b>.</p>
<p>For backends supporting secondary operation there is also an option to keep secondary zones as secondaries, and not convert them to native operation.</p>
<p><b>zone2sql</b> can generate SQL for the Generic MySQL, Generic PostgreSQL, Generic SQLite3 backend.</p>  <h2>INPUT OPTIONS</h2> <dl> 
<dt><b>--named-conf<b>=</b></b><i><b>&lt;PATH&gt;</b></i></dt> 
<dd>Read <i>PATH</i> to get the BIND configuration</dd> 
<dt><b>--zone<b>=</b></b><i><b>&lt;PATH&gt;</b></i></dt> 
<dd>Parse only the zone file at <i>PATH</i> Conflicts with <b>--named-conf</b> parameter.</dd> 
<dt><b>--zone-name<b>=</b></b><i><b>&lt;NAME&gt;</b></i></dt> 
<dd>When parsing a single zone without $ORIGIN statement, set <i>ZONE</i> as the zone name.</dd>
</dl><h2>BACKENDS</h2> <dl> 
<dt><b>--gmysql</b></dt> 
<dd>Output in format suitable for the default configuration of the Generic MySQL backend.</dd> 
<dt><b>--gpgsql</b></dt> 
<dd>Output in format suitable for the default configuration of the Generic PostgreSQL backend.</dd> 
<dt><b>--gsqlite</b></dt> 
<dd>Output in format suitable for the default configuration of the Generic SQLite3 backend.</dd>
</dl><h2>OUTPUT OPTIONS</h2> <dl> 
<dt><b>--json-comments</b></dt> 
<dd>Parse JSON in zonefile comments to set the 'disabled' and 'comment' fields in the database. See <i>JSON COMMENTS</i> for more information.</dd> 
<dt><b>--transactions</b></dt> 
<dd>If the target SQL backend supports transactions, wrap every domain into a transaction for integrity and possibly higher speed.</dd>
</dl><h2>OTHER OPTIONS</h2> <dl> 
<dt><b>--delete-matching-domains</b></dt> 
<dd>Adds a delete statement to the sql output to allow re-importing zones. Mostly only useful during testing. Since this will only delete the domain, but not its records, you should have the optional foreign key relationship enabled in your schema in order to avoid leaving dangling records.</dd> 
<dt><b>--filter-duplicate-soa</b></dt> 
<dd>If there's more than one SOA record in the zone (possibly because it was AXFR'd), ignore it. If this option is not set, all SOA records in the zone are emitted.</dd> 
<dt><b>--help</b></dt> 
<dd>List all options</dd> 
<dt><b>--on-error-resume-next</b></dt> 
<dd>Ignore missing zone files during parsing. Dangerous.</dd> 
<dt><b>--secondary</b></dt> 
<dd>Maintain secondary status of zones listed in named.conf as being slaves. The default behaviour is to convert all zones to native operation.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Be verbose during conversion.</dd>
</dl><h2>JSON COMMENTS</h2>
<p>The Generic SQL backends have the 'comment' and 'disabled' fields in the 'records' table. The 'comment' field contains a comment for this record (if any) and the 'disabled' field tells PowerDNS if the record can be served to clients.</p>
<p>When a zonefile contains a comment like <b>; json={&quot;comment&quot;: &quot;Something&quot;, &quot;disabled&quot;: true}</b> and <b>--json-comments</b> is provided, the 'comment' field will contain &quot;Something&quot; and the 'disabled' field will be set to the database's native true value.</p>
<p>WARNING: Using JSON comments to disable records means that the zone in PowerDNS is different from the one served by BIND, as BIND does not handle the disabled status in the comment.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pdns_server/">pdns_server</a>(1)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
