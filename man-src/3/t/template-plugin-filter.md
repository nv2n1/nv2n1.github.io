---
title: "Template::Plugin::Filter(3)"
name: "template-plugin-filter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-filter/"
description: "Template::Plugin::Filter – Base class for plugin filters"
---

<p>Template::Plugin::Filter – Base class for plugin filters</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyOrg::Template::Plugin::MyFilter;
    use Template::Plugin::Filter;
    use base qw( Template::Plugin::Filter );
    sub filter {
        my ($self, $text) = @_;
        # ...mungify $text...
        return $text;
    }
    # now load it...
    [% USE MyFilter %]
    # ...and use the returned object as a filter
    [% FILTER $MyFilter %]
      ...
    [% END %]</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a base class for plugin filters. It hides the underlying complexity involved in creating and using filters that get defined and made available by loading a plugin.</p>
<p>To use the module, simply create your own plugin module that is inherited from the &quot;Template::Plugin::Filter&quot; class.</p>

<pre>    package MyOrg::Template::Plugin::MyFilter;
    use Template::Plugin::Filter;
    use base qw( Template::Plugin::Filter );
</pre>
<p>Then simply define your filter() method. When called, you get passed a reference to your plugin object ($self) and the text to be filtered.</p>

<pre>    sub filter {
        my ($self, $text) = @_;
        # ...mungify $text...
        return $text;
    }
</pre>
<p>To use your custom plugin, you have to make sure that the Template Toolkit knows about your plugin namespace.</p>

<pre>    my $tt2 = Template-&gt;new({
        PLUGIN_BASE =&gt; 'MyOrg::Template::Plugin',
    });
</pre>
<p>Or for individual plugins you can do it like this:</p>

<pre>    my $tt2 = Template-&gt;new({
        PLUGINS =&gt; {
            MyFilter =&gt; 'MyOrg::Template::Plugin::MyFilter',
        },
    });
</pre>
<p>Then you &quot;USE&quot; your plugin in the normal way.</p>

<pre>    [% USE MyFilter %]
</pre>
<p>The object returned is stored in the variable of the same name, '&quot;MyFilter&quot;'. When you come to use it as a &quot;FILTER&quot;, you should add a dollar prefix. This indicates that you want to use the filter stored in the variable '&quot;MyFilter&quot;' rather than the filter named '&quot;MyFilter&quot;', which is an entirely different thing (see later for information on defining filters by name).</p>

<pre>    [% FILTER $MyFilter %]
       ...text to be filtered...
    [% END %]
</pre>
<p>You can, of course, assign it to a different variable.</p>

<pre>    [% USE blat = MyFilter %]
    [% FILTER $blat %]
       ...text to be filtered...
    [% END %]
</pre>
<p>Any configuration parameters passed to the plugin constructor from the &quot;USE&quot; directive are stored internally in the object for inspection by the filter() method (or indeed any other method). Positional arguments are stored as a reference to a list in the &quot;_ARGS&quot; item while named configuration parameters are stored as a reference to a hash array in the &quot;_CONFIG&quot; item.</p>
<p>For example, loading a plugin as shown here:</p>

<pre>    [% USE blat = MyFilter 'foo' 'bar' baz = 'blam' %]
</pre>
<p>would allow the filter() method to do something like this:</p>

<pre>    sub filter {
        my ($self, $text) = @_;
        my $args = $self-&gt;{ _ARGS   };  # [ 'foo', 'bar' ]
        my $conf = $self-&gt;{ _CONFIG };  # { baz =&gt; 'blam' }
        # ...munge $text...
        return $text;
    }
</pre>
<p>By default, plugins derived from this module will create static filters. A static filter is created once when the plugin gets loaded via the &quot;USE&quot; directive and re-used for all subsequent &quot;FILTER&quot; operations. That means that any argument specified with the &quot;FILTER&quot; directive are ignored.</p>
<p>Dynamic filters, on the other hand, are re-created each time they are used by a &quot;FILTER&quot; directive. This allows them to act on any parameters passed from the &quot;FILTER&quot; directive and modify their behaviour accordingly.</p>
<p>There are two ways to create a dynamic filter. The first is to define a $DYNAMIC class variable set to a true value.</p>

