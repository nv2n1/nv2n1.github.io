---
title: "sqitch-plan(3)"
name: "sqitch-plan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-plan/"
description: "sqitch-plan – Show planned database changes"
---

<p>sqitch-plan - Show planned database changes</p> <h2>Synopsis</h2>
<pre><code>  sqitch plan [options] [&lt;database&gt;]</code></pre><h2>Description</h2>
<p>The &quot;plan&quot; command displays information about planned changes for a database target. By default, it will show all the changes for the plan, but you can also search for changes matching regular expressions, and limit the results. Of course you could just &quot;cat&quot; your plan file, but this is more fun.</p>
<p>The &quot;&lt;database&gt;&quot; parameter specifies the database for which the plan should be read, and may also be specified as the &quot;--target&quot; option. It can be target name, a URI, an engine name, or plan file path.</p> <h2>Options</h2>
<dl> 
<dt>&quot;-t&quot;</dt> 
 
<dt>&quot;--target&quot;</dt> 
<dd>The target database, the plan for which should be read. This option should be the name of a target in the configuration.</dd> 
<dt>&quot;--event&quot;</dt> 
<dd>Filter by event type. May be specified more than once. Allowed values are:</dd>
</dl> <ul> <li>&quot;deploy&quot;</li> <li>&quot;revert&quot;</li>
</ul> 
<dl> 
<dt>&quot;--change-pattern&quot;</dt> 
 
<dt>&quot;--change&quot;</dt> 
<dd>A regular expression to match against change names.</dd> 
<dt>&quot;--planner-pattern&quot;</dt> 
 
<dt>&quot;--planner&quot;</dt> 
<dd>A regular expression to match against planner names.</dd> 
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
<dd>Limit the number of changes to output.</dd> 
<dt>&quot;--skip&quot;</dt> 
<dd>Skip the specified number changes before starting to show the output.</dd> 
<dt>&quot;--reverse&quot;</dt> 
<dd>Output the changes in reverse order.</dd> 
<dt>&quot;--no-reverse&quot;</dt> 
<dd>Do not output the changes in reverse order.</dd> 
<dt>&quot;--headers&quot;</dt> 
<dd>Output headers describing the project and plan file. Enabled by default.</dd> 
<dt>&quot;--no-headers&quot;</dt> 
<dd>Do not output headers describing the project and plan file.</dd> 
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
</dl> <h2>Configuration Variables</h2>
<dl> 
<dt>&quot;plan.format&quot;</dt> 
<dd>Output format to use. Supports the same values as &quot;--format&quot;.</dd> 
<dt>&quot;plan.date_format&quot;</dt> 
<dd>Format to use for timestamps. Supports the same values as the &quot;--date-format&quot; option.</dd> 
<dt>&quot;plan.color&quot;</dt> 
<dd>Output colors. Supports the same values as the &quot;--color&quot; option.</dd>
</dl> <h2>Formats</h2>
<p>There are several built-in formats, and you can emit data in a custom format &quot;format:&lt;string&gt;&quot; format. Here are the details of the built-in formats:</p>
<dl> 
<dt>&quot;oneline&quot;</dt> 
<dd> <pre>  &lt;change id&gt; &lt;event type&gt; &lt;change name&gt; &lt;title line&gt; &lt;tags&gt;
    </pre> <p>This is designed to be as compact as possible.</p> </dd> 
<dt>&quot;short&quot;</dt> 
<dd> <pre>  &lt;event type&gt; &lt;change id&gt;
  Name:      &lt;change name&gt;
  Planner:   &lt;planner&gt;
  &lt;title line&gt;
    </pre> </dd> 
<dt>&quot;medium&quot;</dt> 
<dd> <pre>  &lt;event type&gt; &lt;change id&gt;
  Name:      &lt;change name&gt;
  Planner:   &lt;planner&gt;
  Date:      &lt;commit date&gt;
  &lt;full change note&gt;
    </pre> </dd> 
<dt>&quot;long&quot;</dt> 
<dd> <pre>  &lt;event type&gt; &lt;change id&gt; &lt;tags&gt;
  Name:      &lt;change name&gt;
  Project:   &lt;change name&gt;
  Planner:   &lt;planner&gt;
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
  &lt;full change note&gt;
    </pre> <p>Suitable for parsing: the change ID is displayed in full, without regard to the value of &quot;--abbrev&quot;; dates are formatted raw (strict ISO-8601 format in the UTC time zone); and all labels are lowercased and unlocalized.</p> </dd> 
