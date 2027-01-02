---
title: "Badger::Factory(3)"
name: "badger-factory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-factory/"
description: "Badger::Factory – base class factory module"
---

<p>Badger::Factory – base class factory module</p> <h2>SYNOPSIS</h2>
<p>This module is designed to be subclassed to create factory classes that automatically load modules and instantiate objects on demand.</p><pre><code>    package My::Widgets;
    use base 'Badger::Factory';
    # tell the base class factory what we create
    our $ITEM        = 'widget';
    our $ITEMS       = 'widgets';
    # define module search path for widgets
    our $WIDGET_PATH = ['My::Widget', 'Your::Widget'];
    # lookup table for any non-standard spellings/capitalisations/paths
    our $WIDGETS     = {
        url   =&gt; 'My::Widget::URL',       # non-standard capitalisation
        color =&gt; 'My::Widget::Colour',    # different spelling
        amp   =&gt; 'Nigels::Amplifier',     # different path
    };</code></pre><p>You can then use it like this:</p><pre><code>    use My::Widgets;
    # class methods (note: widget() is singular)
    $w = My::Widgets-&gt;widget( foo =&gt; { msg =&gt; 'Hello World' } );
    # same as:
    use My::Widget::Foo;
    $w = My::Widget::Foo({ msg =&gt; 'Hello World' });
    # add/update widgets lookup table (note: widgets() is plural)
    My::Widgets-&gt;widgets(
        extra =&gt; 'Another::Widget::Module',
        super =&gt; 'Golly::Gosh',
    );
    # now load and instantiate new widget modules
    $w = My::Widgets-&gt;widget( extra =&gt; { msg =&gt; 'Hello Badger' } );</code></pre><p>You can also create factory objects:</p><pre><code>    my $factory = My::Widgets-&gt;new(
        widget_path =&gt; ['His::Widget', 'Her::Widget'],
        widgets     =&gt; {
            extra =&gt; 'Another::Widget::Module',
            super =&gt; 'Golly::Gosh',
        }
    );
    $w = $factory-&gt;widget( foo =&gt; { msg =&gt; 'Hello World' } );</code></pre><p>The Badger::Factory::Class module can be used to simplify the process of defining factory subclasses.</p><pre><code>    package My::Widgets;
    use Badger::Factory::Class
        item    =&gt; 'widget',
        path    =&gt; 'My::Widget Your::Widget';
        widgets =&gt; {
            extra =&gt; 'Another::Widget::Module',
            super =&gt; 'Golly::Gosh',
        };</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a base class factory object for loading modules and instantiating objects on demand. It originated in the Template::Plugins module, evolved over time in various directions for other projects, and was eventually pulled back into line to become &quot;Badger::Factory&quot;.</p> <h3>Defining a Factory Module</h3>
<p>The &quot;Badger::Factory&quot; module isn't designed to be used by itself. Rather it should be used as a base class for your own factory modules. For example, suppose you have a project which has lots of &quot;My::Widget::*&quot; modules. You can define a factory for them like so:</p>

<pre>    package My::Widgets;
    use base 'Badger::Factory';
    our $ITEM           = 'widget';
    our $ITEMS          = 'widgets';
    our $WIDGET_PATH    = ['My::Widget', 'Your::Widget'];
    our $WIDGET_DEFAULT = 'foo';
    our $WIDGET_NAMES   = {
        html =&gt; 'HTML',
    };
    # lookup table for any non-standard spellings/capitalisations/paths
    our $WIDGETS     = {
        url   =&gt; 'My::Widget::URL',       # non-standard capitalisation
        color =&gt; 'My::Widget::Colour',    # different spelling
        amp   =&gt; 'Nigels::Amplifier',     # different path
    };
    1;
</pre>
<p>The $ITEM and $ITEMS package variables are used to define the singular and plural names of the items that the factory is responsible for. In this particular case, the $ITEMS declaration isn't strictly necessary because the module would correctly &quot;guess&quot; the plural name &quot;widgets&quot; from the singular &quot;widget&quot; defined in $ITEM. However, this is only provided as a convenience for those English words that pluralise regularly and shouldn't be relied upon to work all the time. See the <b>pluralise()</b> method in Badger::Utils for further information, and explicitly specify the plural in $ITEMS if you're in any doubt.</p>
<p>The $WIDGET_PATH is used to define one or more base module names under which your widgets are located. The name of this variable is derived from the upper case item name in $ITEM with &quot;_PATH&quot; appended. In this example, the factory will look for the &quot;Foo::Bar&quot; module as either &quot;My::Widget::Foo::Bar&quot; or &quot;Your::Widget::Foo::Bar&quot;.</p>
<p>The $WIDGET_DEFAULT specifies the default item name to use if a request is made for a module using an undefined or false name. If you don't specify any value for a default then it uses the literal string &quot;default&quot;. Adding a &quot;default&quot; entry to your $WIDGET_NAMES or $WIDGETS will have the same effect.</p>
<p>The $WIDGET_NAMES is used to define any additional name mappings. This is usually required to handle alternate spellings or unusual capitalisations that the default name mapping algorithm would get wrong. For example, a request for an &quot;html&quot; widget would look for &quot;My::Widget::Html&quot; or &quot;Your::Widget::Html&quot;. Adding a $WIDGET_MAP entry mapping &quot;html&quot; to &quot;HTML&quot; will instead send it looking for &quot;My::Widget::HTML&quot; or &quot;Your::Widget::HTML&quot;.</p>
<p>If you've got any widgets that aren't located in one of these locations, or if you want to provide some aliases to particular widgets then you can define them in the $WIDGETS package variable. The name of this variable is the upper case conversion of the value defined in the $ITEMS package variable.</p> <h3>Using Your Factory Module</h3>
<p>Now that you've define a factory module you can use it like this.</p>

