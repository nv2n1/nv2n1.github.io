---
title: "Config::Onion(3)"
name: "config-onion"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-onion/"
description: "Config::Onion – Layered configuration, because configs are like ogres"
---

<p>Config::Onion – Layered configuration, because configs are like ogres</p> <h2>VERSION</h2>
<p>version 1.007</p> <h2>SYNOPSIS</h2>
<pre><code>  my $cfg = Config::Onion-&gt;new;
  my $cfg = Config::Onion-&gt;set_default(db =&gt; {name =&gt; 'foo', password =&gt; 'bar'});
  my $cfg = Config::Onion-&gt;load('/etc/myapp', './myapp');
  my $cfg = Config::Onion-&gt;load('/etc/myapp', './myapp', {use_ext =&gt; 1, filter =&gt; \&amp;filter});
  my $cfg = Config::Onion-&gt;load_glob('./plugins/*');
  my $cfg = Config::Onion-&gt;load_glob('./plugins/*', {force_plugins =&gt; ['Config::Any::YAML']});
  $cfg-&gt;set_default(font =&gt; 'Comic Sans');
  $cfg-&gt;load('config');
  $cfg-&gt;load_glob('conf.d/myapp*');
  $cfg-&gt;set_override(font =&gt; 'Arial');
  my $dbname = $cfg-&gt;get-&gt;{db}{name};
  my $plain_hashref_conf = $cfg-&gt;get;
  my $dbpassword = $plain_hashref_conf-&gt;{db}{password};</code></pre><h2>DESCRIPTION</h2>
<p>All too often, configuration is not a universal or one-time thing, yet most configuration-handling treats it as such. Perhaps you can only load one config file. If you can load more than one, you often have to load all of them at the same time or each is stored completely independently, preventing one from being able to override another. Config::Onion changes that.</p>
<p>Config::Onion stores all configuration settings in four layers: Defaults, Main, Local, and Override. Each layer can be added to as many times as you like. Within each layer, settings which are given multiple times will take the last specified value, while those which are not repeated will remain untouched.</p>

<pre>  $cfg-&gt;set_default(name =&gt; 'Arthur Dent', location =&gt; 'Earth');
  $cfg-&gt;set_default(location =&gt; 'Magrathea');
  # In the Default layer, 'name' is still 'Arthur Dent', but 'location' has
  # been changed to 'Magrathea'.
</pre>
<p>Regardless of the order in which they are set, values in Main will always override values in the Default layer, the Local layer always overrides both Default and Main, and the Override layer overrides all the others.</p>
<p>The design intent for each layer is:</p>
<ul> <li>Default <p>Hardcoded default values to be used when no further configuration is present</p> </li> <li>Main <p>Values loaded from standard configuration files shipped with the application</p> </li> <li>Local <p>Values loaded from local configuration files which are kept separate to prevent them from being overwritten by application upgrades, etc.</p> </li> <li>Override <p>Settings provided at run-time which take precendence over all configuration files, such as settings provided via command line switches</p> </li>
</ul>
<p>If a higher-priority layer wishes to completely remove a hash entry made by a lower-priority layer (i.e., delete the hash key, not just set it to an empty value), it can do so by setting the value to &quot;!DELETE!&quot;. This only applies to hash entries, not array values, as the entire array already needs to be overwritten to make any changes to it. Also, if, for some reason, the configuration contains objects, the contents of those objects will be ignored for the sake of encapsulation. Only unblessed hashes are cleaned in this manner.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a new, empty configuration object.</p> <h3>load(@file_stems) =head2 load(@file\_stems, {...})</h3>
<p>Loads files matching the given stems using &quot;Config::Any-&gt;load_stems&quot; into the Main layer. Also concatenates &quot;.local&quot; to each stem and loads matching files into the Local layer. e.g., &quot;$cfg-&gt;load('myapp')&quot; would load &quot;myapp.yml&quot; into Main and &quot;myapp.local.js&quot; into Local. All filename extensions supported by &quot;Config::Any&quot; are recognized along with their corresponding formats.</p>
<p>An optional hash ref final argument can be provided to override the default option &quot;use_ext =&gt; 1&quot; passed to &quot;Config::Any&quot;. All options supported by &quot;Config::Any&quot; are supported except flatten_to_hash. See &quot;Config::Any-&gt;load_files&quot; documentation for available options.</p> <h3>load_glob(@globs) =head2 load_glob(@globs, {...})</h3>
<p>Uses the Perl &quot;glob&quot; function to expand each parameter into a list of filenames and loads each file using &quot;Config::Any&quot;. Files whose names contain the string &quot;.local.&quot; are loaded into the Local layer. All other files are loaded into the Main layer.</p>
<p>An optional hash ref final argument can be provided to override the default option &quot;use_ext =&gt; 1&quot; passed to &quot;Config::Any&quot;. All options supported by &quot;Config::Any&quot; are supported except flatten_to_hash. See &quot;Config::Any-&gt;load_files&quot; documentation for available options.</p> <h3>set_default([\%settings,...,] %settings)</h3> <h3>set_override([\%settings,...,] %settings)</h3>
<p>Imports %settings into the Default or Override layer. Accepts settings both as a plain hash and as hash references, but, if the two are mixed, all hash references must appear at the beginning of the parameter list, before any non-hashref settings.</p> <h2>PROPERTIES</h2> <h3>cfg</h3> <h3>get</h3>
<p>Returns the complete configuration as a hash reference.</p> <h3>default</h3> <h3>main</h3> <h3>local</h3> <h3>override</h3>
<p>These properties each return a single layer of the configuration. This is not likely to be useful other than for debugging. For most other purposes, you probably want to use &quot;get&quot; instead.</p> <h3>prefix_key</h3>
<p>If set, enables the Prefix Structures functionality described below when using the &quot;load&quot; or &quot;load_glob&quot; methods. The value of &quot;prefix_key&quot; specifies the name of the key under which the prefix structure may be found.</p>
<p>Default value is &quot;undef&quot;.</p> <h2>Prefix Structures</h2>
<p>If you find that your configuration structure is becoming unwieldy due to deeply-nested structures, you can define a file-specific &quot;prefix structure&quot; and all other settings within that file will be loaded as children of the prefix structure. For example, if your main program uses</p>

<pre>  $cfg = Config::Onion-&gt;new(prefix_key =&gt; '_prefix');
  $cfg-&gt;load(&quot;myapp/config&quot;);
</pre>
<p>and &quot;myapp/config.yml&quot; contains</p>

<pre>  _prefix:
    foo:
      bar:
  baz: 1
</pre>
<p>then $cfg will contain the configuration</p>

<pre>  foo:
    bar:
      baz: 1
</pre>
<p>Note that the top-level &quot;prefix_key&quot; is removed.</p>
<p>There are some limitations on the prefix structure, in order to keep it sane and deterministic. First, the prefix structure may only contain hashes. Second, each hash must contain exactly one key. Finally, the value associated with the final key must be left undefined.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests at &lt;https://github.com/dsheroh/Config-Onion/issues&gt;</p> <h2>AUTHOR</h2>
<p>Dave Sherohman &lt;dsheroh@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Lund University Library.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
