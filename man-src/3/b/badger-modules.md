---
title: "Badger::Modules(3)"
name: "badger-modules"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-modules/"
description: "Badger::Modules – a module for loading modules"
---

<p>Badger::Modules – a module for loading modules</p> <h2>SYNOPSIS</h2>
<h3>Example 1 - using a Badger::Modules object</h3><pre><code>    use Badger::Modules;
    
    my $modules = Badger::Modules-&gt;new( 
        path =&gt; ['My::Example','Your::Example'],
    );
    
    # load either My::Example::Foo or Your::Example::Foo
    my $foo_module = $modules-&gt;module('foo');
    
    # module() returns the module (class) name that was loaded
    my $foo_object = $foo_module-&gt;new;</code></pre><h3>Example 2 - creating a Badger::Modules subclass</h3><pre><code>    package My::Project::Modules;
    use base 'Badger::Modules';
    our $PATH = 'My::Project';      # or a list reference
    1;</code></pre><h3>Example 3 - using the Badger::Modules subclass</h3><pre><code>    use My::Project::Modules;
    # either by creating an object...
    my $modules = My::Project::Modules-&gt;new;
    my $module  = $modules-&gt;module('foo')
        || die $modules-&gt;reason;
    
    # ...or by calling class methods
    my $module  = My::Project::Modules-&gt;module('foo')
        || die $modules-&gt;reason;</code></pre><h3>Example 4 - pre-loading modules (TODO)</h3><pre><code>    # This doesn't work yet
    use My::Project::Module
        preload =&gt; 'foo bar baz';</code></pre><h3>Example 4 - pre-loading modules and exporting constants (MAYBE)</h3><pre><code>    # Not sure about this.
    use My::Project::Module
        modules =&gt; 'foo bar baz';
    
    my $object = FOO_MODULE-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Badger::Modules&quot; is a module for dynamically loading other modules that live under a common namespace or namespaces.</p>
<p>It is ideally suited for loading plugin extension modules into an application when you don't know in advance which modules may be required. An example of such a module is Badger::Codecs which loads Badger::Codec modules for encoding and decoding data in various formats.</p>
<p>It can also be useful even when you <i>do</i> know what modules you want to use, or think you do. Delegating the task of loading modules to a central &quot;Badger::Modules&quot; object allows you to easily change the modules that are loaded at a later date, simply by changing the configuration for the &quot;Badger::Modules&quot; object.</p>
<p>&quot;Badger::Modules&quot; can be used as a stand-alone module or as a base class for creating specialised sub-classes of your own. A subclass of &quot;Badger::Modules&quot; can pre-define default values for configuration options. For example, you might want to create a &quot;Your::App::Plugins&quot; module that is configured to load modules under the &quot;Your::App::Plugin&quot; namespace by default.</p>
<p>Subclasses can also override methods to change the way it works or affect what happens after a module is loaded. The Badger::Factory module is an example of such a module. It provides additional methods for dynamically creating objects and relies on the underlying functionality provided by &quot;Badger::Modules&quot; to ensure that the relevant modules are loaded.</p> <h3>What's the Problem?</h3>
<p>Consider the following code fragment showing a subroutine that creates and uses a &quot;Your::App::Widget&quot; object.</p>

<pre>    use Your::App::Widget;
    
    sub some_code {
        my $widget = Your::App::Widget-&gt;new;
        $widget-&gt;do_something;
    }
</pre>
<p>One of the benefits of object oriented programming is that objects of equivalent types are interchangeable. That means that we should be able to replace the &quot;Your::App::Widget&quot; object with a different implementation as long as it has the same interface in terms of the methods it implements. In strictly typed programming languages this equivalence is enforced rigidly, by requiring that both objects share a common base class, expose the same interface, implement a particular role, or some other mechanism. In loosely typed languages like Perl, we have to rely on duck typing: if it looks like a duck, floats like a duck and quacks like a duck then it is a duck (or is close enough to being a duck for practical purposes).</p>
<p>For example, we might want to use a dummy widget object for test purposes.</p>

<pre>    use Your::App::MockObject::Widget;
    
    sub some_code {
        my $widget = Your::App::MockObject::Widget-&gt;new;
        $widget-&gt;do_something;
    }
