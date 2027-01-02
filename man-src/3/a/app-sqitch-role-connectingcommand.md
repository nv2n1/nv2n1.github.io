---
title: "App::Sqitch::Role::ConnectingCommand(3)"
name: "app-sqitch-role-connectingcommand"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-role-connectingcommand/"
description: "App::Sqitch::Role::ConnectingCommand – A command that connects to a target"
---

<p>App::Sqitch::Role::ConnectingCommand - A command that connects to a target</p> <h2>Synopsis</h2>
<pre><code>  package App::Sqitch::Command::deploy;
  extends 'App::Sqitch::Command';
  with 'App::Sqitch::Role::ConnectingCommand';</code></pre><h2>Description</h2>
<p>This role encapsulates the options and target parameters required by commands that connect to a database target.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::deploy-&gt;options;
</pre>
<p>Adds database connection options.</p>
<p><i>&quot;configure&quot;</i><i></i></p>
<p>Configures the options used for target parameters.</p> <h3>Instance Methods</h3>
<p><i>&quot;target_params&quot;</i><i></i></p>
<p>Returns a list of parameters to be passed to App::Sqitch::Target's &quot;new&quot; and &quot;all_targets&quot; methods. =head1 See Also</p>
<dl> 
<dt>App::Sqitch::Command::deploy</dt> 
<dd>The &quot;deploy&quot; command deploys changes to a database.</dd> 
<dt>App::Sqitch::Command::revert</dt> 
<dd>The &quot;revert&quot; command reverts changes from a database.</dd> 
<dt>App::Sqitch::Command::log</dt> 
<dd>The &quot;log&quot; command shows the event log for a database.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
