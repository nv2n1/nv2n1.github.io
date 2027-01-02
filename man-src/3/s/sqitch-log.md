---
title: "sqitch-log(3)"
name: "sqitch-log"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-log/"
description: "sqitch-log – Show Sqitch change deployment logs"
---

<p>sqitch-log - Show Sqitch change deployment logs</p> <h2>Synopsis</h2>
<pre><code>  sqitch log [options] [&lt;database&gt;]</code></pre><h2>Description</h2>
<p>Sqitch keeps a record of the deployment, failed deployment, or reversion of all changes in a target database. Even after a change has been reverted, a log of its earlier deployment is retained. The &quot;log&quot; command is your key to accessing it. You can simply list all the events, search for events matching regular expressions, and limit the results.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database to which to connect, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database to which to connect. This option can be either a URI or the name of a target in the configuration.</dd> 
<dt>&quot;--event&quot;</dt> 
<dd>Filter by event type. May be specified more than once. Allowed values are:</dd>
</dl> <ul> <li>&quot;deploy&quot;</li> <li>&quot;revert&quot;</li> <li>&quot;fail&quot;</li>
</ul> 
<dl> 
<dt>&quot;--change-pattern&quot;</dt> 
 
<dt>&quot;--change&quot;</dt> 
<dd>A regular expression to match against change names.</dd> 
<dt>&quot;--project-pattern&quot;</dt> 
 
<dt>&quot;--project&quot;</dt> 
<dd>A regular expression to match against project names.</dd> 
<dt>&quot;--committer-pattern&quot;</dt> 
 
<dt>&quot;--committer&quot;</dt> 
<dd>A regular expression to match against committer names.</dd> 
<dt>&quot;--format&quot;</dt> 
 
<dt>&quot;-f&quot;</dt> 
<dd>The format to use. May be one of:</dd>
</dl> <dl> 
<dt>&quot;full&quot;</dt> 
 
<dt>&quot;long&quot;</dt> 
 
<dt>&quot;medium&quot;</dt> 
 
<dt>&quot;short&quot;</dt> 
 
<dt>&quot;oneline&quot;</dt> 
 
<dt>&quot;raw&quot;</dt> 
 
<dt>&quot;format:&lt;string&gt;&quot;</dt> 

</dl> <p>See &quot;Formats&quot; for details on each format. Defaults to &quot;medium&quot;.</p> <dl> 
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
<dt>&quot;cldr:$pattern&quot;</dt> 
<dd>Show timestamps using an arbitrary &quot;cldr&quot; pattern. See &quot;CLDR Paterns&quot; in DateTime for comprehensive documentation of supported patterns.</dd>
</dl> 
<dl> 
<dt>&quot;--max-count&quot;</dt> 
 
<dt>&quot;-n&quot;</dt> 
<dd>Limit the number of events to output.</dd> 
<dt>&quot;--skip&quot;</dt> 
<dd>Skip the specified number events before starting to show the event output.</dd> 
<dt>&quot;--reverse&quot;</dt> 
<dd>Output the events in reverse order.</dd> 
<dt>&quot;--no-reverse&quot;</dt> 
<dd>Do not output the events in reverse order.</dd> 
<dt>&quot;--headers&quot;</dt> 
<dd>Output headers describing target. Enabled by default.</dd> 
<dt>&quot;--no-headers&quot;</dt> 
<dd>Do not output headers describing target.</dd> 
<dt>&quot;--color&quot;</dt> 
<dd>Show colored output. The value may be one of:</dd>
</dl> <dl> 
<dt>&quot;auto&quot; (the default)</dt> 
 
<dt>&quot;always&quot;</dt> 
 
<dt>&quot;never&quot;</dt> 

</dl> 
<dl> 
<dt>&quot;--no-color&quot;</dt> 
<dd>Turn off colored output. It is the same as &quot;--color never&quot;.</dd> 
<dt>&quot;--abbrev&quot;</dt> 
<dd>Instead of showing the full 40-byte hexadecimal change ID, show only a partial prefix the specified number of characters long.</dd> 
<dt>&quot;--oneline&quot;</dt> 
<dd>Shorthand for &quot;--format oneline --abbrev 6&quot;.</dd> 
<dt>&quot;--registry&quot;</dt> 
<dd> <pre>  sqitch log --registry registry
    </pre> <p>The name of the Sqitch registry schema or database in which sqitch stores its own data.</p> </dd> 
<dt>&quot;--db-client&quot;</dt> 
 
<dt>&quot;--client&quot;</dt> 
<dd> <pre>  sqitch log --client /usr/local/pgsql/bin/psql
    </pre> <p>Path to the command-line client for the database engine. Defaults to a client in the current path named appropriately for the database engine.</p> </dd> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--db-name&quot;</dt> 
<dd> <pre>  sqitch log --db-name widgets
  sqitch log -d bricolage
    </pre> <p>Name of the database. In general, targets and URIs are preferred, but this option can be used to override the database name in a target.</p> </dd> 