</pre>
<p>Or perhaps use a C implementation of a module on platforms that support it.</p>

<pre>    use Your::App::XS::Widget;
    
    sub some_code {
        my $widget = Your::App::XS::Widget-&gt;new;
        $widget-&gt;do_something;
    }
</pre>
<p>Or maybe an implementation with additional debugging facilities for use during development, but not in production code.</p>

<pre>    use Your::App::Developer::Widget;
    
    sub some_code {
        my $widget = Your::App::Developer::Widget-&gt;new;
        $widget-&gt;do_something;
    }
</pre>
<p>By now the problem should be apparent. To use a different implementation of the widget object we have to go and manually change the code. Every occurrence of &quot;Your::App::Widget&quot; in every module of your application must be changed to the new module name. Of course, if you were doing this in real life you would probably end up defining a variable to store the name of the relevant class. Something like this perhaps.</p>

<pre>    use Your::App::Widget;
    our $WIDGET_CLASS = 'Your::App::Widget';
    
    sub some_code {
        my $widget = $WIDGET_CLASS-&gt;new;
        $widget-&gt;do_something;
    }
</pre>
<p>This works well in simple cases. However, if you've designed your application to be suitably modular (thereby promoting reusability of the individual components and extensibility of the system as a whole) then you may have a whole bunch of different modules to load, all of which need similar variables.</p>

<pre>    use Your::App::Widget;
    use Your::App::Doodah;
    use Your::App::Thingy;
    our $WIDGET_CLASS = 'Your::App::Widget';
    our $DOODAH_CLASS = 'Your::App::Doodah';
    our $THINGY_CLASS = 'Your::App::Thingy';
</pre>
<p>Not only is the repetition of &quot;Your::App&quot; in the above code a red flag for refactoring in itself, but we also have to consider the issue of sharing these variables among the various modules that might need access to them. But before we fall too deep into that rabbit hole, let's jump through the looking glass and see how &quot;Badger::Modules&quot; can be used to tackle the problem.</p> <h3>Using Badger::Modules</h3>
<p>&quot;Badger::Modules&quot; can be used as a stand-alone module for loading other modules in a particular namespace. The following example creates a &quot;Badger::Modules&quot; object for loading modules under the &quot;Your::App&quot; namespace.</p>

<pre>    use Badger::Modules;
    
    my $modules = Badger::Modules-&gt;new( 
        path =&gt; 'Your::App' 
    );
</pre>
<p>Here we've created a &quot;Badger::Modules&quot; object which loads modules under the &quot;Your::App&quot; namespace. To create a &quot;Your::App::Widget&quot; object we can now write the following code.</p>

<pre>    my $wclass = $modules-&gt;module('Widget');
    my $widget = $wclass-&gt;new;
</pre>
<p>The <b>module()</b> method maps the argument passed to a full class name (&quot;Your::App::Widget&quot;), loads the module if it hasn't already been loaded and then returns the class name. Of course we could combine this into a single expression:</p>

<pre>    my $widget = $modules-&gt;module('Widget')-&gt;new;
</pre>
<p>The path configuration option can be specified as a reference to a list of namespaces. The &quot;Badger::Modules&quot; module will try each in turn until it finds a matching module.</p>

<pre>    my $modules = Badger::Modules-&gt;new( 
        path =&gt; ['My::App','Your::App'],
    );
</pre>
<p>Now when you request the &quot;Widget&quot; module you'll get &quot;My::App::Widget&quot; returned if it exists or &quot;Your::App::Widget&quot; if it doesn't.</p>
<p>If neither is available then an error will be thrown as a Badger::Exception object containing an error message of the format &quot;module not found: Widget&quot;. You can set the item configuration option to something other than &quot;module&quot; to change this message. For example, setting the &quot;item&quot; to &quot;plugin&quot; will generate a &quot;plugin not found: Widget&quot; message.</p>

<pre>    my $modules = Badger::Modules-&gt;new( 
        item =&gt; 'plugin',
        path =&gt; ['My::App::Plugin','Your::App::Plugin'],
    );
</pre>
<p>If you would rather have the <b>module()</b> method return &quot;undef&quot; to indicate that a module can't be found then set the &quot;tolerant&quot; configuration option to any true value.</p>

