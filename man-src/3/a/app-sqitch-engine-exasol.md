---
title: "App::Sqitch::Engine::exasol(3)"
name: "app-sqitch-engine-exasol"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-engine-exasol/"
description: "App::Sqitch::Engine::exasol – Sqitch Exasol Engine"
---

<p>App::Sqitch::Engine::exasol - Sqitch Exasol Engine</p> <h2>Synopsis</h2>
<pre><code>  my $exasol = App::Sqitch::Engine-&gt;load( engine =&gt; 'exasol' );</code></pre><h2>Description</h2>
<p>App::Sqitch::Engine::exasol provides the Exasol storage engine for Sqitch. It is tested with Exasol 6.0 and higher.</p> <h2>Interface</h2> <h3>Instance Methods</h3>
<p><i>&quot;initialized&quot;</i><i></i></p>

<pre>  $exasol-&gt;initialize unless $exasol-&gt;initialized;
</pre>
<p>Returns true if the database has been initialized for Sqitch, and false if it has not.</p>
<p><i>&quot;initialize&quot;</i><i></i></p>

<pre>  $exasol-&gt;initialize;
</pre>
<p>Initializes a database for Sqitch by installing the Sqitch registry schema.</p>
<p><i>&quot;exaplus&quot;</i><i></i></p>
<p>Returns a list containing the &quot;exaplus&quot; client and options to be passed to it. Used internally when executing scripts.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
