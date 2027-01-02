---
title: "Config::MVP::Slicer(3)"
name: "config-mvp-slicer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-slicer/"
description: "Config::MVP::Slicer – Extract embedded plugin config from parent config"
---

<p>Config::MVP::Slicer – Extract embedded plugin config from parent config</p> <h2>VERSION</h2>
<p>version 0.303</p> <h2>SYNOPSIS</h2>
<pre><code>  my $slicer = Config::MVP::Slicer-&gt;new({
    config =&gt; $parent-&gt;config,
  });
  # extract a hashref from the parent config without modifying the plugin
  my $plugin_config = $slicer-&gt;slice($plugin);
  # from plugin bundles:
  my $plugin_spec = ['Name', 'Package::Name', {default =&gt; 'config'}];
  # update the hashref
  $slicer-&gt;merge($plugin_spec);
  # with object instances:
  my $plugger = App::Plugin::Plugger-&gt;new({some =&gt; 'config'});
  # update 'rw' attributes
  $slicer-&gt;merge($plugger);</code></pre><h2>DESCRIPTION</h2>
<p>This can be used to extract embedded configurations for other plugins out of larger (parent) configurations.</p>
<p>A example where this can be useful is plugin bundles (see Config::MVP::Assembler::WithBundles).</p>
<p>A bundle loads other plugins with a default configuration that works most of the time, but sometimes you wish you could customize the configuration for one of those plugins without having to remove the plugin from the bundle and re-specify it separately.</p>

<pre>  # mvp config file
  [@MyBundle]
  Other::Plugin.setting = new value
</pre>
<p>Now you can accept customizations to plugins into your bundle config and separate them out using this module.</p> <h2>ATTRIBUTES</h2> <h3>config</h3>
<p>This is the main/parent configuration hashref that contains embedded plugin configurations.</p> <h3>match_name</h3>
<p>This is coderef that determines if a configuration line matches a plugin's name.</p>
<p>It can be customized by passing an alternate subroutine reference to the constructor.</p>
<p>The sub will receive two arguments:</p>
<ul> <li>The plugin name portion of the configuration line</li> <li>The name of the plugin being worked on (provided to &quot;slice&quot;, for instance).</li>
</ul>
<p>The default returns true if the current plugin name matches the name from the config line regardless of any leading &quot;@Bundle/&quot; prefixes in the plugin name (as this is a common convention for bundles).</p>
<p>Obviously if the &quot;@Bundle/&quot; prefix is specified in the configuration then it is required to be there for the default sub to match (but multiple other &quot;@Bundle/&quot; prefixes will be allowed before it).</p>

<pre>  # configuration line: &quot;Foo.attr = value&quot;
  $slicer-&gt;match_name(&quot;Foo&quot;, &quot;Foo&quot;);            # true
  $slicer-&gt;match_name(&quot;Foo&quot;, &quot;@Bar/Foo&quot;);       # true
  $slicer-&gt;match_name(&quot;Foo&quot;, &quot;Bar&quot;);            # false
  # configuration line: &quot;@Bar/Foo.attr = value&quot;
  $slicer-&gt;match_name(&quot;@Bar/Foo&quot;, &quot;Foo&quot;);           # false
  $slicer-&gt;match_name(&quot;@Bar/Foo&quot;, &quot;@Bar/Foo&quot;);      # true
  $slicer-&gt;match_name(&quot;@Bar/Foo&quot;, &quot;@Baz/@Bar/Foo&quot;); # true
  $slicer-&gt;match_name(&quot;@Bar/Foo&quot;, &quot;@Baz/Foo&quot;);      # false
</pre>
<p>Subclasses can define &quot;_build_match_name&quot; (which should return a &quot;sub&quot;) to overwrite the default.</p> <h3>match_package</h3>
<p>This works like &quot;match_name&quot; except that the configuration line is compared to the plugin's package (class).</p>
<p>The default returns true if the two values are equal and false otherwise.</p>
<p>If you want to match by package rather than name and you expand packages with (for example) a string prefix you may need to set this to something like:</p>

<pre>  match_package =&gt; sub { rewrite_prefix($_[0]) eq $_[1] }
</pre>
<p>Subclasses can define &quot;_build_match_package&quot; (which should return a &quot;sub&quot;) to overwrite the default.</p> <h3>prefix</h3>
<p>Regular expression that should match at the beginning of a key before the module name and attribute:</p>

<pre>  # prefix =&gt; 'dynamic\.'
  # { 'dynamic.Module::Name.attr' =&gt; 'value' }
