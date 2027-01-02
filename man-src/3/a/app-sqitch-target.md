---
title: "App::Sqitch::Target(3)"
name: "app-sqitch-target"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-target/"
description: "App::Sqitch::Target – Sqitch deployment target"
---

<p>App::Sqitch::Target - Sqitch deployment target</p> <h2>Synopsis</h2>
<pre><code>  my $plan = App::Sqitch::Target-&gt;new(
      sqitch =&gt; $sqitch,
      name   =&gt; 'development',
  );
  $target-&gt;engine-&gt;deploy;</code></pre><h2>Description</h2>
<p>App::Sqitch::Target provides collects, in one place, the engine, plan, and file locations required to carry out Sqitch commands. All commands should instantiate a target to work with the plan or database.</p> <h2>Interface</h2> <h3>Constructors</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $target = App::Sqitch::Target-&gt;new( sqitch =&gt; $sqitch );
</pre>
<p>Instantiates and returns an App::Sqitch::Target object. The most important parameters are &quot;sqitch&quot;, &quot;name&quot;, and &quot;uri&quot;. The constructor tries really hard to figure out the proper name and URI during construction. If the &quot;uri&quot; parameter is passed, this is straight-forward: if no &quot;name&quot; is passed, &quot;name&quot; will be set to the stringified format of the URI (minus the password, if present).</p>
<p>Otherwise, when no URI is passed, the name and URI are determined by taking the following steps:</p>
<ul> <li>If there is no name, get the engine key from or the &quot;core.engine&quot; +configuration option. If no key can be determined, an exception will be thrown.</li> <li>Use the key to look up the target name in the &quot;engine.$engine.target&quot; configuration option. If none is found, use &quot;db:$key:&quot;.</li> <li>If the name contains a colon (&quot;:&quot;), assume it is also the value for the URI.</li> <li>Otherwise, it should be the name of a configured target, so look for a URI in the &quot;target.$name.uri&quot; configuration option.</li>
</ul>
<p>As a general rule, then, pass either a target name or URI string in the &quot;name&quot; parameter, and Sqitch will do its best to find all the relevant target information. And if there is no name or URI, it will try to construct a reasonable default from the command-line options or engine configuration.</p>
<p>All Target attributes may be passed as parameters to new(). In addition, new() accepts a few non-attribute parameters that may be used to override parts of the connection URI. They are:</p>
<ul> <li>&quot;user&quot;</li> <li>&quot;host&quot;</li> <li>&quot;port&quot;</li> <li>&quot;dbname&quot;</li>
</ul>
<p>For example, if the the named target had its URI configured as &quot;db:pg://fred@example.com/work&quot;, The &quot;uri&quot; would be set as such by:</p>

<pre>  my $target = App::Sqitch::Target-&gt;new(sqitch =&gt; $sqitch, name =&gt; 'work');
  say $target-&gt;uri;
</pre>
<p>However, passing the URI parameters like this:</p>

<pre>  my $target = App::Sqitch::Target-&gt;new(
      sqitch =&gt; $sqitch,
      name =&gt; 'work',
      user =&gt; 'bill',
      port =&gt; 1212,
  );
  say $target-&gt;uri;
</pre>
<p>Sets the URI to &quot;db:pg://bill@example.com:1212/work&quot;.</p>
<p><i>&quot;all_targets&quot;</i><i></i></p>
<p>Returns a list of all the targets defined by the local Sqitch configuration file. Done by examining the configuration object to find all defined targets and engines, as well as the default &quot;core&quot; target. Duplicates are removed and the list returned. This method takes the same parameters as &quot;new&quot;; only &quot;sqitch&quot; is required. All other parameters will be set on all of the returned targets.</p> <h3>Accessors</h3>
<p><i>&quot;sqitch&quot;</i><i></i></p>

<pre>  my $sqitch = $target-&gt;sqitch;
</pre>
<p>Returns the App::Sqitch object that instantiated the target.</p>
<p><i>&quot;name&quot;</i><i></i></p>
<p><i>&quot;target&quot;</i><i></i></p>

<pre>  my $name = $target-&gt;name;
  $name = $target-&gt;target;
</pre>
<p>The name of the target. If there was no name specified, the URI will be used (minus the password, if there is one).</p>
<p><i>&quot;uri&quot;</i><i></i></p>

<pre>  my $uri = $target-&gt;uri;
</pre>
<p>The URI::db object encapsulating the database connection information.</p>
<p><i>&quot;username&quot;</i><i></i></p>

