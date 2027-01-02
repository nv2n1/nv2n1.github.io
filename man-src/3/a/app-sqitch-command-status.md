---
title: "App::Sqitch::Command::status(3)"
name: "app-sqitch-command-status"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-status/"
description: "App::Sqitch::Command::status – Display status information about Sqitch"
---

<p>App::Sqitch::Command::status - Display status information about Sqitch</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::status-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>If you want to know how to use the &quot;status&quot; command, you probably want to be reading &quot;sqitch-status&quot;. But if you really want to know how the &quot;status&quot; command works, read on.</p> <h2>Interface</h2> <h3>Attributes</h3>
<p><i>&quot;target_name&quot;</i><i></i></p>
<p>The name or URI of the database target as specified by the &quot;--target&quot; option.</p>
<p><i>&quot;target&quot;</i><i></i></p>
<p>An App::Sqitch::Target object from which to read the status. Must be instantiated by execute().</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $status-&gt;execute;
</pre>
<p>Executes the status command. The current state of the target database will be compared to the plan in order to show where things stand.</p>
<p><i>&quot;emit_changes&quot;</i><i></i></p>

<pre>  $status-&gt;emit_changes;
</pre>
<p>Emits a list of deployed changes if &quot;show_changes&quot; is true.</p>
<p><i>&quot;emit_tags&quot;</i><i></i></p>

<pre>  $status-&gt;emit_tags;
</pre>
<p>Emits a list of deployed tags if &quot;show_tags&quot; is true.</p>
<p><i>&quot;emit_state&quot;</i><i></i></p>

<pre>  $status-&gt;emit_state($state);
</pre>
<p>Emits the current state of the target database. Pass in a state hash as returned by App::Sqitch::Engine current_state().</p>
<p><i>&quot;emit_status&quot;</i><i></i></p>

<pre>  $status-&gt;emit_state($state);
</pre>
<p>Emits information about the current status of the target database compared to the plan. Pass in a state hash as returned by App::Sqitch::Engine current_state(). Throws an exception if the current state's change cannot be found in the plan.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-status</dt> 
<dd>Documentation for the &quot;status&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