<dt>&quot;format:&lt;string&gt;&quot;</dt> 
<dd>The &quot;format:&lt;string&gt;&quot; format allows you to specify which information you want to show. It works a little bit like &quot;printf&quot; format and a little like Git plan format. For example, this format:  <pre>  format:The planner of %h was %{name}p%vThe title was &gt;&gt;%s&lt;&lt;%v
    </pre> <p>Would show something like this:</p>  <pre>  The planner of f26a3s was Tom Lane
  The title was &gt;&gt;We really need to get this right.&lt;&lt;
    </pre> <p>The placeholders are:</p> </dd>
</dl> <ul> <li>%H: Event change ID</li> <li>%h: Event change ID (respects &quot;--abbrev&quot;)</li> <li>%n: Event change name</li> <li>%o: Event change project name</li> <li>%F: Deploy file name</li> <li>&quot;%($len)h&quot;: abbreviated change of length $len</li> <li>%e: Event type (deploy, revert, fail)</li> <li>%l: Localized lowercase event type label</li> <li>%L: Localized title case event type label</li> <li>%c: Change planner name and email address</li> <li>&quot;%{name}p&quot;: Change planner name</li> <li>&quot;%{email}p&quot;: Change planner email address</li> <li>&quot;%{date}p&quot;: plan date (respects &quot;--date-format&quot;)</li> <li>&quot;%{date:rfc}p&quot;: plan date, RFC2822 format</li> <li>&quot;%{date:iso}p&quot;: plan date, ISO-8601 format</li> <li>&quot;%{date:full}p&quot;: plan date, full format</li> <li>&quot;%{date:long}p&quot;: plan date, long format</li> <li>&quot;%{date:medium}p&quot;: plan date, medium format</li> <li>&quot;%{date:short}p&quot;: plan date, short format</li> <li>&quot;%{date:cldr:$pattern}p&quot;: plan date, formatted with custom CLDR pattern</li> <li>&quot;%{date:strftime:$pattern}p&quot;: plan date, formatted with custom strftime pattern</li> <li>%t: Comma-delimited list of tags</li> <li>&quot;%{$sep}t&quot;: list of tags delimited by $sep</li> <li>%T: Parenthesized list of comma-delimited tags</li> <li>&quot;%{$sep}T&quot;: Parenthesized list of tags delimited by $sep</li> <li>%s: Subject (a.k.a. title line)</li> <li>%r: Comma-delimited list of required changes</li> <li>&quot;%{$sep}r&quot;: list of required changes delimited by $sep</li> <li>%R: Localized label and list of comma-delimited required changes</li> <li>&quot;%{$sep}R&quot;: Localized label and list of required changes delimited by $sep</li> <li>%x: Comma-delimited list of conflicting changes</li> <li>&quot;%{$sep}x&quot;: list of conflicting changes delimited by $sep</li> <li>%X: Localized label and list of comma-delimited conflicting changes</li> <li>&quot;%{$sep}X&quot;: Localized label and list of conflicting changes delimited by $sep</li> <li>%b: Body</li> <li>%B: Raw body (unwrapped subject and body)</li> <li>&quot;%{$prefix}&quot;B: Raw body with $prefix prefixed to every line</li> <li>&quot;%{event}_&quot; Localized label for &quot;event&quot;</li> <li>&quot;%{change}_&quot; Localized label for &quot;change&quot;</li> <li>&quot;%{planner}_&quot; Localized label for &quot;planner&quot;</li> <li>&quot;%{by}_&quot; Localized label for &quot;by&quot;</li> <li>&quot;%{date}_&quot; Localized label for &quot;date&quot;</li> <li>&quot;%{planned}_&quot; Localized label for &quot;planned&quot;</li> <li>&quot;%{name}_&quot; Localized label for &quot;name&quot;</li> <li>&quot;%{project}_&quot; Localized label for &quot;project&quot;</li> <li>&quot;%{email}_&quot; Localized label for &quot;email&quot;</li> <li>&quot;%{requires}_&quot; Localized label for &quot;requires&quot;</li> <li>&quot;%{conflicts}_&quot; Localized label for &quot;conflicts&quot;</li> <li>%v vertical space (newline)</li> <li>&quot;%{$color}C&quot;: An ANSI color: black, red, green, yellow, reset, etc.</li> <li>&quot;%{:event}C&quot;: An ANSI color based on event type (green deploy, blue revert, red fail)</li> <li>&quot;%{$attribute}a&quot;: The raw attribute name and value, if it exists and has a value</li>
</ul>  <h2>Sqitch</h2>
<p>Part of the sqitch suite.</p>
