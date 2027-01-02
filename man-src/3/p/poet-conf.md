---
title: "Poet::Conf(3)"
name: "poet-conf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-conf/"
description: "Poet::Conf – Poet configuration"
---

<p>Poet::Conf -- Poet configuration</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a script...
    use Poet::Script qw($conf);
    # In a module...
    use Poet qw($conf);
    # $conf is automatically available in Mason components
    # then...
    my $value = $conf-&gt;get('key', 'default');
    my $value = $conf-&gt;get_or_die('key');
    my $listref = $conf-&gt;get_list('key', ['default']);
    my $hashref = $conf-&gt;get_hash('key', {'default' =&gt; 5});
    my $bool = $conf-&gt;get_boolean('key');
    my @keys = grep { /^foo\./ } $conf-&gt;get_keys;
    my $hash = $conf-&gt;as_hash;
    print $conf-&gt;as_string;
    { 
       my $lex = $conf-&gt;set_local({'key' =&gt; 'new_value'});
       # key has new_value inside this scope only
    }</code></pre><h2>DESCRIPTION</h2>
<p>The Poet::Conf object gives access to the current environment's configuration, read from configuration files in the conf/ subdirectory.</p> <h2>CONFIGURATION FILES</h2>
<p>Poet configuration files are found in the conf/ subdirectory of the environment root:</p>

<pre>  conf/
    global.cfg
    global/
      something.cfg
      something_else.cfg
      ...
    layer/
      development.cfg
      production.cfg
      ...
    local.cfg
  $ENV{POET_EXTRA_CONF_FILE}
</pre>
<p>The files are read and merged in the following order, with later files taking precedence over earlier files. None of the files have to exist except &quot;local.cfg&quot;.</p>
<ul> <li>&quot;global.cfg&quot; contains various settings for the environment, typically checked into version control. Having a single file is fine for a simple site and a single developer, but if this gets too unwieldy, see global/ below.</li> <li>The &quot;global/&quot; directory contains multiple .cfg files, all of which are read in alphabetical order. This is an alternative to &quot;global.cfg&quot; when the latter gets too crowded and you have multiple developers making simultaneous changes. It is an error for two global files to set the same key.</li> <li>The &quot;layer/&quot; directory contains version-controlled files specific to layers, e.g. &quot;development.cfg&quot; and &quot;production.cfg&quot;. Only one of these files will be active at a time, depending on the current layer (as set in &quot;local.cfg&quot;).</li> <li>&quot;local.cfg&quot; contains settings for this particular instance of the environment. It is not checked into version control. local.cfg must exist and must contain at least the layer, e.g.  <pre>    layer: development
    </pre> </li> <li>If $ENV{POET_EXTRA_CONF_FILE} is defined when configuration initializes, it is read as an extra conf file whose values override all others.</li>
</ul> <h2>CONFIGURATION FORMAT</h2>
<p>Basic conf file format is YAML &lt;http://www.yaml.org/&gt;, e.g.</p>

<pre>   cache:
     defaults:
       driver: Memcached
       servers: [&quot;10.0.0.15:11211&quot;, &quot;10.0.0.15:11212&quot;]
   log:
     defaults:
       level: info
       output: poet.log
       layout: &quot;%d{dd/MMM/yyyy:HH:mm:ss.SS} [%p] %c - %m - %F:%L - %P%n&quot;
</pre> <h3>Interpolation - referring to other entries</h3>
<p>Conf entries can refer to other entries via the syntax &quot;${key}&quot;. For example:</p>

<pre>   # conf file
   foo: 5
   bar: &quot;The number ${foo}&quot;
   baz: ${bar}00
   # then
   
   $conf-&gt;get('foo')
      =&gt; 5
   $conf-&gt;get('bar')
      =&gt; &quot;The number 5&quot;
   $conf-&gt;get('baz')
      =&gt; &quot;The number 500&quot;
</pre>
<p>The key must exist or a fatal error will occur.</p>
<p>There is a single built-in entry, &quot;root_dir&quot;, containing the root directory of the environment that you can use in other entries, e.g.</p>

<pre>   cache:
      defaults:
         driver: File
         root_dir: ${root_dir}/data/cache
</pre> <h3>Dot notation for hash access</h3>
<p>Conf entries can use dot (&quot;.&quot;) notation to refer to hash entries. e.g. this</p>

<pre>   foo.bar.baz: 5
</pre>
<p>is the same as</p>

<pre>   foo:
      bar:
         baz: 5
