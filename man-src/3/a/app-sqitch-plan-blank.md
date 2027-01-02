---
title: "App::Sqitch::Plan::Blank(3)"
name: "app-sqitch-plan-blank"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan-blank/"
description: "App::Sqitch::Plan::Blank – Sqitch deployment plan blank line"
---

<p>App::Sqitch::Plan::Blank - Sqitch deployment plan blank line</p> <h2>Synopsis</h2>
<pre><code>  my $plan = App::Sqitch::Plan-&gt;new( sqitch =&gt; $sqitch );
  for my $line ($plan-&gt;lines) {
      say $line-&gt;as_string;
  }</code></pre><h2>Description</h2>
<p>An App::Sqitch::Plan::Blank represents a blank line or comment-only line in the plan file. See App::Sqitch::Plan::Line for its interface. The only difference is that the &quot;name&quot; is always an empty string.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
