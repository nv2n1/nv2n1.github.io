---
title: "App::Sqitch::Plan::LineList(3)"
name: "app-sqitch-plan-linelist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan-linelist/"
description: "App::Sqitch::Plan::LineList – Sqitch deployment plan line list"
---

<p>App::Sqitch::Plan::LineList - Sqitch deployment plan line list</p> <h2>Synopsis</h2>
<pre><code>  my $list = App::Sqitch::Plan::LineList-&gt;new(@lines);
  my @lines = $list-&gt;items;
  my $index = $list-&gt;index_of($line);
  $lines-&gt;append($another_line);</code></pre><h2>Description</h2>
<p>This module is used internally by App::Sqitch::Plan to manage plan file lines. It's modeled on Array::AsHash, but is much simpler and hews closer to the API of App::Sqitch::Plan::ChangeList.</p> <h2>Interface</h2> <h3>Constructors</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $plan = App::Sqitch::Plan::LineList-&gt;new(map { $_-&gt;name =&gt; @_ } @changes );
</pre>
<p>Instantiates and returns a App::Sqitch::Plan::LineList object. The parameters should be a key/value list of lines. Keys may be duplicated, as long as a tag appears between each instance of a key.</p> <h3>Instance Methods</h3>
<p><i>&quot;count&quot;</i><i></i></p>
<p><i>&quot;items&quot;</i><i></i></p>
<p><i>&quot;item_at&quot;</i><i></i></p>
<p><i>&quot;index_of&quot;</i><i></i></p>
<p><i>&quot;append&quot;</i><i></i></p>
<p><i>&quot;insert_at&quot;</i><i></i></p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Plan</dt> 
<dd>The Sqitch plan.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