</pre>
<p>The dot notation is especially useful for <i>overriding</i> individual hash elements from higher precedence config files. For example, if in &quot;global/cache.cfg&quot; you have</p>

<pre>   cache:
      defaults:
         driver: File
         root_dir: $root/data/cache
         depth: 3
</pre>
<p>and in local.cfg you have</p>

<pre>    cache.defaults.depth: 2
</pre>
<p>then only &quot;depth&quot; will be overridden; the &quot;driver&quot; and &quot;root_dir&quot; will remain as they were set in &quot;global/cache.cfg&quot;. If instead local.cfg had</p>

<pre>   cache:
      defaults:
         depth: 3
</pre>
<p>then this would completely replace the entire hash under &quot;cache&quot;.</p> <h2>OBTAINING $conf SINGLETON</h2>
<p>In a script:</p>

<pre>    use Poet::Script qw($conf);
</pre>
<p>In a module:</p>

<pre>    use Poet qw($conf);
</pre>
<p>$conf is automatically available in components.</p>
<p>You can also get it via</p>

<pre>    my $conf = Poet::Environment-&gt;current_env-&gt;conf;
</pre> <h2>METHODS</h2> <h3>Methods for getting conf values</h3>
<dl> 
<dt>get (key[, default])</dt> 
<dd> <pre>    my $value = $conf-&gt;get('key' =&gt; 'default');
    </pre> <p>Get <i>key</i> from configuration. If <i>key</i> is unavailable, return the <i>default</i>, or undef if no default is given.</p> <p>The return value may be a scalar, list reference, or hash reference, though we recommend using &quot;get_list&quot; and &quot;get_hash&quot; if you expect a list or hash.</p> <p><i>key</i> can contain dot notation to refer to hash entries. e.g. these are equivalent:</p>  <pre>    $conf-&gt;get('foo.bar.baz');
    $conf-&gt;get_hash('foo')-&gt;{bar}-&gt;{baz};
    </pre> </dd> 
<dt>get_or_die (key)</dt> 
<dd> <pre>    my $value = $conf-&gt;get_or_die('key');
    </pre> <p>Get <i>key</i> from configuration. If <i>key</i> is unavailable, throw a fatal error.</p> </dd> 
<dt>get_list (key[, default])</dt> 
<dd> <pre>    my $listref = $conf-&gt;get_list('key', ['default']);
    </pre> <p>Get <i>key</i> from configuration. If the value is not a list reference, throw an error.</p> <p>If <i>key</i> is unavailable, return the <i>default</i>, or an empty list reference if no default is given.</p> </dd> 
<dt>get_hash (key[, default])</dt> 
<dd> <pre>    my $hashref = $conf-&gt;get_hash('key', {'default' =&gt; 5});
    </pre> <p>Get <i>key</i> from configuration. If the value is not a hash reference, throw an error.</p> <p>If <i>key</i> is unavailable, return the <i>default</i>, or an empty hash reference if no default is given.</p> </dd> 
<dt>get_boolean (key)</dt> 
<dd> <pre>    my $bool = $conf-&gt;get_boolean('key');
    </pre> <p>Get <i>key</i> from configuration. Return 1 if the value represents true (&quot;1&quot;, &quot;t&quot;, &quot;true&quot;, &quot;y&quot;, &quot;yes&quot;) and 0 if the value represents false (&quot;0&quot;, &quot;f&quot;, &quot;false&quot;, &quot;n&quot;, &quot;no&quot;) or is not present in configuration. These are case insensitive matches. Throws an error if there is a value that is a reference or does not match one of the valid options.</p> </dd> 
<dt>get_secure (key)</dt> 
<dd> <pre>    my $password = $conf-&gt;get_secure('secret_password');
    </pre> <p>Get <i>key</i> from a separate, non-version-controlled, secure config file; if it cannot be found, then fallback to normal config. Useful for passwords, encryption keys, etc. that might be ok in normal config on development, but ought to be secure on production.</p> <p>The location of the secure config file is determined by config entry conf.secure_conf_file; it defaults to &quot;conf/secure.cfg&quot;. The file is in plain YAML format, with no interpolation or dot notation.</p> </dd>
</dl> <h3>Other methods</h3>
<dl> 
<dt>layer</dt> 
<dd>Returns the current layer, as determined from &quot;local.cfg&quot;.</dd> 
<dt>is_development</dt> 
<dd>Boolean; returns true iff the current layer is 'development'.</dd> 
<dt>is_live</dt> 
<dd>Boolean; the opposte of &quot;is_development&quot;.</dd> 
<dt>get_keys</dt> 
<dd> <pre>    my @keys = sort $conf-&gt;get_keys;
    </pre> <p>Return a list of all keys in configuration.</p> </dd> 