</pre>
<p>This can be a string or a compiled regular expression (&quot;qr//&quot;).</p>
<p>The default is no prefix (empty string '').</p> <h3>separator</h3>
<p>A regular expression that will capture the package name in $1 and the attribute name in $2.</p>
<p>The default (&quot;(.+?)\.(.+?)&quot;) separates plugin name from attribute name with a dot:</p>

<pre>  'Module::Name.attribute'
  '-Plugin.attr'
</pre>
<p><b>NOTE</b>: The regexp should <b>not</b> be anchored since &quot;separator_regexp&quot; uses it as the middle piece of a larger regexp (to add &quot;prefix&quot; and the possible array bracket suffix). Also beware of using a regexp that greedily matches the array bracket suffix as that can confuse things as well.</p> <h2>METHODS</h2> <h3>separator_regexp</h3>
<p>Returns a compiled regular expression (&quot;qr//&quot;) combining &quot;prefix&quot;, &quot;separator&quot;, and the possible trailing array specification (&quot;\[.*?\]&quot;).</p> <h3>slice</h3>
<pre>  $slicer-&gt;slice($plugin);
</pre>
<p>Return a hashref of the config arguments for the plugin determined by $plugin.</p>
<p>This is a slice of the &quot;config&quot; attribute appropriate for the plugin passed to the method.</p>
<p>Starting with a config hashref of:</p>

<pre>  {
    'APlug:attr1'   =&gt; 'value1',
    'APlug:second'  =&gt; '2nd',
    'OtherPlug:attr =&gt; '0'
  }
</pre>
<p>Passing a plugin instance of 'APlug' (or an arrayref of &quot;['APlug', 'Full::Package::APlug', {}]&quot;) would return:</p>

<pre>  {
    'attr1'   =&gt; 'value1',
    'second'  =&gt; '2nd'
  }
</pre> <h3>merge</h3>
<pre>  $slicer-&gt;merge($plugin, \%opts);
</pre>
<p>Get the config slice (see &quot;slice&quot;), then attempt to merge it into the plugin.</p>
<p>If $plugin is an arrayref the hashref will be modified. If it is an object it's attributes should be writable ('rw').</p>
<p>This will append to array references if it was specified as an array or if a preexisting value is an arrayref.</p>
<p>Returns the modified $plugin for convenience.</p>
<p>Possible options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;slice&quot; - A hashref like that returned from &quot;slice&quot;. If not present, &quot;slice&quot; will be called.</dd>
</dl> <h3>plugin_info</h3>
<pre>  $slicer-&gt;plugin_info($plugin);
</pre>
<p>Used by other methods to normalize the information about a plugin. Returns a list of &quot;($name, $package, \%config)&quot;.</p>
<p>If $plugin is an arrayref it will simply dereference it. This can be useful for processing the results of plugin bundles.</p>
<p>If $plugin is an instance of a plugin that has a &quot;plugin_name&quot; method it will construct the list from that method, &quot;ref&quot;, and the instance itself.</p> <h2>CONFIGURATION SYNTAX</h2>
<p>Often configurations come from an &quot;ini&quot; file and look like this:</p>

<pre>  [PluginName]
  option = value
</pre>
<p>This gets converted to a hashref:</p>

<pre>  PluginName-&gt;new({ option =&gt; 'value' });
</pre>
<p>To embed configuration for other plugins:</p>

<pre>  [@BigBundle]
  bundle_option = value
  Bundled::Plugin.option = other value
</pre>
<p>The simple 'bundle_option' attribute is for @BigBundle, and the bundle can slice out the &quot;Bundled::Plugin&quot; configuration and merge it in to that plugin's configuration.</p>
<p>Prefixes can be used (see &quot;prefix&quot;). In this example the prefix is set as &quot;plug.&quot;.</p>

<pre>  [@Foo]
  plug.Bundled::Plugin.attr = value
</pre>
<p>Due to limitations of this dynamic passing of unknown options (otherwise known as a <i>hack</i>) values that are arrays cannot be declared ahead of time by the bundle. You can help out by specifying that an attribute should be an array:</p>

<pre>  [@Bar]
  Baz.quux[0] = part 1
  Baz.quux[1] = part 2
</pre>
<p>This is required because each line will end up in a hashref:</p>

<pre>  { &quot;quux[0]&quot; =&gt; &quot;part 1&quot;, &quot;quxx[1]&quot; =&gt; &quot;part 2&quot; }
</pre>
<p>The subscripts inside the brackets are used for sorting but otherwise ignored. The &quot;slice&quot; method will sort the keys (<b>alphabetically</b>) to produce:</p>

<pre>  { quux =&gt; [&quot;part 1&quot;, &quot;part 2&quot;] }
</pre>
<p>For simplicity the keys are sorted <b>alphabetically</b> because &quot;quux[1.9]&quot; and &quot;quux[1.10]&quot; probably won't sort the way you intended anyway, so just keep things simple:</p>

<pre>  [@Bundle]
  Plug.attr[0] = part 1
  Plug.attr[1] = part 2
  Plug.other[09] = part 1
  Plug.other[10] = part 2
  Plug.alpha[a] = part 1
  Plug.alpha[b] = part 2
  Plug.alpha[bc] = part 3
  Plug.single[] = subscript not required; only used for sorting
</pre> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Config::MVP::Slicer
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<dl> 
<dt>•</dt> 
<dd>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://metacpan.org/release/Config-MVP-Slicer&gt;</p> </dd>
</dl> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-config-mvp-slicer at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Config-MVP-Slicer&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>&lt;https://github.com/rwstauner/Config-MVP-Slicer&gt;</p>

<pre>  git clone https://github.com/rwstauner/Config-MVP-Slicer.git
</pre> <h2>AUTHOR</h2>
<p>Randy Stauner &lt;rwstauner@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Randy Stauner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