<pre>    my $modules = Badger::Modules-&gt;new( 
        path     =&gt; ['My::App','Your::App'],
        tolerant =&gt; 1,
    );
</pre>
<p>It's then up to you to check the return value and handle the case where it is undefined. The <b>error()</b> method (inherited from the Badger::Base base class) can be used to return an error message for the purposes of friendly error reporting.</p>

<pre>    my $module = $modules-&gt;module('Widget')
        || die $modules-&gt;error;         # module not found: Widget
</pre>
<p>Any other errors encountered while loading a module will be reported using &quot;croak&quot;, regardless of the tolerant option. These usually indicate syntax errors requiring immediate attention and thereby warrant the full backtrace that &quot;croak&quot; provides.</p> <h3>Mapping Names</h3>
<p>[ROUGH DRAFT]</p>
<p>Name is tried as-is first.</p>

<pre>    Your::App + Widget = Your::App::Widget
</pre>
<p>Then we try camel casing it.</p>

<pre>    Your::App + nice_widget = Your::App::NiceWidget
</pre>
<p>This allows us to specify names in lower case with underscores separating words and have them automatically mapped to the correct CamelCase representation for module names.</p>
<p>Lower case + underscores not only looks nicer (IMHO, YMMV) but can also help to eliminate problems on filesystems like HFS that are case insensitive by default. If you're relying on the difference between say, &quot;CGI&quot; and &quot;cgi&quot; in a module name then you're going to have a world of pain the first time you (or someone else) tries to use that code on a shiny new Mac. And yes, that's me speaking from personal experience :-)</p>
<p>You may think this is a brain-dead stupid thing to do. You may be right. But there are brain-dead stupid filesystems out there that we have to accommodate.</p> <h3>Defining a Badger::Modules Subclass</h3>
<p>The &quot;Badger::Modules&quot; module can be used as a base class for your own module-loading modules. Here's a complete example.</p>

<pre>    package My::App::Plugins;
    use base 'Badger::Modules';
    our $PATH = ['My::App::Plugin', 'Your::App::Plugin'];
    1;
</pre>
<p>The $PATH package variable can be defined to provide the default search path. The $ITEM, $ITEMS, $NAMES and $TOLERANT package variables (not shown) can also be used to set the default values for the corresponding configuration options.</p>
<p>You can then use your subclass like this:</p>

<pre>    use My::App::Plugins;
    my $plugins = My::App::Plugins-&gt;new;
    my $plugin  = $plugins-&gt;module('example');
</pre>
<p>This will load either &quot;My::App::Plugin::Example&quot; or &quot;Your::App::Plugin::Example&quot;, or throw an error to report that the &quot;example&quot; module can't be loaded.</p>
<p>You can provide additional configuration options when you create your subclass object. Any &quot;path&quot; elements specified will be searched after those defined in the $PATH package variable.</p>

<pre>    use My::App::Plugins;
    my $plugins = My::App::Plugins-&gt;new(
        path =&gt; 'Our::App::Plugins',
    );
    my $plugin  = $plugins-&gt;module('example');
</pre>
<p>This will load &quot;My::App::Plugin::Example&quot;, &quot;Your::App::Plugin::Example&quot;, &quot;Our::App::Plugin::Example&quot; or throw an error.</p> <h3>Using Badger::Modules as a Singleton</h3>
<p>You can call the <b>module()</b> method as a class method against &quot;Badger::Modules&quot; or any subclass of it.</p>

<pre>    use My::App::Plugins;
    my $plugin  = My::App::Plugins-&gt;module('example');
</pre>
<p>In this case the <b>module()</b> method fetches a singleton prototype object to use (creating it via a call to <b>new()</b>, if necessary). The same prototype object will be re-used for any subsequent class methods.</p> <h2>CONFIGURATION OPTIONS</h2> <h3>path / module_path</h3>
<p>This options allows you to specify one or more base namespaces to search for modules. Multiple values can be specified by reference to an array.</p>

<pre>    # single path location
    my $modules = Badger::Modules-&gt;new(
        path =&gt; 'My::Modules',
    );
    # multiple path locations
    my $modules = Badger::Modules-&gt;new(
        path =&gt; ['My::Modules', 'Your::Modules'],
    );
