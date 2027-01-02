---
title: "App::Sqitch::Plan::Pragma(3)"
name: "app-sqitch-plan-pragma"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan-pragma/"
description: "App::Sqitch::Plan::Pragma.pm – Sqitch deployment plan blank line"
---

<p>App::Sqitch::Plan::Pragma.pm - Sqitch deployment plan blank line</p> <h2>Synopsis</h2>
<pre><code>  my $plan = App::Sqitch::Plan-&gt;new( sqitch =&gt; $sqitch );
  for my $line ($plan-&gt;lines) {
      say $line-&gt;as_string;
  }</code></pre><h2>Description</h2>
<p>An App::Sqitch::Plan::Pragma represents a plan file pragma. See App::Sqitch::Plan::Line for its interface.</p> <h2>Interface</h2>
<p>In addition to the interface inherited from App::Sqitch::Plan::Line, App::Sqitch::Plan::Line::Pragma adds a few methods of its own.</p> <h3>Accessors</h3>
<p><i>&quot;value&quot;</i><i></i></p>
<p>The value of the pragma.</p>
<p><i>&quot;op&quot;</i><i></i></p>
<p>The operator, including surrounding white space.</p>
<p><i>&quot;hspace&quot;</i><i></i></p>
<p>The horizontal space between the pragma and its value.</p> <h3>Instance Methods</h3>
<p><i>&quot;format_value&quot;</i><i></i></p>
<p>Formats the value for output. If there is no value, an empty string is returned. Otherwise the value is returned as-is.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
