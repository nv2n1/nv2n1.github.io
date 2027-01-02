---
title: "App::Sqitch::Command::help(3)"
name: "app-sqitch-command-help"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-help/"
description: "App::Sqitch::Command::help – Display help information about Sqitch"
---

<p>App::Sqitch::Command::help - Display help information about Sqitch</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::help-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>If you want to know how to use the &quot;help&quot; command, you probably want to be reading &quot;sqitch-help&quot;. But if you really want to know how the &quot;help&quot; command works, read on.</p> <h2>Interface</h2> <h3>Attributes</h3>
<p><i>&quot;guide&quot;</i><i></i></p>
<p>Boolean indicating whether to list the guides.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $help-&gt;execute($command);
</pre>
<p>Executes the help command. If a command is passed, the help for that command will be shown. If it cannot be found, Sqitch will throw an error and exit. If no command is specified, the Sqitch core documentation will be shown.</p>
<p><i>&quot;find_and_show&quot;</i><i></i></p>

<pre>  $help-&gt;find_and_show($file, %options);
</pre>
<p>Does the work of finding the pod file $file and passing it on to Pod::Usage, along with any additional options for Pod::Usage's constructor.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-help</dt> 
<dd>Documentation for the &quot;help&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