</pre>
<p>The &quot;module_path&quot; option is an alias for &quot;path&quot;.</p>

<pre>    my $modules = Badger::Modules-&gt;new(
        module_path =&gt; ['My::Modules', 'Your::Modules'],
    );
</pre>
<p>If the &quot;item&quot; configuration option is specified then the name of the &quot;module_path&quot; option will be changed accordingly.</p>

<pre>    # setting item to 'wibble' provides 'wibble_path' as alias to 'path'
    my $modules = Badger::Modules-&gt;new(
        item        =&gt; 'wibble',
        wibble_path =&gt; ['My::Modules', 'Your::Modules'],
    );
</pre>
<p>An $ITEM package variable defined in a subclass module has the same effect.</p>

<pre>    package My::App::Plugins;
    use base 'Badger::Modules';
    our $ITEM = 'plugin';
    1;
    
    package main;
    use My::App::Plugins;
    
    my $plugins = My::App::Plugins-&gt;new(
        plugin_path =&gt; ['My::Plugin', 'Your::Plugin'],
    );
</pre> <h3>item</h3>
<p>This option can be used to change the name of the items that the module loads. The default value is the generic term &quot;module&quot;. You may wish to set it to something else for the sake of having more meaningful configuration options, error messages, etc.</p>

<pre>    my $modules = Badger::Modules-&gt;new(
        item        =&gt; 'wibble',
        wibble_path =&gt; ['My::Modules', 'Your::Modules'],
    );
</pre>
<p>A default value can be provided by a $ITEM package variable in a subclass of &quot;Badger::Modules&quot;.</p>

<pre>    package My::App::Plugins;
    use base 'Badger::Modules';
    our $ITEM = 'plugin';
    1;
</pre>
<p>Another effect of setting &quot;item&quot; is that it allows you to specify the &quot;path&quot; option using the item name as a prefix.</p>

<pre>    my $modules = Badger::Modules-&gt;new(
        item        =&gt; 'plugin',
        plugin_path =&gt; ['My::App::Plugin', 'Your::App::Plugin'],
    );
