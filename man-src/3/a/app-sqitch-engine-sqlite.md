---
title: "App::Sqitch::Engine::sqlite(3)"
name: "app-sqitch-engine-sqlite"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-engine-sqlite/"
description: "App::Sqitch::Engine::sqlite – Sqitch SQLite Engine"
---

<p>App::Sqitch::Engine::sqlite - Sqitch SQLite Engine</p> <h2>Synopsis</h2>
<pre><code>  my $sqlite = App::Sqitch::Engine-&gt;load( engine =&gt; 'sqlite' );</code></pre><h2>Description</h2>
<p>App::Sqitch::Engine::sqlite provides the SQLite storage engine for Sqitch.</p> <h2>Interface</h2> <h3>Accessors</h3>
<p><i>&quot;client&quot;</i><i></i></p>
<p>Returns the path to the SQLite client. If &quot;--client&quot; was passed to &quot;sqitch&quot;, that's what will be returned. Otherwise, it uses the &quot;engine.sqlite.client&quot; configuration value, or else defaults to &quot;sqlite3&quot; (or &quot;sqlite3.exe&quot; on Windows), which should work if it's in your path.</p> <h3>Instance Methods</h3>
<p><i>&quot;sqlite3&quot;</i><i></i></p>
<p>Returns a list containing the &quot;sqlite3&quot; client and options to be passed to it. Used internally when executing scripts.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