<dt>&quot;-u&quot;</dt> 
 
<dt>&quot;--db-user&quot;</dt> 
 
<dt>&quot;--db-username&quot;</dt> 
<dd> <pre>  sqitch log --db-username root
  sqitch log --db-user postgres
  sqitch log -u Mom
    </pre> <p>User name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the user name in a target.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--db-host&quot;</dt> 
<dd> <pre>  sqitch log --db-host db.example.com
  sqitch log -h appdb.example.net
    </pre> <p>Host name to use when connecting to the database. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the host name in a target.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--db-port&quot;</dt> 
<dd> <pre>  sqitch log --db-port 7654
  sqitch log -p 5431
    </pre> <p>Port number to connect to. Does not apply to all engines. In general, targets and URIs are preferred, but this option can be used to override the port in a target.</p> </dd>
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;log.format&quot;</dt> 
<dd>Output format to use. Supports the same values as &quot;--format&quot;.</dd> 
<dt>&quot;log.date_format&quot;</dt> 
<dd>Format to use for timestamps. Supports the same values as the &quot;--date-format&quot; option.</dd> 
<dt>&quot;log.color&quot;</dt> 
<dd>Output colors. Supports the same values as the &quot;--color&quot; option.</dd>
</dl> <h2>Formats</h2>
<p>There are several built-in formats, and you can emit data in a custom format &quot;format:&lt;string&gt;&quot; format. Here are the details of the built-in formats:</p>
<dl> 
<dt>&quot;oneline&quot;</dt> 
<dd> <pre>  &lt;change id&gt; &lt;event type&gt; &lt;project name&gt;:&lt;change name&gt; &lt;title line&gt;
    </pre> <p>This is designed to be as compact as possible.</p> </dd> 
<dt>&quot;short&quot;</dt> 
<dd> <pre>  &lt;event type&gt; &lt;change id&gt;
  Name:      &lt;change name&gt;
  Committer: &lt;committer&gt;
  &lt;title line&gt;
    </pre> </dd> 
<dt>&quot;medium&quot;</dt> 
<dd> <pre>  &lt;event type&gt; &lt;change id&gt;
  Name:      &lt;change name&gt;
  Committer: &lt;committer&gt;
  Date:      &lt;commit date&gt;
  &lt;full change note&gt;
    </pre> </dd> 
<dt>&quot;long&quot;</dt> 
<dd> <pre>  &lt;event type&gt; &lt;change id&gt; &lt;tags&gt;
  Name:      &lt;change name&gt;
  Project:   &lt;change name&gt;
  Planner:   &lt;planner&gt;
  Committer: &lt;committer&gt;
  &lt;full change note&gt;
    </pre> </dd> 
<dt>&quot;full&quot;</dt> 
<dd> <pre>  &lt;event type&gt; &lt;change id&gt; &lt;tags&gt;
  Event:     &lt;event type&gt;
  Name:      &lt;change name&gt;
  Project:   &lt;change name&gt;
  Requires:  &lt;required changes&gt;
  Conflicts: &lt;conflicting changes&gt;
  Planner:   &lt;planner&gt;
  Planned:   &lt;plan date&gt;
  Committer: &lt;committer&gt;
  Committed: &lt;commit date&gt;
  &lt;full change note&gt;
    </pre> </dd> 
<dt>&quot;raw&quot;</dt> 
<dd> <pre>  &lt;event type&gt; &lt;change id&gt; &lt;tags&gt;
  name      &lt;change name&gt;
  project   &lt;project name&gt;
  requires  &lt;required changes&gt;
  conflicts &lt;conflicting changes&gt;
  planner   &lt;planner&gt;
  planned   &lt;raw plan date&gt;
  committer &lt;committer&gt;
  committed &lt;raw commit date&gt;
  &lt;full change note&gt;
    </pre> <p>Suitable for parsing: the change ID is displayed in full, without regard to the value of &quot;--abbrev&quot;; dates are formatted raw (strict ISO-8601 format in the UTC time zone); and all labels are lowercased and unlocalized.</p> </dd> 
<dt>&quot;format:&lt;string&gt;&quot;</dt> 
<dd>The &quot;format:&lt;string&gt;&quot; format allows you to specify which information you want to show. It works a little bit like &quot;printf&quot; format and a little like Git log format. For example, this format:  <pre>  format:The committer of %h was %{name}c%vThe title was &gt;&gt;%s&lt;&lt;%v
    </pre> <p>Would show something like this:</p>  <pre>  The committer of f26a3s was Tom Lane
  The title was &gt;&gt;We really need to get this right.&lt;&lt;
    </pre> <p>The placeholders are:</p> </dd>