<pre>    package MyOrg::Template::Plugin::MyFilter;
    use base 'Template::Plugin::Filter';
    our $DYNAMIC = 1;
</pre>
<p>The other way is to set the internal &quot;_DYNAMIC&quot; value within the init() method which gets called by the new() constructor.</p>

<pre>    sub init {
        my $self = shift;
        $self-&gt;{ _DYNAMIC } = 1;
        return $self;
    }
</pre>
<p>When this is set to a true value, the plugin will automatically create a dynamic filter. The outcome is that the filter() method will now also get passed a reference to an array of positional arguments and a reference to a hash array of named parameters.</p>
<p>So, using a plugin filter like this:</p>

<pre>    [% FILTER $blat 'foo' 'bar' baz = 'blam' %]
</pre>
<p>would allow the filter() method to work like this:</p>

<pre>    sub filter {
        my ($self, $text, $args, $conf) = @_;
        # $args = [ 'foo', 'bar' ]
        # $conf = { baz =&gt; 'blam' }
    }
</pre>
<p>In this case can pass parameters to both the USE and FILTER directives, so your <b>filter()</b> method should probably take that into account.</p>

<pre>    [% USE MyFilter 'foo' wiz =&gt; 'waz' %]
    [% FILTER $MyFilter 'bar' biz =&gt; 'baz' %]
       ...
    [% END %]
</pre>
<p>You can use the merge_args() and merge_config() methods to do a quick and easy job of merging the local (e.g. &quot;FILTER&quot;) parameters with the internal (e.g. &quot;USE&quot;) values and returning new sets of conglomerated data.</p>

<pre>    sub filter {
        my ($self, $text, $args, $conf) = @_;
        $args = $self-&gt;merge_args($args);
        $conf = $self-&gt;merge_config($conf);
        # $args = [ 'foo', 'bar' ]
        # $conf = { wiz =&gt; 'waz', biz =&gt; 'baz' }
        ...
    }
</pre>
<p>You can also have your plugin install itself as a named filter by calling the install_filter() method from the init() method. You should provide a name for the filter, something that you might like to make a configuration option.</p>

<pre>    sub init {
        my $self = shift;
        my $name = $self-&gt;{ _CONFIG }-&gt;{ name } || 'myfilter';
        $self-&gt;install_filter($name);
        return $self;
    }
</pre>
<p>This allows the plugin filter to be used as follows:</p>

<pre>    [% USE MyFilter %]
    [% FILTER myfilter %]
       ...
    [% END %]
</pre>
<p>or</p>

<pre>    [% USE MyFilter name = 'swipe' %]
    [% FILTER swipe %]
       ...
    [% END %]
</pre>
<p>Alternately, you can allow a filter name to be specified as the first positional argument.</p>

<pre>    sub init {
        my $self = shift;
        my $name = $self-&gt;{ _ARGS }-&gt;[0] || 'myfilter';
        $self-&gt;install_filter($name);
        return $self;
    }
    [% USE MyFilter 'swipe' %]
    [% FILTER swipe %]
       ...
    [% END %]
</pre> <h2>EXAMPLE</h2>
<p>Here's a complete example of a plugin filter module.</p>

<pre>    package My::Template::Plugin::Change;
    use Template::Plugin::Filter;
    use base qw( Template::Plugin::Filter );
    sub init {
        my $self = shift;
        $self-&gt;{ _DYNAMIC } = 1;
        # first arg can specify filter name
        $self-&gt;install_filter($self-&gt;{ _ARGS }-&gt;[0] || 'change');
        return $self;
    }
    sub filter {
        my ($self, $text, $args, $config) = @_;
        $config = $self-&gt;merge_config($config);
        my $regex = join('|', keys %$config);
        $text =~ s/($regex)/$config-&gt;{ $1 }/ge;
        return $text;
    }
    1;
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Template::Filters, Template::Manual::Filters</p>