</pre>
<p>This can be useful if you've got several different module loaders in an application and want to avoid confusion between the different &quot;path&quot; configuration options.</p> <h3>items</h3>
<p>This can be used to specify the correct plural form of the item name for those cases where the singular form does not pluralise regularly (where &quot;regularly&quot; is defined as something that the <b>plural()</b> function can handle.</p>

<pre>    my $modules = Badger::Modules-&gt;new(
        # highly contrived example
        item  =&gt; 'attorney_general',
        items =&gt; 'attorneys_general',
    );
</pre>
<p>A default value can be provided by a $ITEMS package variable in a subclass of &quot;Badger::Modules&quot;.</p>

<pre>    package My::App::Plugins;
    use base 'Badger::Modules';
    our $ITEM  = 'attorney_general';
    our $ITEMS = 'attorneys_general';
    1;
</pre>
<p>Note that this isn't used in the base class, but some subclasses rely on it to generate useful error messages.</p> <h3>names</h3>
<p>This can be used to provide an explicit mapping for module names that may be requested via the <b>module()</b> method. The default behaviour is to camel case module names that are separated by underscores. For example, requesting a &quot;foo_bar&quot; module will look for a &quot;FooBar&quot; module in any of the path locations.</p>
<p>This work well enough for most modules, but some do not capitalise consistently. Modules whose names contain acronyms like &quot;URL&quot; are typically prone to a dose of fail.</p>

<pre>    $module = $modules-&gt;module('url');      # looks for XXX::Url not XXX::URL
</pre>
<p>If you specify the name in the correct capitalisation then you'll have no problem.</p>

<pre>    $module = $modules-&gt;module('URL');
</pre>
<p>If like me you prefer to use case-insensitive throughout and leave it up to the module loader to worry about the correct capitalisation then the &quot;names&quot; option is your friend. You can use to define any number of simple aliases for the <b>module()</b> method to use.</p>

<pre>    $modules = Badger::Modules-&gt;new(
        path  =&gt; ['My::Plugin', 'Your::Plugin'],
        names =&gt; {
            url =&gt; 'URL',
            cgi =&gt; 'CGI',
            foo =&gt; 'iFoo::XS'
        }
    );
</pre>
<p>Note that the values specified in the &quot;names&quot; hash array are partial module names. They will still be applied to the base paths specified in the &quot;path&quot; option to generate complete candidate module paths.</p> <h3>tolerant</h3>
<p>This option affects what happens when a module requested via the <b>module()</b> method cannot be found. In the usual case, the tolerant option is not set and the <b>module()</b> method will throw a &quot;module not found: XXX&quot; error. If the &quot;tolerant&quot; option is set then the method will instead return &quot;undef&quot;</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor method to create a new &quot;Badger::Modules&quot; object. Inherited from the Badger::Base base class.</p> <h3>module($name)</h3>
<p>Method to load a module identified by $name.</p>
<p>[ROUGH DRAFT]</p>

<pre>    * name is aliased via names lookup table
    * name is expanded to various possible capitalisations
    
    * each base namespace in path is tried...
    
    * with each name...
    
    * until one is located and loaded, in which case found() is called
      (or failed() if an error occurred while loading the module)
    
    * or we exhaust all possibilities, in which case not_found() is called.
</pre> <h3><b>modules()</b></h3>
<p>This method can be used to get or set the internal mapping of names to modules. It's not used at present... there's some more refactoring to be done with Badger::Factory to sort out how this is going to work.</p> <h3><b>path()</b></h3>
<p>Method to get or set the module search path. It returns a reference to a list of the current search path namespaces when called without any arguments.</p>

<pre>    my $path = $modules-&gt;path;
</pre>
<p>It can be called with arguments to set a new search path. One or more modules namespaces can be specified as arguments:</p>

<pre>    $modules-&gt;path('My::App', 'Your::App');
</pre>
<p>These can also be specified as a reference to an array.</p>

<pre>    # either
    $modules-&gt;path(['My::App', 'Your::App']);
    
    # or
    @namespaces = ('My::App', 'Your::App');
    $modules-&gt;path(\@namespaces);
</pre> <h3><b>names()</b></h3> <h2>INTERNAL METHODS</h2> <h3>init_modules($config)</h3>
<p>Internal initialisation method used to prepare newly created &quot;Badger::Modules&quot; objects. The init() method is an alias to init_modules() for the default <b>new()</b> method inherited from the Badger::Base base class to call.</p>
<p>If you subclass the &quot;Badger::Modules&quot; module and define your own <b>init()</b> method then it should call the init_modules() to perform the base class initialisation either before, after or in between blocks of your own code.</p>

<pre>    package Your::Modules;
    use base 'Badger::Modules';
    
    sub init {
        my ($self, $config) = @_;
        # your code here
        $self-&gt;init_modules($config);
        # more of your code here
        return $self;
    }
</pre>
<p>This has the same effect as calling &quot;$self-&gt;SUPER::init($config)&quot; but with less ambiguity in the face of multiple inheritance (usually considered a bad thing to be avoided wherever possible) or in obscure cases where you are monkeying around with the heritage (i.e. base classes) of a module and Perl can't reliably resolve the correct <b>init()</b> method at compile time.</p> <h3>module_names($name)</h3>
<p>This method maps the name passed as an argument to the correct case (or variations of case) for Perl modules.</p>
<p>TODO: More on this. Method should possibly be renamed to <b>expand_names()</b>?</p> <h3>found($name,$module)</h3>
<p>This method is called by the <b>module()</b> method when a requested module is found. The implementation in the base class simply returns the module name passed to it as the second argument. This becomes the return value for the successful invocation of the <b>module()</b> method.</p>
<p>Subclasses may redefine this method to perform some other functionality.</p> <h3>not_found($name)</h3>
<p>This method is called by the <b>module()</b> method when a requested module cannot be found. The default behaviour for this implementation in the base class throws an error (via the error method inherited from the Badger::Base base class). If the tolerant configuration option is set to a true value then it instead returns &quot;undef&quot; by calling the <b>decline()</b> method, also inherited from Badger::Base.</p>
<p>Subclasses may redefine this method to perform some other functionality.</p> <h3>failed($message)</h3>
<p>This method is used internally to report a failure to load a module.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2010 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Factory</p>
