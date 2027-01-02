---
title: "App::Sqitch::Command::bundle(3)"
name: "app-sqitch-command-bundle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-bundle/"
description: "App::Sqitch::Command::bundle – Bundle Sqitch changes for distribution"
---

<p>App::Sqitch::Command::bundle - Bundle Sqitch changes for distribution</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::bundle-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>Bundles a Sqitch project for distribution. Done by creating a new directory and copying the configuration file, plan file, and change files into it.</p> <h2>Interface</h2> <h3>Attributes</h3>
<p><i>&quot;from&quot;</i><i></i></p>
<p>Change from which to build the bundled plan.</p>
<p><i>&quot;to&quot;</i><i></i></p>
<p>Change up to which to build the bundled plan.</p>
<p><i>&quot;all&quot;</i><i></i></p>
<p>Boolean indicating whether or not to run the command against all plans in the project.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $bundle-&gt;execute($command);
</pre>
<p>Executes the &quot;bundle&quot; command.</p>
<p><i>&quot;bundle_config&quot;</i><i></i></p>

<pre> $bundle-&gt;bundle_config;
</pre>
<p>Copies the configuration file to the bundle directory.</p>
<p><i>&quot;bundle_plan&quot;</i><i></i></p>

<pre> $bundle-&gt;bundle_plan($target);
</pre>
<p>Copies the plan file for the specified target to the bundle directory.</p>
<p><i>&quot;bundle_scripts&quot;</i><i></i></p>

<pre> $bundle-&gt;bundle_scripts($target);
</pre>
<p>Copies the deploy, revert, and verify scripts for each step in the plan for the specified target to the bundle directory. Files in the script directories that do not correspond to changes in the plan will not be copied.</p>
<p><i>&quot;dest_top_dir&quot;</i><i></i></p>

<pre>  my $top_dir = $bundle-&gt;top_dir($target);
</pre>
<p>Returns the destination top directory for the specified target.</p>
<p><i>&quot;dest_dirs_for&quot;</i><i></i></p>

<pre>  my $dirs = $bundle-&gt;dest__dirs_for($target);
</pre>
<p>Returns a hash of change script destination directories for the specified target. The keys are the types of scripts, and include:</p>
<dl> 
<dt>&quot;deploy&quot;</dt> 
 
<dt>&quot;revert&quot;</dt> 
 
<dt>&quot;verfiy&quot;</dt> 
 
<dt>&quot;reworked_deploy&quot;</dt> 
 
<dt>&quot;reworked_revert&quot;</dt> 
 
<dt>&quot;reworked_verfiy&quot;</dt> 

</dl> <h2>See Also</h2>
<dl> 
<dt>sqitch-bundle</dt> 
<dd>Documentation for the &quot;bundle&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
