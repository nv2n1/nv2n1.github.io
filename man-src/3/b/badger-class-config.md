---
title: "Badger::Class::Config(3)"
name: "badger-class-config"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-class-config/"
description: "Badger::Class::Config – class mixin for configuration"
---

<p>Badger::Class::Config – class mixin for configuration</p> <h2>SYNOPSIS</h2>
<pre><code>    package Your::Module;
    # via Badger::Class
    use Badger::Class
        base      =&gt; 'Badger::Base',
        accessors =&gt; 'foo bar baz wig woot toot zoot zang',
        config    =&gt; [
            'foo',                      # optional item
            'bar!',                     # mandatory item
            'baz=42',                   # item with default
            'wig|wam|bam',              # item with aliases
            'woot|pkg:WOOT',            # fallback to $WOOT pkg var
            'toot|class:WOOT',          # fallback to $WOOT class var
            'zoot|method:ZOOT',         # fallback to ZOOT() method/constant
            'zing|zang|pkg:ZING=99',    # combination of above
        ];
    sub init {
        my ($self, $config) = @_;
        # call the configure() method provided by the above
        $self-&gt;configure($config);
        return $self;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class mixin module allows you to define configuration parameters for an object class. It exports a <b>configure()</b> method which can be used to initialise your object instances.</p>
<p>Please note that the scope of this module is intentionally limited at present. It should be considered experimental and subject to change.</p> <h3>Configuration Options</h3>
<p>Configuration options for a module can be defined as import options to &quot;Badger::Class::Config&quot;.</p>

<pre>    package Your::Module;
    use base 'Badger::Base';
    use Badger::Class::Config 'foo', 'bar';
</pre>
<p>For convenience, multiple items can be specified in a single whitespace delimited string.</p>

<pre>    use Badger::Class::Config 'foo bar';
</pre>
<p>More complex configurations can be specified using list and hash references, but we'll keep things simple for now.</p>
<p>Using the module as shown here has two immediate effects. The first is that the $CONFIG_SCHEMA package variable will be defined in &quot;Your::Module&quot; containing a reference to the configuration schema for your module. This schema contains information about the configuration items which in this example are &quot;foo&quot; and &quot;bar&quot;. The second effect is to define a <b>configure()</b> method which uses this schema to configure your object using the configuration options passed to the constructor method. You can call this method from your <b>init()</b> method (if you're using Badger::Base) or from your own construction or initialisation methods.</p>

<pre>    sub init {
        my ($self, $config) = @_;
        $self-&gt;configure($config);
        return $self;
    }
</pre>
<p>The <b>configure()</b> method is intentionally simple, although flexible. It doesn't attempt to assert that any configuration items are of the correct type or validate the values in any way. If the relevant values are defined in the $config hash then they will be copied into $self. Otherwise they are ignored.</p>
<p>If a configuration item is mandatory then add a &quot;!&quot; at the end of the name. If no value is defined for this item then the <b>configure()</b> method will throw an exception.</p>

<pre>    use Badger::Class::Config 'foo! bar!';      # mandatory items
</pre>
<p>A default value can be provided using &quot;=&quot;;</p>

<pre>    use Badger::Class::Config 'foo=10 bar=20';  # default values
</pre>
<p>Aliases for the configuration item can be provided using &quot;|&quot;</p>

<pre>    use Badger::Class::Config 'foo|Foo|FOO';    # aliases for 'foo'
</pre>
<p>As well as looking for items in the $config hash array, you can search for package variables (in the current package), class variables (in the current package or those of all base class), environment variables, and call object methods.</p>

<pre>    use Badger::Class::Config
        'foo|pkg:FOO',                  # fallback to $FOO package var
        'bar|class:BAR',                # fallback to $BAR class var
        'baz|env:BAZ',                  # fallback to $BAZ environment var
        'bam|method:BAM';               # fallback to BAM() method
        'wam|target:slam';              # fallback to $target-&gt;{ slam }
</pre>
<p>Bear in mind that Perl implements constants using subroutines. Thus, you can access a constant defined in a package/class by calling it as a method. So if you have a constant defined in the module that you want to use then specify it using the &quot;method:&quot; prefix.</p>
<p>TODO: more on that</p> <h3>Detailed Specification</h3>
<p>The syntax for defining configuration options described above is a short-cut to the more detailed specification used to generate a configuration scheme for the <b>configure()</b> method to use. You can use the more detailed specification if you prefer:</p>

<pre>    use Badger::Class::Config
        {
            foo =&gt; {
                required =&gt; 1,
                default  =&gt; 10,
                fallback =&gt; ['class:FOO', 'env:FOO'],
            },
            bar =&gt; {
                required =&gt; 1,
                default  =&gt; 20,
                fallback =&gt; ['class:BAR', 'env:BAR'],
            },
        };
</pre>
<p>You can mix and match simple and detailed specifications by specifying them as items in a list reference. Each configuration option should be defined as a separate item (i.e. you can't merge multiple items into a single whitespace delimited string). Simple definitions are specified using strings, complex definitions using hash reference. Note that the name of the option must be specified explicitly in the hash array when used this way.</p>

<pre>    use Badger::Class::Config
        [
            'foo|class:FOO!',
            {
                name     =&gt; 'bar',
                required =&gt; 1,
                default  =&gt; 20,
                fallback =&gt; ['class:BAR', 'env:BAR'],
            },
        ];
</pre> <h3>Badger::Class Hook</h3>
<p>The Badger::Class module implements a config hook which interfaces to this module. You can specify a single string to define multiple configuration items in one go:</p>

<pre>    use Badger::Class
        base   =&gt; 'Badger::Base',
        config =&gt; 'foo! bar=10 baz|class:BAZ=20';
</pre>
<p>Or a reference to a hash array or list containing individually defined configuration items.</p>

<pre>    use Badger::Class
        base   =&gt; 'Badger::Base',
        config =&gt; [
            'foo!',
            'bar=10',
            'baz|class:BAZ=20'
        ];
</pre> <h2>METHODS</h2> <h3><b>schema()</b></h3>
<p>This method is used internally to define a configuration schema. It exports it as the $CONFIG_SCHEMA package variable into the calling module.</p> <h3>configure($config,$target)</h3>
<p>This method is exported the calling module to perform the configuration process. It used the configuration schema stored in the $CONFIG_SCHEMA package variable by the <b>schema()</b> method. It is typically called from a construction or initialisation method.</p>
<p>The first argument should be a reference to a hash array of configuration options. The second should be a reference to a hash array or hash-based object into which the configuration values can be copied. If this is not specified then the method defaults to updating the $self object reference passed as the first implicit argument.</p>

<pre>    sub init {
        my ($self, $config) = @_;
        $self-&gt;configure($config);
        return $self;
    }
</pre> <h3><b>configure_pkg()</b></h3>
<p>This method is used internally to look up package variables for configuration options.</p> <h3><b>configure_class()</b></h3>
<p>This method is used internally to look up class variables for configuration options. Class variables are package variables in the current package or those of any of its base classes.</p> <h3><b>configure_env()</b></h3>
<p>This method is used internally to look up environment variables for configuration options.</p> <h3><b>configure_method()</b></h3>
<p>This method is used internally to call object methods to return default configuration values.</p> <h3><b>configure_target()</b></h3>
<p>This method is used internally to look inside the target object or hash array to return default configuration values.</p> <h3><b>fallback()</b></h3>
<p>This method is used internally to generate fallbacks for configuration values.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
