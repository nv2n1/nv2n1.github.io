---
title: "App::Sqitch::Role::ContextCommand(3)"
name: "app-sqitch-role-contextcommand"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-role-contextcommand/"
description: "App::Sqitch::Role::ContextCommand – A command that needs to know where things are"
---

<p>App::Sqitch::Role::ContextCommand - A command that needs to know where things are</p> <h2>Synopsis</h2>
<pre><code>  package App::Sqitch::Command::add;
  extends 'App::Sqitch::Command';
  with 'App::Sqitch::Role::ContextCommand';</code></pre><h2>Description</h2>
<p>This role encapsulates the options and target parameters required by commands that need to know where to find project files.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::add-&gt;options;
</pre>
<p>Adds contextual options &quot;--plan-file&quot; and &quot;--top-dir&quot;.</p>
<p><i>&quot;configure&quot;</i><i></i></p>
<p>Configures the options used for target parameters.</p> <h3>Instance Methods</h3>
<p><i>&quot;target_params&quot;</i><i></i></p>
<p>Returns a list of parameters to be passed to App::Sqitch::Target's &quot;new&quot; and &quot;all_targets&quot; methods.</p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Command::add</dt> 
<dd>The &quot;add&quot; command adds changes to the the plan and change scripts to the project.</dd> 
<dt>App::Sqitch::Command::deploy</dt> 
<dd>The &quot;deploy&quot; command deploys changes to a database.</dd> 
<dt>App::Sqitch::Command::bundle</dt> 
<dd>The &quot;bundle&quot; command bundles Sqitch changes for distribution.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
