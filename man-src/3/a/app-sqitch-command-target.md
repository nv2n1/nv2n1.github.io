---
title: "App::Sqitch::Command::target(3)"
name: "app-sqitch-command-target"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-target/"
description: "App::Sqitch::Command::target – Add, modify, or list Sqitch target databases"
---

<p>App::Sqitch::Command::target - Add, modify, or list Sqitch target databases</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::target-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>Manages Sqitch targets, which are stored in the local configuration file.</p> <h2>Interface</h2>
<p><i>Class Methods</i></p>
<p><i>&quot;extra_target_keys&quot;</i><i></i></p>
<p>Returns a list of additional option keys to be specified via options.</p> <h3>Instance Methods</h3> <h3>Attributes</h3>
<p><i>&quot;properties&quot;</i><i></i></p>
<p>Hash of property values to set.</p>
<p><i>&quot;verbose&quot;</i><i></i></p>
<p>Verbosity.</p>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $target-&gt;execute($command);
</pre>
<p>Executes the &quot;target&quot; command.</p>
<p><i>&quot;add&quot;</i><i></i></p>
<p>Implements the &quot;add&quot; action.</p>
<p><i>&quot;alter&quot;</i><i></i></p>
<p>Implements the &quot;alter&quot; action.</p>
<p><i>&quot;list&quot;</i><i></i></p>
<p>Implements the &quot;list&quot; action.</p>
<p><i>&quot;remove&quot;</i><i></i></p>
<p><i>&quot;rm&quot;</i><i></i></p>
<p>Implements the &quot;remove&quot; action.</p>
<p><i>&quot;rename&quot;</i><i></i></p>
<p>Implements the &quot;rename&quot; action.</p>
<p><i>&quot;show&quot;</i><i></i></p>
<p>Implements the &quot;show&quot; action.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-target</dt> 
<dd>Documentation for the &quot;target&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
