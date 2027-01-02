---
title: "App::Sqitch::Command::plan(3)"
name: "app-sqitch-command-plan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-plan/"
description: "App::Sqitch::Command::plan – List the changes in the plan"
---

<p>App::Sqitch::Command::plan - List the changes in the plan</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::plan-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>If you want to know how to use the &quot;plan&quot; command, you probably want to be reading &quot;sqitch-plan&quot;. But if you really want to know how the &quot;plan&quot; command works, read on.</p> <h2>Interface</h2> <h3>Attributes</h3>
<p><i>&quot;change_pattern&quot;</i><i></i></p>
<p>Regular expression to match against change names.</p>
<p><i>&quot;planner_pattern&quot;</i><i></i></p>
<p>Regular expression to match against planner names.</p>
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
<p>Number of entries to skip before displaying entries.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $plan-&gt;execute;
</pre>
<p>Executes the plan command. The plan will be searched and the results output.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-plan</dt> 
<dd>Documentation for the &quot;plan&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
