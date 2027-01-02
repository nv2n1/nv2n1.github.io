---
title: "App::Sqitch::Role::TargetConfigCommand(3)"
name: "app-sqitch-role-targetconfigcommand"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-role-targetconfigcommand/"
description: "App::Sqitch::Role::TargetConfigCommand – A command that handles target-related configuration"
---

<p>App::Sqitch::Role::TargetConfigCommand - A command that handles target-related configuration</p> <h2>Synopsis</h2>
<pre><code>  package App::Sqitch::Command::init;
  extends 'App::Sqitch::Command';
  with 'App::Sqitch::Role::TargetConfigCommand';</code></pre><h2>Description</h2>
<p>This role encapsulates the common attributes and methods required by commands that deal with change script configuration, including script directories and extensions.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::checkout-&gt;options;
</pre>
<p>Adds options common to the commands that manage script configuration.</p>
<p><i>&quot;configure&quot;</i><i></i></p>
<p>Configures the options common to commands manage script configuration.</p> <h3>Attributes</h3>
<p><i>&quot;properties&quot;</i><i></i></p>
<p>A hash reference of target configurations. The keys may be as follows:</p>
<dl> 
<dt>&quot;deploy&quot;</dt> 
 
<dt>&quot;revert&quot;</dt> 
 
<dt>&quot;verify&quot;</dt> 
 
<dt>&quot;reworked&quot;</dt> 
 
<dt>&quot;reworked_deploy&quot;</dt> 
 
<dt>&quot;reworked_revert&quot;</dt> 
 
<dt>&quot;reworked_verify&quot;</dt> 
 
<dt>&quot;extension&quot;</dt> 

</dl> <h3>Instance Methods</h3>
<p><i>&quot;config_target&quot;</i><i></i></p>

<pre>  my $target = $cmd-&gt;config_target;
  my $target = $cmd-&gt;config_target(%params);
</pre>
<p>Constructs a target based on the contents of &quot;properties&quot;. The supported parameters are:</p>
<dl> 
<dt>&quot;name&quot;</dt> 
<dd>A target name.</dd> 
<dt>&quot;uri&quot;</dt> 
<dd>A target URI.</dd> 
<dt>&quot;engine&quot;</dt> 
<dd>An engine name.</dd>
</dl>
<p>The passed target and engine names take highest precedence, falling back on the properties and the &quot;default_target&quot;. All other properties are applied to the target before returning it.</p>
<p><i>&quot;write_plan&quot;</i><i></i></p>

<pre>  $cmd-&gt;write_plan(%params);
</pre>
<p>Writes out the plan file. Supported parameters are:</p>
<dl> 
<dt>&quot;target&quot;</dt> 
<dd>The target for which the plan will be written. Defaults to the target returned by config_target().</dd> 
<dt>&quot;project&quot;</dt> 
<dd>The project name. If not passed, the project name will be read from the default target's plan, if it exists. Otherwise an error will be thrown.</dd> 
<dt>&quot;uri&quot;</dt> 
<dd>The project URI. Optional. If not passed, the URI will be read from the default target's plan, if it exists. Optional.</dd>
</dl>
<p><i>&quot;directories_for&quot;</i><i></i></p>

<pre>  my @dirs = $cmd-&gt;directories_for(@targets);
</pre>
<p>Returns a set of script directories for a list of targets. Options passed to the command are preferred. Paths are pulled from the command only when they have not been passed as options.</p>
<p><i>&quot;make_directories_for&quot;</i><i></i></p>

<pre>  $cmd-&gt;directories_for(@targets);
</pre>
<p>Creates script directories for one or more targets. Options passed to the command are preferred. Paths are pulled from the command only when they have not been passed as options.</p>
<p><i>&quot;mkdirs&quot;</i><i></i></p>

<pre>   $cmd-&gt;directories_for(@dirs);
</pre>
<p>Creates the list of directories on the file system. Directories that already exist are skipped. Messages are sent to info() for each directory, and an error is thrown on the first to fail.</p>
<p><i>&quot;config_params&quot;</i><i></i></p>

<pre>  my @params = $cmd-&gt;config_params($key);
</pre>
<p>Returns a list of parameters to pass to the App::Sqitch::Config &quot;set&quot; method, built up from the &quot;properties&quot;.</p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Command::init</dt> 
<dd>The &quot;init&quot; command initializes a Sqitch project, setting up the change script configuration and directories.</dd> 
<dt>App::Sqitch::Command::engine</dt> 
<dd>The &quot;engine&quot; command manages engine configuration, including engine-specific change script configuration.</dd> 
<dt>App::Sqitch::Command::target</dt> 
<dd>The &quot;engine&quot; command manages target configuration, including target-specific change script configuration.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