</dl> <ul> <li>%H: Event change ID</li> <li>%h: Event change ID (respects &quot;--abbrev&quot;)</li> <li>%n: Event change name</li> <li>%o: Event change project name</li> <li>&quot;%($len)h&quot;: abbreviated change of length $len</li> <li>%e: Event type (deploy, revert, fail)</li> <li>%l: Localized lowercase event type label</li> <li>%L: Localized title case event type label</li> <li>%c: Event committer name and email address</li> <li>&quot;%{name}c&quot;: Event committer name</li> <li>&quot;%{email}c&quot;: Event committer email address</li> <li>&quot;%{date}c&quot;: commit date (respects &quot;--date-format&quot;)</li> <li>&quot;%{date:rfc}c&quot;: commit date, RFC2822 format</li> <li>&quot;%{date:iso}c&quot;: commit date, ISO-8601 format</li> <li>&quot;%{date:full}c&quot;: commit date, full format</li> <li>&quot;%{date:long}c&quot;: commit date, long format</li> <li>&quot;%{date:medium}c&quot;: commit date, medium format</li> <li>&quot;%{date:short}c&quot;: commit date, short format</li> <li>&quot;%{date:cldr:$pattern}c&quot;: commit date, formatted with custom CLDR pattern</li> <li>&quot;%{date:strftime:$pattern}c&quot;: commit date, formatted with custom strftime pattern</li> <li>%c: Change planner name and email address</li> <li>&quot;%{name}p&quot;: Change planner name</li> <li>&quot;%{email}p&quot;: Change planner email address</li> <li>&quot;%{date}p&quot;: plan date (respects &quot;--date-format&quot;)</li> <li>&quot;%{date:rfc}p&quot;: plan date, RFC2822 format</li> <li>&quot;%{date:iso}p&quot;: plan date, ISO-8601 format</li> <li>&quot;%{date:full}p&quot;: plan date, full format</li> <li>&quot;%{date:long}p&quot;: plan date, long format</li> <li>&quot;%{date:medium}p&quot;: plan date, medium format</li> <li>&quot;%{date:short}p&quot;: plan date, short format</li> <li>&quot;%{date:cldr:$pattern}p&quot;: plan date, formatted with custom CLDR pattern</li> <li>&quot;%{date:strftime:$pattern}p&quot;: plan date, formatted with custom strftime pattern</li> <li>%t: Comma-delimited list of tags</li> <li>&quot;%{$sep}t&quot;: list of tags delimited by $sep</li> <li>%T: Parenthesized list of comma-delimited tags</li> <li>&quot;%{$sep}T&quot;: Parenthesized list of tags delimited by $sep</li> <li>%s: Subject (a.k.a. title line)</li> <li>%r: Comma-delimited list of required changes</li> <li>&quot;%{$sep}r&quot;: list of required changes delimited by $sep</li> <li>%R: Localized label and list of comma-delimited required changes</li> <li>&quot;%{$sep}R&quot;: Localized label and list of required changes delimited by $sep</li> <li>%x: Comma-delimited list of conflicting changes</li> <li>&quot;%{$sep}x&quot;: list of conflicting changes delimited by $sep</li> <li>%X: Localized label and list of comma-delimited conflicting changes</li> <li>&quot;%{$sep}X&quot;: Localized label and list of conflicting changes delimited by $sep</li> <li>%b: Body</li> <li>%B: Raw body (unwrapped subject and body)</li> <li>&quot;%{$prefix}&quot;B: Raw body with $prefix prefixed to every line</li> <li>&quot;%{event}_&quot; Localized label for &quot;event&quot;</li> <li>&quot;%{change}_&quot; Localized label for &quot;change&quot;</li> <li>&quot;%{committer}_&quot; Localized label for &quot;committer&quot;</li> <li>&quot;%{planner}_&quot; Localized label for &quot;planner&quot;</li> <li>&quot;%{by}_&quot; Localized label for &quot;by&quot;</li> <li>&quot;%{date}_&quot; Localized label for &quot;date&quot;</li> <li>&quot;%{committed}_&quot; Localized label for &quot;committed&quot;</li> <li>&quot;%{planned}_&quot; Localized label for &quot;planned&quot;</li> <li>&quot;%{name}_&quot; Localized label for &quot;name&quot;</li> <li>&quot;%{project}_&quot; Localized label for &quot;project&quot;</li> <li>&quot;%{email}_&quot; Localized label for &quot;email&quot;</li> <li>&quot;%{requires}_&quot; Localized label for &quot;requires&quot;</li> <li>&quot;%{conflicts}_&quot; Localized label for &quot;conflicts&quot;</li> <li>%v vertical space (newline)</li> <li>&quot;%{$color}C&quot;: An ANSI color: black, red, green, yellow, reset, etc.</li> <li>&quot;%{:event}C&quot;: An ANSI color based on event type (green deploy, blue revert, red fail)</li> <li>&quot;%{$attribute}a&quot;: The raw attribute name and value, if it exists and has a value</li>
</ul>  <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
