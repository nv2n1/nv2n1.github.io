---
title: "App::Sqitch::Types(3)"
name: "app-sqitch-types"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-types/"
description: "App::Sqitch::Types – Definition of attribute data types"
---

<p>App::Sqitch::Types - Definition of attribute data types</p> <h2>Synopsis</h2>
<pre><code>  use App::Sqitch::Types qw(Bool);</code></pre><h2>Description</h2>
<p>This module defines data types use in Sqitch object attributes. Supported types are:</p>
<dl> 
<dt>&quot;Sqitch&quot;</dt> 
<dd>An App::Sqitch object.</dd> 
<dt>&quot;Engine&quot;</dt> 
<dd>An App::Sqitch::Engine object.</dd> 
<dt>&quot;Target&quot;</dt> 
<dd>An App::Sqitch::Target object.</dd> 
<dt>&quot;UserName&quot;</dt> 
<dd>A Sqitch user name.</dd> 
<dt>&quot;UserEmail&quot;</dt> 
<dd>A Sqitch user email address.</dd> 
<dt>&quot;Plan&quot;</dt> 
<dd>A Sqitch::App::Plan object.</dd> 
<dt>&quot;Change&quot;</dt> 
<dd>A Sqitch::App::Plan::Change object.</dd> 
<dt>&quot;ChangeList&quot;</dt> 
<dd>A Sqitch::App::Plan::ChangeList object.</dd> 
<dt>&quot;LineList&quot;</dt> 
<dd>A Sqitch::App::Plan::LineList object.</dd> 
<dt>&quot;Tag&quot;</dt> 
<dd>A Sqitch::App::Plan::Tag object.</dd> 
<dt>&quot;Depend&quot;</dt> 
<dd>A Sqitch::App::Plan::Depend object.</dd> 
<dt>&quot;DateTime&quot;</dt> 
<dd>A Sqitch::App::DateTime object.</dd> 
<dt>&quot;URI&quot;</dt> 
<dd>A URI object.</dd> 
<dt>&quot;URIDB&quot;</dt> 
<dd>A URI::db object.</dd> 
<dt>&quot;File&quot;</dt> 
<dd>A &quot;Class::Path::File&quot; object.</dd> 
<dt>&quot;Dir&quot;</dt> 
<dd>A &quot;Class::Path::Dir&quot; object.</dd> 
<dt>&quot;Config&quot;</dt> 
<dd>A Sqitch::App::Config object.</dd> 
<dt>&quot;DBH&quot;</dt> 
<dd>A DBI database handle.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