<pre>  my $username = $target-&gt;username;
</pre>
<p>Returns the target username, if any. The username is looked up from the URI.</p>
<p><i>&quot;password&quot;</i><i></i></p>

<pre>  my $password = $target-&gt;password;
</pre>
<p>Returns the target password, if any. The password is looked up from the URI or the $SQITCH_PASSWORD environment variable.</p>
<p><i>&quot;engine&quot;</i><i></i></p>

<pre>  my $engine = $target-&gt;engine;
</pre>
<p>A App::Sqitch::Engine object to use for database interactions with the target.</p>
<p><i>&quot;registry&quot;</i><i></i></p>

<pre>  my $registry = $target-&gt;registry;
</pre>
<p>The name of the registry used by the database. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--registry&quot;</li> <li>&quot;target.$name.registry&quot;</li> <li>&quot;engine.$engine.registry&quot;</li> <li>&quot;core.registry&quot;</li> <li>Engine-specific default</li>
</ul>
<p><i>&quot;client&quot;</i><i></i></p>

<pre>  my $client = $target-&gt;client;
</pre>
<p>Path to the engine command-line client. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--client&quot;</li> <li>&quot;target.$name.client&quot;</li> <li>&quot;engine.$engine.client&quot;</li> <li>&quot;core.client&quot;</li> <li>Engine-and-OS-specific default</li>
</ul>
<p><i>&quot;top_dir&quot;</i><i></i></p>

<pre>  my $top_dir = $target-&gt;top_dir;
</pre>
<p>The path to the top directory of the project. This directory generally contains the plan file and subdirectories for deploy, revert, and verify scripts. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--top-dir&quot;</li> <li>&quot;target.$name.top_dir&quot;</li> <li>&quot;engine.$engine.top_dir&quot;</li> <li>&quot;core.top_dir&quot;</li> <li><i>.</i></li>
</ul>
<p><i>&quot;plan_file&quot;</i><i></i></p>

<pre>  my $plan_file = $target-&gt;plan_file;
</pre>
<p>The path to the plan file. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--plan-file&quot;</li> <li>&quot;target.$name.plan_file&quot;</li> <li>&quot;engine.$engine.plan_file&quot;</li> <li>&quot;core.plan_file&quot;</li> <li><i>$top_dir</i><i>/sqitch.plan</i></li>
</ul>
<p><i>&quot;deploy_dir&quot;</i><i></i></p>

<pre>  my $deploy_dir = $target-&gt;deploy_dir;
</pre>
<p>The path to the deploy directory of the project. This directory contains all of the deploy scripts referenced by changes in the &quot;plan_file&quot;. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--dir deploy_dir=$deploy_dir&quot;</li> <li>&quot;target.$name.deploy_dir&quot;</li> <li>&quot;engine.$engine.deploy_dir&quot;</li> <li>&quot;core.deploy_dir&quot;</li> <li><i>&quot;$top_dir/deploy&quot;</i><i></i></li>
</ul>
<p><i>&quot;revert_dir&quot;</i><i></i></p>

<pre>  my $revert_dir = $target-&gt;revert_dir;
</pre>
<p>The path to the revert directory of the project. This directory contains all of the revert scripts referenced by changes the &quot;plan_file&quot;. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--dir revert_dir=$revert_dir&quot;</li> <li>&quot;target.$name.revert_dir&quot;</li> <li>&quot;engine.$engine.revert_dir&quot;</li> <li>&quot;core.revert_dir&quot;</li> <li><i>&quot;$top_dir/revert&quot;</i><i></i></li>
</ul>
<p><i>&quot;verify_dir&quot;</i><i></i></p>

<pre>  my $verify_dir = $target-&gt;verify_dir;
</pre>
<p>The path to the verify directory of the project. This directory contains all of the verify scripts referenced by changes in the &quot;plan_file&quot;. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--dir verify_dir=$verify_dir&quot;</li> <li>&quot;target.$name.verify_dir&quot;</li> <li>&quot;engine.$engine.verify_dir&quot;</li> <li>&quot;core.verify_dir&quot;</li> <li><i>&quot;$top_dir/verify&quot;</i><i></i></li>
</ul>
<p><i>&quot;reworked_dir&quot;</i><i></i></p>

<pre>  my $reworked_dir = $target-&gt;reworked_dir;
</pre>
<p>The path to the reworked directory of the project. This directory contains subdirectories for reworked deploy, revert, and verify scripts. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--dir reworked_dir=$reworked_dir&quot;</li> <li>&quot;target.$name.reworked_dir&quot;</li> <li>&quot;engine.$engine.reworked_dir&quot;</li> <li>&quot;core.reworked_dir&quot;</li> <li>$top_dir</li>
</ul>
<p><i>&quot;reworked_deploy_dir&quot;</i><i></i></p>

