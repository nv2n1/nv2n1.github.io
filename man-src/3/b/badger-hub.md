---
title: "Badger::Hub(3)"
name: "badger-hub"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-hub/"
description: "Badger::Hub – central repository of shared resources"
---

<p>Badger::Hub – central repository of shared resources</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Hub;
    
    # do the happy badger dance!</code></pre><h2>INTRODUCTION</h2>
<p>This documentation describes the &quot;Badger::Hub&quot; object. A hub sits in the middle of a Badger application, providing a central point of access to the various other modules, components and sub-system that an application uses.</p>
<p>You generally don't need to worry about the &quot;Badger::Hub&quot; if you're just a casual user of the Badger modules. It will primarily be of interest to developers who are building their own badger-powered applications or extensions.</p>
<p>At present this module is quite basic. It will be developed further in due course.</p> <h2>DESCRIPTION</h2>
<p>A &quot;Badger::Hub&quot; object is a central repository of shared resources for a Badger application. The hub sits in the middle of an application and provides access to all the individual components and larger sub-systems that may be required. It automatically loads and instantiates these other modules on demand and caches then for subsequent use.</p> <h3>Components</h3>
<p>The Badger::Hub base class currently has two components:</p>

<pre>    filesystem  =&gt;  Badger::Filesystem
    codecs      =&gt;  Badger::Codecs
</pre>
<p>An &quot;AUTOLOAD&quot; method allows you to access any component by name. It will be loaded and instantiated automatically. The &quot;AUTOLOAD&quot; method also generates the missing method so that you can avoid the overhead of the &quot;AUTOLOAD&quot; method the next time you call it.</p>

<pre>    my $filesystem = $hub-&gt;filesystem;
</pre>
<p>You can add your own component to a hub and they will be available in the same way.</p>

<pre>    $hub-&gt;components( fuzzbox =&gt; 'My::Module::Fuzzbox' );
    my $fuzzbox = $hub-&gt;fuzzbox;
</pre> <h3>Delegates</h3>
<p>As well as accessing components directly, you can also make use of delegate methods that get forwarded onto a component. For example, the hub file() method is just a short cut to the file() method of the &quot;filesystem&quot; component (implemented by Badger::Filesystem).</p>

<pre>    $file = $hub-&gt;file('/path/to/file');                # the short cut
    $file = $hub-&gt;filesystem-&gt;file('/path/to/file');    # the long way
</pre>
<p>You can easily define your own delegate methods.</p>

<pre>    $hub-&gt;delegates( warm_fuzz =&gt; 'fuzzbox' );
    $fuzzed = $hub-&gt;warm_fuzz;                          # the short way
    $fuzzed = $hub-&gt;fuzzbox-&gt;warm_fuzz;                 # the long way.
</pre> <h3>Subclassing Badger::Hub</h3>
<p>You can subclass Badger::Hub to define your own collection of components and delegate methods, as shown in the example below.</p>

<pre>    package My::Hub;
    
    use Badger::Class
        version   =&gt; 0.01,
        debug     =&gt; 0,
        base      =&gt; 'Badger::Hub';
    
    our $COMPONENTS = {
        fuzzbox =&gt; 'My::Module::Fuzzbox',
        flanger =&gt; 'My::Module::Flanger',
    };
    
    our $DELEGATES  = { 
        warm_fuzz   =&gt; 'fuzzbox',
        dirty_noise =&gt; 'fuzzbox',
        wide_flange =&gt; 'flanger',
        wet_flange  =&gt; 'flanger',
    };
