---
title: "Catalyst::Plugin::ConfigLoader(3)"
name: "catalyst-plugin-configloader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-configloader/"
description: "Catalyst::Plugin::ConfigLoader – Load config files of various types"
---

<p>Catalyst::Plugin::ConfigLoader – Load config files of various types</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    # ConfigLoader should be first in your list so
    # other plugins can get the config information
    use Catalyst qw( ConfigLoader ... );
    # by default myapp.* will be loaded
    # you can specify a file if you'd like
    __PACKAGE__-&gt;config( 'Plugin::ConfigLoader' =&gt; { file =&gt; 'config.yaml' } );</code></pre><p>In the file, assuming it's in YAML format:</p><pre><code>    foo: bar</code></pre><p>Accessible through the context object, or the class itself</p><pre><code>    $c-&gt;config-&gt;{foo}    # bar
    MyApp-&gt;config-&gt;{foo} # bar</code></pre><h2>DESCRIPTION</h2>
<p>This module will attempt to load find and load a configuration file of various types. Currently it supports YAML, JSON, XML, INI and Perl formats. Special configuration for a particular driver format can be stored in &quot;MyApp-&gt;config-&gt;{ 'Plugin::ConfigLoader' }-&gt;{ driver }&quot;. For example, to pass arguments to Config::General, use the following:</p>

<pre>    __PACKAGE__-&gt;config( 'Plugin::ConfigLoader' =&gt; {
        driver =&gt; {
            'General' =&gt; { -LowerCaseNames =&gt; 1 }
        }
    } );
</pre>
<p>See Config::Any's &quot;driver_args&quot; parameter for more information.</p>
<p>To support the distinction between development and production environments, this module will also attemp to load a local config (e.g. <i>myapp_local.yaml</i>) which will override any duplicate settings. See &quot;get_config_local_suffix&quot; for details on how this is configured.</p> <h2>METHODS</h2> <h3>setup( )</h3>
<p>This method is automatically called by Catalyst's setup routine. It will attempt to use each plugin and, once a file has been successfully loaded, set the &quot;config()&quot; section.</p> <h3>load_config</h3>
<p>This method handles loading the configuration data into the Catalyst context object. It does not return a value.</p> <h3>find_files</h3>
<p>This method determines the potential file paths to be used for config loading. It returns an array of paths (up to the filename less the extension) to pass to Config::Any for loading.</p> <h3>get_config_path</h3>
<p>This method determines the path, filename prefix and file extension to be used for config loading. It returns the path (up to the filename less the extension) to check and the specific extension to use (if it was specified).</p>
<p>The order of preference is specified as:</p>
<ul> <li>$ENV{ MYAPP_CONFIG }</li> <li>$ENV{ CATALYST_CONFIG }</li> <li>&quot;$c-&gt;config-&gt;{ 'Plugin::ConfigLoader' }-&gt;{ file }&quot;</li> <li>&quot;$c-&gt;path_to( $application_prefix )&quot;</li>
</ul>
<p>If either of the first two user-specified options are directories, the application prefix will be added on to the end of the path.</p> <h3>get_config_local_suffix</h3>
<p>Determines the suffix of files used to override the main config. By default this value is &quot;local&quot;, which will load &quot;myapp_local.conf&quot;. The suffix can be specified in the following order of preference:</p>
<ul> <li>$ENV{ MYAPP_CONFIG_LOCAL_SUFFIX }</li> <li>$ENV{ CATALYST_CONFIG_LOCAL_SUFFIX }</li> <li>&quot;$c-&gt;config-&gt;{ 'Plugin::ConfigLoader' }-&gt;{ config_local_suffix }&quot;</li>
</ul>
<p>The first one of these values found replaces the default of &quot;local&quot; in the name of the local config file to be loaded.</p>
<p>For example, if  $ENV{ MYAPP_CONFIG_LOCAL_SUFFIX } is set to &quot;testing&quot;, ConfigLoader will try and load <i>myapp_testing.conf</i> instead of <i>myapp_local.conf</i>.</p> <h3>finalize_config</h3>
<p>This method is called after the config file is loaded. It can be used to implement tuning of config values that can only be done at runtime. If you need to do this to properly configure any plugins, it's important to load ConfigLoader before them. ConfigLoader provides a default &quot;finalize_config&quot; method which walks through the loaded config hash and calls the config_substitutions method on any string.</p> <h3>config_substitutions( $value )</h3>
<p>This method substitutes macros found with calls to a function. There are a number of default macros:</p>
<ul> <li>&quot;__HOME__&quot; - replaced with &quot;$c-&gt;path_to('')&quot;</li> <li>&quot;__ENV(foo)__&quot; - replaced with the value of $ENV{foo}</li> <li>&quot;__path_to(foo/bar)__&quot; - replaced with &quot;$c-&gt;path_to('foo/bar')&quot;</li> <li>&quot;__literal(__FOO__)__&quot; - leaves __FOO__ alone (allows you to use &quot;__DATA__&quot; as a config value, for example)</li>
</ul>
<p>The parameter list is split on comma (&quot;,&quot;). You can override this method to do your own string munging, or you can define your own macros in &quot;MyApp-&gt;config-&gt;{ 'Plugin::ConfigLoader' }-&gt;{ substitutions }&quot;. Example:</p>

<pre>    MyApp-&gt;config-&gt;{ 'Plugin::ConfigLoader' }-&gt;{ substitutions } = {
        baz =&gt; sub { my $c = shift; qux( @_ ); }
    }
</pre>
<p>The above will respond to &quot;__baz(x,y)__&quot; in config strings.</p> <h2>AUTHOR</h2>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>The following people have generously donated their time to the development of this module:</p>
<ul> <li>Joel Bernstein &lt;rataxis@cpan.org&gt; - Rewrite to use Config::Any</li> <li>David Kamholz &lt;dkamholz@cpan.org&gt; - Data::Visitor integration</li> <li>Stuart Watt - Addition of ENV macro.</li>
</ul>
<p>Work to this module has been generously sponsored by:</p>
<dl> 
<dt>•</dt> 
<dd>Portugal Telecom &lt;http://www.sapo.pt/&gt; - Work done by Joel Bernstein</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2010 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Catalyst</li> <li>Catalyst::Plugin::ConfigLoader::Manual</li> <li>Config::Any</li>
</ul>