<pre>    use My::Widgets;
    my $widgets = My::Widgets-&gt;new;
    my $foo_bar = $widgets-&gt;widget('Foo::Bar');
</pre>
<p>The widget() method is provided to load a widget module and instantiate a widget object.</p>
<p>The above example is equivalent to:</p>

<pre>    use My::Widget::Foo::Bar;
    my $foo_bar = My::Widget::Foo::Bar-&gt;new;
</pre>
<p>Although it's not <i>strictly</i> equivalent because the factory could just has easily have loaded it from &quot;Your::Widget::Foo::Bar&quot; in the case that &quot;My::Widget::Foo::Bar&quot; doesn't exist.</p>
<p>You can specify additional arguments that will be forwarded to the object constructor method.</p>

<pre>    my $foo_bar = $widgets-&gt;widget('Foo::Bar', x =&gt; 10, y =&gt; 20);
</pre>
<p>If you've specified a $WIDGET_DEFAULT for your factory then you can call the <b>widget()</b> method without any arguments to get the default object.</p>

<pre>    my $widget = $widgets-&gt;widget;
</pre>
<p>You can use the <b>default()</b> method to change the default module.</p>

<pre>    $widgets-&gt;default('bar');
</pre>
<p>The factory module can be customised using configuration parameters. For example, you can provide additional values for the &quot;widget_path&quot;, or define additional widgets:</p>

<pre>    my $widgets = My::Widgets-&gt;new(
        widget_path =&gt; ['His::Widget', 'Her::Widget'],
        widgets     =&gt; {
            extra =&gt; 'Another::Widget::Module',
            super =&gt; 'Golly::Gosh',
        }
    );
</pre>
<p>The factory module is an example of a <b>prototype()</b> module. This means that you can call the widget() method as a class method to save yourself of explicitly creating a factory object.</p>

<pre>    my $widget = My::Widgets-&gt;widget('Foo::Bar');
</pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor method to create a new factory module.</p>

<pre>    my $widgets = My::Widgets-&gt;new;
</pre> <h3>path($path)</h3>
<p>Used to get or set the factory module path.</p>

<pre>    my $path = $widgets-&gt;path;
    $widgets-&gt;path(['My::Widgets', 'Your::Widgets', 'Our::Widgets']);
</pre>
<p>Calling the method with arguments replaces any existing list.</p> <h3>names($names)</h3>
<p>Used to get or set the names mapping table.</p>

<pre>    my $names = $widgets-&gt;names;
    $widgets-&gt;names({ html =&gt; 'HTML' });
</pre>
<p>Calling the method with arguments replaces any existing names table.</p> <h3>default($name)</h3>
<p>Used to get or set a name for the default item name. The default value is the literal string &quot;default&quot;. This allows you to add a &quot;default&quot; entry to either your <b>names()</b> or <b>items()</b> and it will be located automatically.</p> <h3>items(%items)</h3>
<p>Used to fetch or update the lookup table for mapping names to modules.</p>

<pre>    my $items = $widgets-&gt;items;
    $widgets-&gt;items( foo =&gt; 'My::Plugin::Foo' );
</pre>
<p>Calling the method with arguments (named parameters or a hash reference) will add the new definitions into the existing table.</p>
<p>This method can also be aliased by the plural name defined in $ITEMS in your subclass module.</p>

<pre>    $widgets-&gt;widgets;
</pre> <h3>item($name,@args)</h3>
<p>Method to load a module and instantiate an object.</p>

<pre>    my $widget = $widgets-&gt;item('Foo');
</pre>
<p>Any additional arguments provided after the module name are forwarded to the object's new() constructor method.</p>

<pre>    my $widget = $widgets-&gt;item( Foo =&gt; 10, 20 );
</pre>
<p>This method can also be aliased by the singular name defined in $ITEM in your subclass module.</p>

