---
title: "App::Sqitch::Command::config(3)"
name: "app-sqitch-command-config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-config/"
description: "App::Sqitch::Command::config – Get and set local, user, or system Sqitch options"
---

<p>App::Sqitch::Command::config - Get and set local, user, or system Sqitch options</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::config-&gt;new(\%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>You can query/set/replace/unset Sqitch options with this command. The name is actually the section and the key separated by a dot, and the value will be escaped.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::config-&gt;options;
</pre>
<p>Returns a list of Getopt::Long option specifications for the command-line options for the &quot;config&quot; command.</p>
<p><i>&quot;configure&quot;</i><i></i></p>

<pre>  my $params = App::Sqitch::Command::config-&gt;configure(
      $config,
      $options,
  );
</pre>
<p>Processes the configuration and command options and returns a hash suitable for the constructor. Exits with an error on option specification errors.</p> <h3>Constructor</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $config = App::Sqitch::Command::config-&gt;new($params);
</pre>
<p>Creates and returns a new &quot;config&quot; command object. The supported parameters include:</p>
<dl> 
<dt>&quot;sqitch&quot;</dt> 
<dd>The core Sqitch object.</dd> 
<dt>&quot;file&quot;</dt> 
<dd>Configuration file to read from and write to.</dd> 
<dt>&quot;action&quot;</dt> 
<dd>The action to be executed. May be one of:</dd>
</dl> <ul> <li>&quot;get&quot;</li> <li>&quot;get-all&quot;</li> <li>&quot;get-regexp&quot;</li> <li>&quot;set&quot;</li> <li>&quot;add&quot;</li> <li>&quot;replace-all&quot;</li> <li>&quot;unset&quot;</li> <li>&quot;unset-all&quot;</li> <li>&quot;list&quot;</li> <li>&quot;edit&quot;</li> <li>&quot;rename-section&quot;</li> <li>&quot;remove-section&quot;</li>
</ul> <p>If not specified, the action taken by execute() will depend on the number of arguments passed to it. If only one, the action will be &quot;get&quot;. If two or more, the action will be &quot;set&quot;.</p> <dl> 
<dt>&quot;context&quot;</dt> 
<dd>The configuration file context. Must be one of:</dd>
</dl> <ul> <li>&quot;local&quot;</li> <li>&quot;user&quot;</li> <li>&quot;system&quot;</li>
</ul> 
<dl> 
<dt>&quot;type&quot;</dt> 
<dd>The type to cast a value to be set to or fetched as. May be one of:</dd>
</dl> <ul> <li>&quot;bool&quot;</li> <li>&quot;int&quot;</li> <li>&quot;num&quot;</li> <li>&quot;bool-or-int&quot;</li>
</ul> <p>If not specified or &quot;undef&quot;, no casting will be performed.</p> <h3>Instance Methods</h3>
<p>These methods are mainly provided as utilities for the command subclasses to use.</p>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $config-&gt;execute($property, $value);
</pre>
<p>Executes the config command. Pass the name of the property and the value to be assigned to it, if applicable.</p>
<p><i>&quot;get&quot;</i><i></i></p>

<pre>  $config-&gt;get($key);
  $config-&gt;get($key, $regex);
</pre>
<p>Emits the value for the specified key. The optional second argument is a regular expression that the value to be returned must match. Exits with an error if the is more than one value for the specified key, or if the key does not exist.</p>
<p><i>&quot;get_all&quot;</i><i></i></p>

<pre>  $config-&gt;get_all($key);
  $config-&gt;get_all($key, $regex);
</pre>
<p>Like get(), but emits all of the values for the given key, rather then exiting with an error when there is more than one value.</p>
<p><i>&quot;get_regex&quot;</i><i></i></p>

<pre>  $config-&gt;get_regex($key);
  $config-&gt;get_regex($key, $regex);
</pre>
<p>Like get_all(), but the first parameter is a regular expression that will be matched against all keys.</p>
<p><i>&quot;set&quot;</i><i></i></p>

<pre>  $config-&gt;set($key, $value);
  $config-&gt;set($key, $value, $regex);
</pre>
<p>Sets the value for a key. Exits with an error if the key already exists and has multiple values.</p>
<p><i>&quot;add&quot;</i><i></i></p>

<pre>  $config-&gt;add($key, $value);
</pre>
<p>Adds a value for a key. If the key already exists, the value will be added as an additional value.</p>
<p><i>&quot;replace_all&quot;</i><i></i></p>

<pre>  $config-&gt;replace_all($key, $value);
  $config-&gt;replace_all($key, $value, $regex);
</pre>
<p>Replace all matching values.</p>
<p><i>&quot;unset&quot;</i><i></i></p>

<pre>  $config-&gt;unset($key);
  $config-&gt;unset($key, $regex);
</pre>
<p>Unsets a key. If the optional second argument is passed, the key will be unset only if the value matches the regular expression. If the key has multiple values, unset() will exit with an error.</p>
<p><i>&quot;unset_all&quot;</i><i></i></p>

<pre>  $config-&gt;unset_all($key);
  $config-&gt;unset_all($key, $regex);
</pre>
<p>Like unset(), but will not exit with an error if the key has multiple values.</p>
<p><i>&quot;rename_section&quot;</i><i></i></p>

<pre>  $config-&gt;rename_section($old_name, $new_name);
</pre>
<p>Renames a section. Exits with an error if the section does not exist or if either name is not a valid section name.</p>
<p><i>&quot;remove_section&quot;</i><i></i></p>

<pre>  $config-&gt;remove_section($section);
</pre>
<p>Removes a section. Exits with an error if the section does not exist.</p>
<p><i>&quot;list&quot;</i><i></i></p>

<pre>  $config-&gt;list;
</pre>
<p>Lists all of the values in the configuration. If the context is &quot;local&quot;, &quot;user&quot;, or &quot;system&quot;, only the settings set for that context will be emitted. Otherwise, all settings will be listed.</p>
<p><i>&quot;edit&quot;</i><i></i></p>

<pre>  $config-&gt;edit;
</pre>
<p>Opens the context-specific configuration file in a text editor for direct editing. If no context is specified, the local config file will be opened. The editor is determined by &quot;editor&quot; in Sqitch.</p> <h3>Instance Accessors</h3>
<p><i>&quot;file&quot;</i><i></i></p>

<pre>  my $file_name = $config-&gt;file;
</pre>
<p>Returns the path to the configuration file to be acted upon. If the context is &quot;system&quot;, then the value returned is &quot;$($etc_prefix)/sqitch.conf&quot;. If the context is &quot;user&quot;, then the value returned is &quot;~/.sqitch/sqitch.conf&quot;. Otherwise, the default is <i>./sqitch.conf</i>.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-config</dt> 
<dd>Help for the &quot;config&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