<pre>  my $reworked_deploy_dir = $target-&gt;reworked_deploy_dir;
</pre>
<p>The path to the reworked deploy directory of the project. This directory contains all of the reworked deploy scripts referenced by changes in the &quot;plan_file&quot;. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--dir reworked_deploy_dir=$reworked_deploy_dir&quot;</li> <li>&quot;target.$name.reworked_deploy_dir&quot;</li> <li>&quot;engine.$engine.reworked_deploy_dir&quot;</li> <li>&quot;core.reworked_deploy_dir&quot;</li> <li><i>&quot;$reworked_dir/reworked_deploy&quot;</i><i></i></li>
</ul>
<p><i>&quot;reworked_revert_dir&quot;</i><i></i></p>

<pre>  my $reworked_revert_dir = $target-&gt;reworked_revert_dir;
</pre>
<p>The path to the reworked revert directory of the project. This directory contains all of the reworked revert scripts referenced by changes the &quot;plan_file&quot;. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--dir reworked_revert_dir=$reworked_revert_dir&quot;</li> <li>&quot;target.$name.reworked_revert_dir&quot;</li> <li>&quot;engine.$engine.reworked_revert_dir&quot;</li> <li>&quot;core.reworked_revert_dir&quot;</li> <li><i>&quot;$reworked_dir/reworked_revert&quot;</i><i></i></li>
</ul>
<p><i>&quot;reworked_verify_dir&quot;</i><i></i></p>

<pre>  my $reworked_verify_dir = $target-&gt;reworked_verify_dir;
</pre>
<p>The path to the reworked verify directory of the project. This directory contains all of the reworked verify scripts referenced by changes in the &quot;plan_file&quot;. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--dir reworked_verify_dir=$reworked_verify_dir&quot;</li> <li>&quot;target.$name.reworked_verify_dir&quot;</li> <li>&quot;engine.$engine.reworked_verify_dir&quot;</li> <li>&quot;core.reworked_verify_dir&quot;</li> <li><i>&quot;$reworked_dir/reworked_verify&quot;</i><i></i></li>
</ul>
<p><i>&quot;extension&quot;</i><i></i></p>

<pre>  my $extension = $target-&gt;extension;
</pre>
<p>The file name extension to append to change names to create script file names. The value comes from one of these options, searched in this order:</p>
<ul> <li>&quot;--extension&quot;</li> <li>&quot;target.$name.extension&quot;</li> <li>&quot;engine.$engine.extension&quot;</li> <li>&quot;core.extension&quot;</li> <li>&quot;sql&quot;</li>
</ul>
<p><i>&quot;variables&quot;</i><i></i></p>

<pre>  my $variables = $target-&gt;variables;
</pre>
<p>The database variables to use in change scripts. The value are merged from these options, in this order:</p>
<ul> <li>&quot;target.$name.variables&quot;</li> <li>&quot;engine.$engine.variables&quot;</li>
</ul>
<p>The &quot;core.variables&quot; configuration is not read, because command-specific configurations, such as &quot;deploy.variables&quot; and &quot;revert.variables&quot; take priority. The command themselves therefore pass them to the engine in the proper priority order.</p>
<p><i>&quot;engine_key&quot;</i><i></i></p>

<pre>  my $key = $target-&gt;engine_key;
</pre>
<p>The key defining which engine to use. This value defines the class loaded by &quot;engine&quot;. Convenience method for &quot;$target-&gt;uri-&gt;canonical_engine&quot;.</p>
<p><i>&quot;dsn&quot;</i><i></i></p>

<pre>  my $dsn = $target-&gt;dsn;
</pre>
<p>The DSN to use when connecting to the target via the DBI. Convenience method for &quot;$target-&gt;uri-&gt;dbi_dsn&quot;.</p>
<p><i>&quot;username&quot;</i><i></i></p>

<pre>  my $username = $target-&gt;username;
</pre>
<p>The username to use when connecting to the target via the DBI. Convenience method for &quot;$target-&gt;uri-&gt;user&quot;.</p>
<p><i>&quot;password&quot;</i><i></i></p>

<pre>  my $password = $target-&gt;password;
</pre>
<p>The password to use when connecting to the target via the DBI. Convenience method for &quot;$target-&gt;uri-&gt;password&quot;.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
