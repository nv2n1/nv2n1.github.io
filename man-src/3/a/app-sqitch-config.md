---
title: "App::Sqitch::Config(3)"
name: "app-sqitch-config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-config/"
description: "App::Sqitch::Config – Sqitch configuration management"
---

<p>App::Sqitch::Config - Sqitch configuration management</p> <h2>Synopsis</h2>
<pre><code>  my $config = App::Sqitch::Config-&gt;new;
  say scalar $config-&gt;dump;</code></pre><h2>Description</h2>
<p>This class provides the interface to Sqitch configuration. It inherits from Config::GitLike, and therefore provides the complete interface of that module.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;home_dir&quot;</i><i></i></p>

<pre>  my $hd = App::Sqitch-&gt;home_dir;
</pre>
<p>Returns the likely path to the user's hone directory.</p>
<p><i>&quot;user_dir&quot;</i><i></i></p>
<p>Returns the path to the user configuration directory, which is <i>~/.sqitch/</i>.</p>
<p><i>&quot;system_dir&quot;</i><i></i></p>
<p>Returns the path to the system configuration directory, which is <i>$(prefix)/etc/sqitch/templates</i>. Call &quot;sqitch --etc-path&quot; to find out where, exactly (e.g., &quot;$(sqitch --etc-path)/sqitch.plan&quot;).</p> <h3>Instance Methods</h3>
<p><i>&quot;confname&quot;</i><i></i></p>
<p>Returns the configuration file base name, which is <i>sqitch.conf</i>.</p>
<p><i>&quot;system_file&quot;</i><i></i></p>
<p>Returns the path to the system configuration file. The value returned will be the contents of the $SQITCH_SYSTEM_CONFIG environment variable, if it's defined, or else <i>$(prefix)/etc/sqitch/templates</i>. Call &quot;sqitch --etc-path&quot; to find out where, exactly (e.g., &quot;$(sqitch --etc-path)/sqitch.plan&quot;).</p>
<p><i>&quot;global_file&quot;</i><i></i></p>
<p>An alias for system_file() for use by the parent class.</p>
<p><i>&quot;user_file&quot;</i><i></i></p>
<p>Returns the path to the user configuration file. The value returned will be the contents of the $SQITCH_USER_CONFIG environment variable, if it's defined, or else &quot;~/.sqitch/sqitch.conf&quot;.</p>
<p><i>&quot;local_file&quot;</i><i></i></p>
<p>Returns the path to the local configuration file, which is just <i>./sqitch.conf</i>, unless $SQITCH_CONFIG is set, in which case its value will be returned.</p>
<p><i>&quot;dir_file&quot;</i><i></i></p>
<p>An alias for local_file() for use by the parent class.</p>
<p><i>&quot;initialized&quot;</i><i></i></p>

<pre>  say 'Project not initialized' unless $config-&gt;initialized;
</pre>
<p>Returns true if the project configuration file was found, and false if it was not. Useful for detecting when a command has been run from a directory with no Sqitch configuration.</p>
<p><i>&quot;get_section&quot;</i><i></i></p>

<pre>  my $core = $config-&gt;get_section(section =&gt; 'core');
  my $pg   = $config-&gt;get_section(section =&gt; 'engine.pg');
</pre>
<p>Returns a hash reference containing only the keys within the specified section or subsection.</p>
<p><i>&quot;add_comment&quot;</i><i></i></p>
<p>Adds a comment to the configuration file.</p>
<p><i>&quot;initial_key&quot;</i><i></i></p>

<pre>  my $key = $config-&gt;initial_key($data_key);
</pre>
<p>Given the lowercase key from the loaded data, this method returns it in its original case. This is like &quot;original_key&quot;, only in the case where there are multiple keys (for multivalue keys), only the first key is returned.</p> <h2>See Also</h2>
<ul> <li>Config::GitLike</li> <li>App::Sqitch::Command::config</li> <li>sqitch-config</li>
</ul> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