<pre>    my $widget = $widgets-&gt;widget( Foo =&gt; 10, 20 );
</pre>
<p>The module name specified can be specified in lower case. The name is capitalised as a matter of course.</p>

<pre>    # same as Foo
    my $widget = $widgets-&gt;widget( foo =&gt; 10, 20 );
</pre>
<p>Multi-level names can be separated with dots rather than &quot;::&quot;. This is in keeping with the convention used in the Template Toolkit. Each element after a dot is capitalised.</p>

<pre>    # same as Foo::Bar
    my $widget = $widgets-&gt;widget( 'foo.bar' =&gt; 10, 20 );
</pre> <h2>INTERNAL METHODS</h2> <h3>type_args(@args)</h3>
<p>This method can be re-defined by a subclass to perform any pre-manipulation on the arguments passed to the <b>item()</b> method. The first argument is usually the type (i.e. name) of module requested, followed by any additional arguments for the object constructor.</p>

<pre>    my ($self, $type, @args) = @_;
</pre>
<p>The method should return them like so:</p>

<pre>    return ($type, @args);
</pre> <h3>find($type,\@args)</h3>
<p>This method is called to find and dynamically load a module if it doesn't already have an entry in the internal &quot;items&quot; table. It iterates through each of the base paths for the factory and calls the <b>load()</b> method to see if the module can be found under that prefix.</p> <h3>load(@module_names)</h3>
<p>This method is called to dynamically load a module. It iterates through each of the module name passed as arguments until it successfully loads one. At that point it returns the module name that was successfully loaded and ignores the remaining arguments. If none of the modules can be loaded then it returns &quot;undef&quot;</p> <h3>found($name,$item,\@args)</h3>
<p>This method is called when an item has been found, either in the internal &quot;items&quot; lookup table, or by a call to <b>find()</b>. The $item argument is usually a module name that is forwarded onto <b>found_module()</b>. However, it can also be a reference which will be forwarded onto one of the following methods depending on its type: <b>found_array()</b>, <b>found_hash()</b>, <b>found_scalar()</b>, <b>found_object()</b> (and in theory, found_regex(), found_glob() and maybe others, but they're not implemented).</p>
<p>The result returned by the appropriate found_XXXXX() method will then be forwarded onto the <b>result()</b> method. The method returns the result from the <b>result()</b> method.</p> <h3>found_module($module)</h3>
<p>This method is called when a requested item has been mapped to a module name. The module is loaded if necessary, then the <b>construct()</b> method is called to construct an object.</p> <h3>found_array(\@array)</h3>
<p>An entry in the &quot;items&quot; (aka &quot;widgets&quot; in our earlier example) table can be a reference to a list containing a module name and a separate class name.</p>

<pre>    my $widgets = My::Widgets-&gt;new(
        widgets =&gt; {
            wizbang =&gt; ['Wiz::Bang', 'Wiz::Bang::Bash'],
        },
    );
</pre>
<p>If the &quot;wizbang&quot; widget is requested from the &quot;My::Widgets&quot; factory in the example above, then the <b>found()</b> method will call found_array(), passing the array reference as an argument.</p>
<p>The module listed in the first element is loaded. The class name in the second element is then used to instantiate an object.</p> <h3>found_hash(\%hash)</h3>
<p>This method isn't implemented in the base class, but can be defined by subclasses to handle the case where a request is mapped to a hash reference.</p> <h3>found_scalar(\$scalar)</h3>
<p>This method isn't implemented in the base class, but can be defined by subclasses to handle the case where a request is mapped to a scalar reference.</p> <h3>found_object($object)</h3>
<p>This method isn't defined in the base class, but can be defined by subclasses to handle the case where a request is mapped to an existing object.</p> <h3>construct($name,$class,\@args)</h3>
<p>This method instantiates a $class object using the arguments provided. In the base class this method simply calls:</p>

<pre>    $class-&gt;new(@$args);
</pre> <h3>result($name,$result,\@args)</h3>
<p>This method is called at the end of a successful request after an object has been instantiated (or perhaps re-used from an internal cache). In the base class it simply returns $result but can be redefined in a subclass to do something more interesting.</p> <h3>module_names($type)</h3>
<p>This method performs the necessary mapping from a requested module name to its canonical form.</p> <h3>not_found($name,@args)</h3>
<p>This method is called when the requested item is not found. The method simply throws an error using the &quot;not_found&quot; message format. The method can be redefined in subclasses to perform additional fallback handing.</p> <h3>can($method)</h3>
<p>This method implements the magic to ensure that the item-specific accessor methods (e.g. widget()/widgets()) are generated on demand.</p> <h3>AUTOLOAD(@args)</h3>
<p>This implements the other bit of magic to generate the item-specific accessor methods on demand.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Factory::Class, Badger::Codecs.</p>
