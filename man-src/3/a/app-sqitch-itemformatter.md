---
title: "App::Sqitch::ItemFormatter(3)"
name: "app-sqitch-itemformatter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-itemformatter/"
description: "App::Sqitch::ItemFormatter – Format events and changes for command output"
---

<p>App::Sqitch::ItemFormatter - Format events and changes for command output</p> <h2>Synopsis</h2>
<pre><code>  my $formatter = App::Sqitch::ItemFormatter-&gt;new(%params);
  say $formatter-&gt;format($format, $item);</code></pre><h2>Description</h2>
<p>This class is used by commands to format items for output. For example, &quot;log&quot; uses it to format the events it finds. It uses String::Formatter to do the actual formatting, but configures it for all the various times of things typically displayed, such as change names, IDs, event types, etc. This keeps things relatively simple, as all one needs to pass to format() is a format and then a hash reference of values to be used in the format.</p> <h2>Interface</h2> <h3>Constructor</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $formatter = App::Sqitch::ItemFormatter-&gt;new(%params);
</pre>
<p>Constructs and returns a formatter object. The supported parameters are:</p>
<dl> 
<dt>&quot;abbrev&quot;</dt> 
<dd>Instead of showing the full 40-byte hexadecimal change ID, format as a partial prefix the specified number of characters long.</dd> 
<dt>&quot;date_format&quot;</dt> 
<dd>Format to use for timestamps. Defaults to &quot;iso&quot;. Allowed values:</dd>
</dl> <dl> 
<dt>&quot;iso&quot;</dt> 
 
<dt>&quot;iso8601&quot;</dt> 
<dd>ISO-8601 format.</dd> 
<dt>&quot;rfc&quot;</dt> 
 
<dt>&quot;rfc2822&quot;</dt> 
<dd>RFC-2822 format.</dd> 
<dt>&quot;full&quot;</dt> 
 
<dt>&quot;long&quot;</dt> 
 
<dt>&quot;medium&quot;</dt> 
 
<dt>&quot;short&quot;</dt> 
<dd>A format length to pass to the system locale's &quot;LC_TIME&quot; category.</dd> 
<dt>&quot;raw&quot;</dt> 
<dd>Raw format, which is strict ISO-8601 in the UTC time zone.</dd> 
<dt>&quot;strftime:$string&quot;</dt> 
<dd>An arbitrary &quot;strftime&quot; pattern. See &quot;strftime Paterns&quot; in DateTime for comprehensive documentation of supported patterns.</dd> 
<dt>&quot;cldr:$pattern&quot;</dt> 
<dd>An arbitrary &quot;cldr&quot; pattern. See &quot;CLDR Paterns&quot; in DateTime for comprehensive documentation of supported patterns.</dd>
</dl> 
<dl> 
<dt>&quot;color&quot;</dt> 
<dd>Controls the use of ANSI color formatting. The value may be one of:</dd>
</dl> <dl> 
<dt>&quot;auto&quot; (the default)</dt> 
 
<dt>&quot;always&quot;</dt> 
 
<dt>&quot;never&quot;</dt> 

</dl> 
<dl> 
<dt>&quot;formatter&quot;</dt> 
<dd>A String::Formatter object. You probably don't want to pass one of these, as the default one understands all the values to that Sqitch is likely to want to format.</dd>
</dl> <h3>Instance Methods</h3>
<p><i>&quot;format&quot;</i><i></i></p>

<pre>  $formatter-&gt;format( $format, $item );
</pre>
<p>Formats an item as a string and returns it. The item will be formatted using the first argument. See &quot;Formats&quot; for the gory details.</p>
<p>The second argument is a hash reference defining the item to be formatted. These are simple key/value pairs, generally identifying attribute names and values. The supported keys are:</p>
<dl> 
<dt>&quot;event&quot;</dt> 
<dd>The type of event, which is one of:</dd>
</dl> <dl> 
<dt>&quot;deploy&quot;</dt> 
 
<dt>&quot;revert&quot;</dt> 
 
<dt>&quot;fail&quot;</dt> 

</dl> 
<dl> 
<dt>&quot;project&quot;</dt> 
<dd>The name of the project with which the change is associated.</dd> 
<dt>&quot;change_id&quot;</dt> 
<dd>The change ID.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>The name of the change.</dd> 
<dt>&quot;note&quot;</dt> 
<dd>A brief description of the change.</dd> 
<dt>&quot;tags&quot;</dt> 
<dd>An array reference of the names of associated tags.</dd> 
<dt>&quot;requires&quot;</dt> 
<dd>An array reference of the names of any changes required by the change.</dd> 
<dt>&quot;conflicts&quot;</dt> 
<dd>An array reference of the names of any changes that conflict with the change.</dd> 
<dt>&quot;committed_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the event was logged.</dd> 
<dt>&quot;committer_name&quot;</dt> 
<dd>Name of the user who deployed the change.</dd> 
<dt>&quot;committer_email&quot;</dt> 
<dd>Email address of the user who deployed the change.</dd> 
<dt>&quot;planned_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the change was added to the plan.</dd> 
<dt>&quot;planner_name&quot;</dt> 
<dd>Name of the user who added the change to the plan.</dd> 
<dt>&quot;planner_email&quot;</dt> 
<dd>Email address of the user who added the change to the plan.</dd>
</dl> <h2>Formats</h2>
<p>The format argument to format() specifies the item information to be included in the resulting string. It works a little bit like &quot;printf&quot; format and a little like Git log format. For example, this format:</p>

