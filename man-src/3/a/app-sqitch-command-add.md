---
title: "App::Sqitch::Command::add(3)"
name: "app-sqitch-command-add"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-add/"
description: "App::Sqitch::Command::add – Add a new change to Sqitch plans"
---

<p>App::Sqitch::Command::add - Add a new change to Sqitch plans</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::add-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>Adds a new deployment change. This will result in the creation of a scripts in the deploy, revert, and verify directories. The scripts are based on Template::Tiny templates in <i>~/.sqitch/templates/</i> or &quot;$(prefix)/etc/sqitch/templates&quot; (call &quot;sqitch --etc-path&quot; to find out where, exactly (e.g., &quot;$(sqitch --etc-path)/sqitch.conf&quot;).</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::add-&gt;options;
</pre>
<p>Returns a list of Getopt::Long option specifications for the command-line options for the &quot;add&quot; command.</p>
<p><i>&quot;configure&quot;</i><i></i></p>

<pre>  my $params = App::Sqitch::Command::add-&gt;configure(
      $config,
      $options,
  );
</pre>
<p>Processes the configuration and command options and returns a hash suitable for the constructor.</p> <h3>Attributes</h3>
<p><i>&quot;change_name&quot;</i><i></i></p>
<p>The name of the change to be added.</p>
<p><i>&quot;note&quot;</i><i></i></p>
<p>Text of the change note.</p>
<p><i>&quot;requires&quot;</i><i></i></p>
<p>List of required changes.</p>
<p><i>&quot;conflicts&quot;</i><i></i></p>
<p>List of conflicting changes.</p>
<p><i>&quot;all&quot;</i><i></i></p>
<p>Boolean indicating whether or not to run the command against all plans in the project.</p>
<p><i>&quot;template_name&quot;</i><i></i></p>
<p>The name of the templates to use when generating scripts. Defaults to the engine for which the scripts are being generated.</p>
<p><i>&quot;template_directory&quot;</i><i></i></p>
<p>Directory in which to find the change script templates.</p>
<p><i>&quot;with_scripts&quot;</i><i></i></p>
<p>Hash reference indicating which scripts to create.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $add-&gt;execute($command);
</pre>
<p>Executes the &quot;add&quot; command.</p>
<p><i>&quot;all_templates&quot;</i><i></i></p>
<p>Returns a hash reference of script names mapped to template files for all scripts that should be generated for the new change.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-add</dt> 
<dd>Documentation for the &quot;add&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
