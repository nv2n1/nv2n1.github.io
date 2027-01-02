---
title: "App::Sqitch::Plan::Tag(3)"
name: "app-sqitch-plan-tag"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan-tag/"
description: "App::Sqitch::Plan::Tag – Sqitch deployment plan tag"
---

<p>App::Sqitch::Plan::Tag - Sqitch deployment plan tag</p> <h2>Synopsis</h2>
<pre><code>  my $plan = App::Sqitch::Plan-&gt;new( sqitch =&gt; $sqitch );
  for my $line ($plan-&gt;lines) {
      say $line-&gt;as_string;
  }</code></pre><h2>Description</h2>
<p>A App::Sqitch::Plan::Tag represents a tag as parsed from a plan file. In addition to the interface inherited from App::Sqitch::Plan::Line, it offers interfaces fetching and formatting timestamp and planner information.</p> <h2>Interface</h2>
<p>See App::Sqitch::Plan::Line for the basics.</p> <h3>Accessors</h3>
<p><i>&quot;change&quot;</i><i></i></p>
<p>Returns the App::Sqitch::Plan::Change object with which the tag is associated.</p>
<p><i>&quot;timestamp&quot;</i><i></i></p>
<p>Returns the an App::Sqitch::DateTime object representing the time at which the tag was added to the plan.</p>
<p><i>&quot;planner_name&quot;</i><i></i></p>
<p>Returns the name of the user who added the tag to the plan.</p>
<p><i>&quot;planner_email&quot;</i><i></i></p>
<p>Returns the email address of the user who added the tag to the plan.</p>
<p><i>&quot;info&quot;</i><i></i></p>
<p>Information about the tag, returned as a string. Includes the tag ID, the ID of the associated change, the name and email address of the user who added the tag to the plan, and the timestamp for when the tag was added to the plan.</p>
<p><i>&quot;id&quot;</i><i></i></p>
<p>A SHA1 hash of the data returned by info(), which can be used as a globally-unique identifier for the tag.</p> <h3>Instance Methods</h3>
<p><i>&quot;format_planner&quot;</i><i></i></p>

<pre>  my $planner = $tag-&gt;format_planner;
</pre>
<p>Returns a string formatted with the name and email address of the user who added the tag to the plan.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
