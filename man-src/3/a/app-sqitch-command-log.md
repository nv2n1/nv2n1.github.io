---
title: "App::Sqitch::Command::log(3)"
name: "app-sqitch-command-log"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-log/"
description: "App::Sqitch::Command::log – Show a database event log"
---

<p>App::Sqitch::Command::log - Show a database event log</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::log-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>If you want to know how to use the &quot;log&quot; command, you probably want to be reading &quot;sqitch-log&quot;. But if you really want to know how the &quot;log&quot; command works, read on.</p> <h2>Interface</h2> <h3>Attributes</h3>
<p><i>&quot;change_pattern&quot;</i><i></i></p>
<p>Regular expression to match against change names.</p>
<p><i>&quot;committer_pattern&quot;</i><i></i></p>
<p>Regular expression to match against committer names.</p>
<p><i>&quot;project_pattern&quot;</i><i></i></p>
<p>Regular expression to match against project names.</p>
<p><i>&quot;event&quot;</i><i></i></p>
<p>Event type buy which to filter entries to display.</p>
<p><i>&quot;format&quot;</i><i></i></p>
<p>Display format template.</p>
<p><i>&quot;max_count&quot;</i><i></i></p>
<p>Maximum number of entries to display.</p>
<p><i>&quot;reverse&quot;</i><i></i></p>
<p>Reverse the usual order of the display of entries.</p>
<p><i>&quot;headers&quot;</i><i></i></p>
<p>Output headers. Defaults to true.</p>
<p><i>&quot;skip&quot;</i><i></i></p>
<p>Number of entries to skip before displaying entries.</p>
<p><i>&quot;target&quot;</i><i></i></p>
<p>The database target from which to read the log.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $log-&gt;execute;
</pre>
<p>Executes the log command. The current log for the target database will be searched and the resulting change history displayed.</p> <h2>See Also</h2>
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
