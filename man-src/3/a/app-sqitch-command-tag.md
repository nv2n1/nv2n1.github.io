---
title: "App::Sqitch::Command::tag(3)"
name: "app-sqitch-command-tag"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-tag/"
description: "App::Sqitch::Command::tag – Add or list tags in Sqitch plans"
---

<p>App::Sqitch::Command::tag - Add or list tags in Sqitch plans</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::tag-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>Tags a Sqitch change. The tag will be added to the last change in the plan.</p> <h2>Interface</h2> <h3>Attributes</h3>
<p><i>&quot;tag_name&quot;</i><i></i></p>
<p>The name of the tag to add.</p>
<p><i>&quot;change_name&quot;</i><i></i></p>
<p>The name of the change to tag.</p>
<p><i>&quot;all&quot;</i><i></i></p>
<p>Boolean indicating whether or not to run the command against all plans in the project.</p>
<p><i>&quot;note&quot;</i><i></i></p>
<p>Text of the tag note.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $tag-&gt;execute($command);
</pre>
<p>Executes the &quot;tag&quot; command.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-tag</dt> 
<dd>Documentation for the &quot;tag&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
