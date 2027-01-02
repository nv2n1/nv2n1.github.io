---
title: "App::Sqitch::Command::rework(3)"
name: "app-sqitch-command-rework"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-rework/"
description: "App::Sqitch::Command::rework – Rework a Sqitch change"
---

<p>App::Sqitch::Command::rework - Rework a Sqitch change</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::rework-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>Reworks a change. This will result in the copying of the existing deploy, revert, and verify scripts for the change to preserve the earlier instances of the change.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::rework-&gt;options;
</pre>
<p>Returns a list of Getopt::Long option specifications for the command-line options for the &quot;rework&quot; command.</p>
<p><i>&quot;configure&quot;</i><i></i></p>

<pre>  my $params = App::Sqitch::Command::rework-&gt;configure(
      $config,
      $options,
  );
</pre>
<p>Processes the configuration and command options and returns a hash suitable for the constructor.</p> <h3>Attributes</h3>
<p><i>&quot;change_name&quot;</i><i></i></p>
<p>The name of the change to be reworked.</p>
<p><i>&quot;note&quot;</i><i></i></p>
<p>Text of the change note.</p>
<p><i>&quot;requires&quot;</i><i></i></p>
<p>List of required changes.</p>
<p><i>&quot;conflicts&quot;</i><i></i></p>
<p>List of conflicting changes.</p>
<p><i>&quot;all&quot;</i><i></i></p>
<p>Boolean indicating whether or not to run the command against all plans in the project.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $rework-&gt;execute($command);
</pre>
<p>Executes the &quot;rework&quot; command.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-rework</dt> 
<dd>Documentation for the &quot;rework&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