<pre>  format:The committer of %h was %{name}c%vThe title was &gt;&gt;%s&lt;&lt;%v
</pre>
<p>Would show something like this:</p>

<pre>  The committer of f26a3s was Tom Lane
  The title was &gt;&gt;We really need to get this right.&lt;&lt;
</pre>
<p>The placeholders are:</p>
<ul> <li>%H: Event change ID</li> <li>%h: Event change ID (respects &quot;--abbrev&quot;)</li> <li>%n: Event change name</li> <li>%o: Event change project name</li> <li>%F: Deploy file name</li> <li>&quot;%($len)h&quot;: abbreviated change of length $len</li> <li>%e: Event type (deploy, revert, fail)</li> <li>%l: Localized lowercase event type label</li> <li>%L: Localized title case event type label</li> <li>%c: Event committer name and email address</li> <li>&quot;%{name}c&quot;: Event committer name</li> <li>&quot;%{email}c&quot;: Event committer email address</li> <li>&quot;%{date}c&quot;: commit date (respects &quot;--date-format&quot;)</li> <li>&quot;%{date:rfc}c&quot;: commit date, RFC2822 format</li> <li>&quot;%{date:iso}c&quot;: commit date, ISO-8601 format</li> <li>&quot;%{date:full}c&quot;: commit date, full format</li> <li>&quot;%{date:long}c&quot;: commit date, long format</li> <li>&quot;%{date:medium}c&quot;: commit date, medium format</li> <li>&quot;%{date:short}c&quot;: commit date, short format</li> <li>&quot;%{date:cldr:$pattern}c&quot;: commit date, formatted with custom CLDR pattern</li> <li>&quot;%{date:strftime:$pattern}c&quot;: commit date, formatted with custom strftime pattern</li> <li>%c: Change planner name and email address</li> <li>&quot;%{name}p&quot;: Change planner name</li> <li>&quot;%{email}p&quot;: Change planner email address</li> <li>&quot;%{date}p&quot;: plan date (respects &quot;--date-format&quot;)</li> <li>&quot;%{date:rfc}p&quot;: plan date, RFC2822 format</li> <li>&quot;%{date:iso}p&quot;: plan date, ISO-8601 format</li> <li>&quot;%{date:full}p&quot;: plan date, full format</li> <li>&quot;%{date:long}p&quot;: plan date, long format</li> <li>&quot;%{date:medium}p&quot;: plan date, medium format</li> <li>&quot;%{date:short}p&quot;: plan date, short format</li> <li>&quot;%{date:cldr:$pattern}p&quot;: plan date, formatted with custom CLDR pattern</li> <li>&quot;%{date:strftime:$pattern}p&quot;: plan date, formatted with custom strftime pattern</li> <li>%t: Comma-delimited list of tags</li> <li>&quot;%{$sep}t&quot;: list of tags delimited by $sep</li> <li>%T: Parenthesized list of comma-delimited tags</li> <li>&quot;%{$sep}T&quot;: Parenthesized list of tags delimited by $sep</li> <li>%s: Subject (a.k.a. title line)</li> <li>%r: Comma-delimited list of required changes</li> <li>&quot;%{$sep}r&quot;: list of required changes delimited by $sep</li> <li>%R: Localized label and list of comma-delimited required changes</li> <li>&quot;%{$sep}R&quot;: Localized label and list of required changes delimited by $sep</li> <li>%x: Comma-delimited list of conflicting changes</li> <li>&quot;%{$sep}x&quot;: list of conflicting changes delimited by $sep</li> <li>%X: Localized label and list of comma-delimited conflicting changes</li> <li>&quot;%{$sep}X&quot;: Localized label and list of conflicting changes delimited by $sep</li> <li>%b: Body</li> <li>%B: Raw body (unwrapped subject and body)</li> <li>&quot;%{$prefix}&quot;B: Raw body with $prefix prefixed to every line</li> <li>&quot;%{event}_&quot; Localized label for &quot;event&quot;</li> <li>&quot;%{change}_&quot; Localized label for &quot;change&quot;</li> <li>&quot;%{committer}_&quot; Localized label for &quot;committer&quot;</li> <li>&quot;%{planner}_&quot; Localized label for &quot;planner&quot;</li> <li>&quot;%{by}_&quot; Localized label for &quot;by&quot;</li> <li>&quot;%{date}_&quot; Localized label for &quot;date&quot;</li> <li>&quot;%{committed}_&quot; Localized label for &quot;committed&quot;</li> <li>&quot;%{planned}_&quot; Localized label for &quot;planned&quot;</li> <li>&quot;%{name}_&quot; Localized label for &quot;name&quot;</li> <li>&quot;%{project}_&quot; Localized label for &quot;project&quot;</li> <li>&quot;%{email}_&quot; Localized label for &quot;email&quot;</li> <li>&quot;%{requires}_&quot; Localized label for &quot;requires&quot;</li> <li>&quot;%{conflicts}_&quot; Localized label for &quot;conflicts&quot;</li> <li>%v vertical space (newline)</li> <li>&quot;%{$color}C&quot;: An ANSI color: black, red, green, yellow, reset, etc.</li> <li>&quot;%{:event}C&quot;: An ANSI color based on event type (green deploy, blue revert, red fail)</li> <li>&quot;%{$attribute}a&quot;: The raw attribute name and value, if it exists and has a value</li>
</ul> <h2>See Also</h2>
<dl> 
<dt>sqitch-log</dt> 
<dd>Documentation for the &quot;log&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