<dt>as_hash</dt> 
<dd> <pre>    my $hash = $conf-&gt;as_hash;
    </pre> <p>Return a hash reference mapping keys to their value as returned by &quot;$conf-&gt;get&quot;.</p> </dd> 
<dt>as_string</dt> 
<dd> <pre>    print $conf-&gt;as_string;
    </pre> <p>Return a printable representation of the keys and values.</p> </dd> 
<dt>set_local</dt> 
<dd> <pre>    my $lex = $conf-&gt;set_local({key =&gt; 'value', ...});
    </pre> <p>Temporarily set each <i>key</i> to <i>value</i>. The original value will be restored when $lex goes out of scope.</p> <p>This is intended for specialized use in unit tests and development tools, NOT for production code. Setting and resetting of configuration values will make it much more difficult to read and debug code!</p> </dd> 
<dt>generate_dynamic_config</dt> 
<dd> <pre>    $conf-&gt;generate_dynamic_config();
    </pre> <p>This method can be used to dynamically generate configuration files for external software (e.g. Apache, nginx, logrotate). It uses MasonX::ProcessDir to process Mason templates in &quot;conf/dynamic&quot; and generate destination files in &quot;data/conf/dynamic&quot;.</p> <p>For example, if &quot;conf/dynamic/httpd.conf.mc&quot; contains an Apache configuration file with Mason dynamic elements, this method will generate a static configuration file in &quot;data/conf/dynamic/httpd.conf.mc&quot;, which you can then feed directly into Apache.</p> </dd>
</dl> <h2>MODIFIABLE METHODS</h2>
<p>These methods are not intended to be called externally, but may be useful to override or modify with method modifiers in subclasses. Their APIs will be kept as stable as possible.</p>
<dl> 
<dt>read_conf_data</dt> 
<dd>This is the main method that finds and parses conf files and returns a hash of conf keys to values. You can modify this to dynamically compute certain conf keys:  <pre>    override 'read_conf_data' =&gt; sub {
        my $hash = super();
        $hash-&gt;{complex_key} = ...;
        return $hash;
    };
    </pre> <p>or to completely override how Poet gets its configuration:</p>  <pre>    override 'read_conf_data' =&gt; sub {
        return {
           some_conf_key =&gt; 'some conf value',
           ...
        };
    };
    </pre> </dd> 
<dt>initial_conf_data</dt> 
<dd>Returns a hash with initial configuration data before any conf files have been merged in. By default, just contains  <pre>    ( root =&gt; '/path/to/root' )
    </pre> </dd> 
<dt>_build_layer</dt> 
<dd>Determines the current layer before &quot;read_conf&quot; is called. By default, looks for a &quot;layer&quot; key in &quot;local.cfg&quot;.</dd> 
<dt>_build_is_development</dt> 
<dd>Determines the value of &quot;is_development&quot;, and subsequently its opposite &quot;is_live&quot;. By default, true iff layer == 'development'.</dd> 
<dt>ordered_conf_files</dt> 
<dd>Returns a list of conf files to read in order from lowest to highest precedence. You can modify this to insert an additional file, e.g.  <pre>    override 'ordered_conf_files' =&gt; sub {
        my @list = super();
        return (@list, '/path/to/important.cfg');
    };
    </pre> </dd> 
<dt>read_conf_file ($file)</dt> 
<dd>Read a single conf <i></i><i>$file</i><i></i> and return its hash representation. You can modify this to use a conf format other than YAML, e.g.  <pre>    use Config::INI;
    override 'read_conf_file' =&gt; sub {
        my ($self, $file) = @_;
        return Config::INI::Reader-&gt;read_file($file);
    };
    </pre> </dd> 
<dt>merge_conf_data ($current_data, $new_data, $file)</dt> 
<dd>Merge <i></i><i>$new_data</i><i></i> from <i></i><i>$file</i><i></i> into <i></i><i>$current_data</i><i></i>. <i></i><i>$new_data</i><i></i> and <i></i><i>$current_data</i><i></i> are both hashrefs, and <i></i><i>$current_data</i><i></i> will be the empty hash for the first file. By default, this just uses Perl's built-in hash merging with values from <i></i><i>$new_data</i><i></i> taking precedence.</dd>
</dl> <h2>CREDITS</h2>
<p>The ideas of merging multiple conf files and variable interpolation came from YAML::AppConfig.</p> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
