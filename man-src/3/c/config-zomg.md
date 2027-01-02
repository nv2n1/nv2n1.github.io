---
title: "Config::ZOMG(3)"
name: "config-zomg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-zomg/"
description: "Config::ZOMG – Yet Another Catalyst::Plugin::ConfigLoader-style layer over Config::Any"
---

<p>Config::ZOMG – Yet Another Catalyst::Plugin::ConfigLoader-style layer over Config::Any</p> <h2>VERSION</h2>
<p>version 1.000000</p> <h2>DESCRIPTION</h2>
<p>&quot;Config::ZOMG&quot; is a fork of Config::JFDI. It removes a couple of unusual features and passes the same tests three times faster than Config::JFDI.</p>
<p>&quot;Config::ZOMG&quot; is an implementation of Catalyst::Plugin::ConfigLoader that exists outside of Catalyst.</p>
<p>&quot;Config::ZOMG&quot; will scan a directory for files matching a certain name. If such a file is found which also matches an extension that Config::Any can read, then the configuration from that file will be loaded.</p>
<p>&quot;Config::ZOMG&quot; will also look for special files that end with a &quot;_local&quot; suffix. Files with this special suffix will take precedence over any other existing configuration file, if any. The precedence takes place by merging the local configuration with the &quot;standard&quot; configuration via Hash::Merge::Simple.</p>
<p>Finally you can override/modify the path search from outside your application, by setting the &quot;${NAME}_CONFIG&quot; variable outside your application (where $NAME is the uppercase version of what you passed to Config::ZOMG-&gt;new).</p> <h2>SYNPOSIS</h2>
<pre> use Config::ZOMG;
 my $config = Config::ZOMG-&gt;new(
   name =&gt; 'my_application',
   path =&gt; 'path/to/my/application',
 );
 my $config_hash = $config-&gt;load;
</pre>
<p>This will look for something like (depending on what Config::Any will find):</p>

<pre> path/to/my/application/my_application_local.{yml,yaml,cnf,conf,jsn,json,...}
</pre>
<p>and</p>

<pre> path/to/my/application/my_application.{yml,yaml,cnf,conf,jsn,json,...}
</pre>
<p>... and load the found configuration information appropiately, with &quot;_local&quot; taking precedence.</p>
<p>You can also specify a file directly:</p>

<pre> my $config = Config::ZOMG-&gt;new(file =&gt; '/path/to/my/application/my_application.cnf');
</pre>
<p>To later reload your configuration:</p>

<pre> $config-&gt;reload;
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre> $config = Config::ZOMG-&gt;new(...)
</pre>
<p>Returns a new &quot;Config::ZOMG&quot; object</p>
<p>You can configure the $config object by passing the following to new:</p>
<dl> 
<dt>name</dt> 
<dd>The name specifying the prefix of the configuration file to look for and the ENV variable to read. This can be a package name. In any case, :: will be substituted with _ in &quot;name&quot; and the result will be lowercased. To prevent modification of &quot;name&quot;, pass it in as a scalar reference.</dd> 
<dt>&quot;path&quot;</dt> 
<dd>The directory to search in</dd> 
<dt>&quot;file&quot;</dt> 
<dd>Directly read the configuration from this file. &quot;Config::Any&quot; must recognize the extension. Setting this will override &quot;path&quot;</dd> 
<dt>&quot;no_local&quot;</dt> 
<dd>Disable lookup of a local configuration. The &quot;local_suffix&quot; option will be ignored. Off by default</dd> 
<dt>&quot;local_suffix&quot;</dt> 
<dd>The suffix to match when looking for a local configuration. &quot;local&quot; by default</dd> 
<dt>&quot;no_env&quot;</dt> 
<dd>Set this to ignore ENV. &quot;env_lookup&quot; will be ignored. Off by default</dd> 
<dt>&quot;env_lookup&quot;</dt> 
<dd>Additional ENV to check if $ENV{&lt;NAME&gt;...} is not found</dd> 
<dt>&quot;driver&quot;</dt> 
<dd>A hash consisting of &quot;Config::&quot; driver information. This is passed directly through to &quot;Config::Any&quot;</dd> 
<dt>&quot;default&quot;</dt> 
<dd>A hash filled with default keys/values</dd>
</dl> <h3>open</h3>
<pre> $config_hash = Config::ZOMG-&gt;open( ... )
</pre>
<p>As an alternative way to load a config &quot;open&quot; will pass given arguments to &quot;new&quot; then attempt to do &quot;load&quot;</p>
<p>Unlike &quot;load&quot; if no configuration files are found &quot;open&quot; will return &quot;undef&quot; (or the empty list)</p>
<p>This is so you can do something like:</p>

<pre> my $config_hash = Config::ZOMG-&gt;open( '/path/to/application.cnf' )
   or die &quot;Couldn't find config file!&quot;
</pre>
<p>In scalar context &quot;open&quot; will return the config hash, <b>not</b> the config object. If you want the config object call &quot;open&quot; in list context:</p>

<pre>    my ($config_hash, $config) = Config::ZOMG-&gt;open( ... )
</pre>
<p>You can pass any arguments to &quot;open&quot; that you would to &quot;new&quot;</p> <h3>load</h3>
<pre> $config-&gt;load
</pre>
<p>Load a config as specified by &quot;new&quot; and &quot;ENV&quot; and return a hash</p>
<p>This will only load the configuration once, so it's safe to call multiple times without incurring any loading-time penalty</p> <h3>found</h3>
<pre> $config-&gt;found
</pre>
<p>Returns a list of files found</p>
<p>If the list is empty then no files were loaded/read</p> <h3>find</h3>
<pre>  $config-&gt;find
</pre>
<p>Returns a list of files that configuration will be loaded from. Use this method to check whether configuration files have changed, without actually reloading.</p> <h3>clone</h3>
<pre> $config-&gt;clone
</pre>
<p>Return a clone of the configuration hash using Clone</p>
<p>This will load the configuration first, if it hasn't already</p> <h3>reload</h3>
<pre> $config-&gt;reload
</pre>
<p>Reload the configuration, examining ENV and scanning the path anew</p>
<p>Returns a hash of the configuration</p> <h2>SEE ALSO</h2>
<p>Config::JFDI</p>
<p>Catalyst::Plugin::ConfigLoader</p>
<p>Config::Any</p>
<p>Catalyst</p>
<p>Config::Merge</p>
<p>Config::General</p> <h2>AUTHORS</h2>
<ul> <li>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</li> <li>Robert Krimen &lt;robertkrimen@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
