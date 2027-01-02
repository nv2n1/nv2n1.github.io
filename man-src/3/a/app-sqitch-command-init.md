---
title: "App::Sqitch::Command::init(3)"
name: "app-sqitch-command-init"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-init/"
description: "App::Sqitch::Command::init – Initialize a Sqitch project"
---

<p>App::Sqitch::Command::init - Initialize a Sqitch project</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::init-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>This command creates the files and directories for a new Sqitch project - basically a <i>sqitch.conf</i> file and directories for deploy and revert scripts.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::init-&gt;options;
</pre>
<p>Returns a list of Getopt::Long option specifications for the command-line options for the &quot;config&quot; command.</p>
<p><i>&quot;extra_target_keys&quot;</i><i></i></p>
<p>Returns a list of additional option keys to be specified via options.</p> <h3>Attributes</h3>
<p><i>&quot;uri&quot;</i><i></i></p>
<p>URI for the project.</p>
<p><i>&quot;properties&quot;</i><i></i></p>
<p>Hash of property values to set.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $init-&gt;execute($project);
</pre>
<p>Executes the &quot;init&quot; command.</p>
<p><i>&quot;write_config&quot;</i><i></i></p>

<pre>  $init-&gt;write_config;
</pre>
<p>Writes out the configuration file. Called by execute().</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