</pre> <h3>Circular References are a Good Thing</h3>
<p>In some cases, sub-systems instantiated by a Badger::Hub will also maintain a reference back to the hub. This allows them to access other sub-systems and components that they require.</p>
<p>Note that this behaviour implicitly creates circular references between the hub and its delegates. This is intentional. It ensures that the hub and delegates keep each other alive until the hub is explicitly destroyed and the references are freed. Having the hub stick around for as long as possible is usually a Good Thing. It acts as a singleton providing a central point of access to the resources that your application uses (which is a fancy way of saying it's like a global variable).</p>

<pre>    +-----+      +-----------+
    | HUB |-----&gt;| COMPONENT |
    |     |&lt;-----|           |
    +-----+      +-----------+
</pre>
<p>If you manually create a hub for whatever reason (and the cases where you would need to are few and far between) then you are responsible for calling the <b>destroy()</b> method when you're done with it. This will manually break the circular references and free up any memory used by the hub and any delegates it is using. If you don't call the <b>destroy()</b> method then the hub will remain alive until the end of the program when the memory will be freed as usual. In most cases this is perfectly acceptable.</p>
<p>However, you generally don't need to worry about any of this because you wouldn't normally create a hub manually. Instead, you would leave it up to the Badger façade (or <i>&quot;front-end&quot;</i>) module to do that behind the scenes. When you create a Badger module it implicitly creates a &quot;Badger::Hub&quot; to use. When the Badger object goes out of scope its &quot;DESTROY&quot; method automatically calls the hub's destroy method.</p>

<pre>    sub foo {
        my $badger = Badger-&gt;new;
        my $hub    = $badger-&gt;hub;
        # do something
        
        # $badger object is freed here, that calls $hub-&gt;destroy
    }
</pre>
<p>Because there is no reference from the hub back to the Badger façade object you don't have to worry about circular references. The Badger object is correctly freed and that ensures the hub gets cleaned up.</p>

<pre>    +--------+      +-----+      +-----------+
    | BADGER |-----&gt;| HUB |-----&gt;| COMPONENT |
    |        |      |     |&lt;-----|           |
    +--------+      +-----+      +-----------+
</pre>
<p>If you call &quot;Badger&quot; methods as class methods then they are forwarded to a prototype object (effectively a singleton object). That in turn will use a prototype hub object. In this case, both the &quot;Badger&quot; and &quot;Badger::Hub&quot; objects will exist until the end of the program. This ensures that your class methods all <i>Do the right</i> <i>Thing</i> without you having to worry about creating a Badger object.</p>

<pre>    # class method creates Badger prototype, which creates Badger::Hub
    # prototype, which loads, instantiates and caches Badger::Filesystem 
    # which can then fetch the file
    my $file = Badger-&gt;file('/path/to/file');
    # later... reuse same Badger, Badger::Hub and Badger::Filesystem
    my $dir = Badger-&gt;dir('/path/to/dir');
</pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Constructor method used to create a new hub object.</p>

<pre>    $hub = Badger::Hub-&gt;new();
</pre> <h3><b>components()</b></h3>
<p>This method can be used to get or set entries in the components table for the hub. Components are other modules that the hub can delegate to.</p>

<pre>    # get components hash ref
    my $comps = $hub-&gt;components;
    
    # add new components
    $hub-&gt;components({
        fuzzbox =&gt; 'My::Module::Fuzzbox',
        flanger =&gt; 'My::Module::Flanger',
    });
</pre> <h3>component($name)</h3>
<p>This method returns a single entry from the components table.</p>

<pre>    print $hub-&gt;component('fuzzbox');   # My::Module::Fuzzbox
</pre> <h3><b>delegates()</b></h3>
<p>This method can be used to get or set entries in the delegates table for the hub. This specifies which hub methods should be delegated to components.</p>

<pre>    # get delegates hash ref
    my $delegs = $hub-&gt;delegates;
    
    # add new delegates
    $hub-&gt;delegates({
        warm_fuzz   =&gt; 'fuzzbox',
        dirty_noise =&gt; 'fuzzbox',
        wide_flange =&gt; 'flanger',
        wet_flange  =&gt; 'flanger',
    });
</pre> <h3>delegate($name)</h3>
<p>This method returns a single entry from the delegates table.</p>

<pre>    print $hub-&gt;delegate('warm_fuzz');  # fuzzbox
</pre> <h3><b>destroy()</b></h3>
<p>This method can be manually called to destroy the hub and any components that it is using.</p> <h2>INTERNAL METHODS</h2> <h3>construct($component,\%params)</h3>
<p>This method configures and instantiates a component. The first argument is the component name. This is mapped to a module via the <b>component()</b> method and the module is loaded. A list of named parameters, or a reference to a hash array of named parameters may follow. A reference to the hub is added to these as the &quot;hub&quot; item before forwarding them to the constructor method for the component. The component is then cached for subsequent use.</p>

<pre>    # calling the construct() method like this...
    $hub-&gt;construct( fuzzbox =&gt; { volume =&gt; 11 } );
    # ...results in code equivalent to this:
    use Your::Module::Fuzzbox;
    Your::Module::Fuzzbox-&gt;new({ volume =&gt; 11, hub =&gt; $hub });
</pre> <h3>auto_can($name)</h3>
<p>This method is installed as an auto_can handler which is called to resolved undefined methods. If the method called matches the name of a component then it calls <b>auto_component()</b> to generate a method to access the component. If it matches the name of a delegate method then it calls <b>auto_delegate()</b> to generate a delegate method.</p> <h3>auto_component($name,$module)</h3>
<p>This method generates a component method named $name which accesses an instance of the $module component module.</p> <h3>auto_delegate($name,$component)</h3>
<p>This method generates a delegate method named $name which delegates to the $name method of the $component component.</p> <h3><b>config()</b></h3>
<p>This method returns a reference to a Badger::Config object representing the configuration for the hub. This is still marked experimental.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
