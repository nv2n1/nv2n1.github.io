---
title: "Object::Container(3)"
name: "object-container"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-container/"
description: "Object::Container – simple object container"
---

<p>Object::Container – simple object container</p> <h2>SYNOPSIS</h2>
<pre><code>    use Object::Container;
    
    # initialize container
    my $container = Object::Container-&gt;new;
    
    # register class
    $container-&gt;register('HTML::TreeBuilder');
    
    # register class with initializer
    $container-&gt;register('WWW::Mechanize', sub {
        my $mech = WWW::Mechanize-&gt;new( stack_depth =&gt; 1 );
        $mech-&gt;agent_alias('Windows IE 6');
        return $mech;
    });
    
    # get object
    my $mech = $container-&gt;get('WWW::Mechanize');
    
    # also available Singleton interface
    my $container = Object::Container-&gt;instance;
    
    # With singleton interface, you can use register/get method as class method
    Object::Container-&gt;register('WWW::Mechanize');
    my $mech = Object::Container-&gt;get('WWW::Mechanize');
    
    # Export singleton interface
    use Object::Container 'container';
    container-&gt;register('WWW::Mechanize');
    my $mech = container-&gt;get('WWW::Mechanize');
    my $mech = container('WWW::Mechanize'); # same as above
    
    # Subclassing singleton interface
    package MyContainer;
    use Object::Container '-base';
    
    register mech =&gt; sub { WWW::Mechanize-&gt;new };
    
    # use it
    use MyContainer 'con';
    
    con('mech')-&gt;get('http://example.com');</code></pre><h2>DESCRIPTION</h2>
<p>This module is a object container interface which supports both OO interface and Singleton interface.</p>
<p>If you want to use one module from several places, you might use Class::Singleton to access the module from any places. But you should subclass each modules to singletonize.</p>
<p>This module provide singleton container instead of module itself, so it is easy to singleton multiple classes.</p>
<p>Object::Registrar is a similar module to this. But Object::Container has also OO interface and supports lazy initializer. (describing below)</p> <h3>OO and Singleton interfaces</h3>
<p>This module provide two interfaces: OO and Singleton.</p>
<p>OO interface is like this:</p>

<pre>    my $container = Object::Container-&gt;new;
</pre>
<p>It is normal object oriented interface. And you can use multiple container at the same Time:</p>

<pre>    my $container1 = Object::Container-&gt;new;
    my $container2 = Object::Container-&gt;new;
</pre>
<p>Singleton is also like this:</p>

<pre>    my $container = Object::Container-&gt;instance;
</pre>
<p>instance method always returns singleton object. With this interface, you can 'register' and 'get' method as class method:</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize');
    my $mech = Object::Container-&gt;get('WWW::Mechanize');
</pre>
<p>When you want use multiple container with Singleton interface, you have to create subclass like this:</p>

<pre>    MyContainer1-&gt;get('WWW::Mechanize');
    MyContainer2-&gt;get('WWW::Mechanize');
</pre> <h3>Singleton interface with EXPORT function for lazy people</h3>
<p>If you are lazy person, and don't want to write something long code like:</p>

<pre>    MyContainer-&gt;get('WWW::Mechanize');
</pre>
<p>This module provide export functions to shorten this. If you use your container with function name, the function will be exported and act as container:</p>

<pre>    use MyContainer 'container';
    
    container-&gt;register(...);
    
    container-&gt;get(...);
    container(...);             # shortcut to -&gt;get(...);
</pre> <h3>Subclassing singleton interface for lazy people</h3>
<p>If you are lazy person, and don't want to write something long code in your subclass like:</p>

<pre>    __PACKAGE__-&gt;register( ... );
</pre>
<p>Instead of above, this module provide subclassing interface. To do this, you need to write below code to subclass instead of &quot;use base&quot;.</p>

<pre>    use Object::Container '-base';
</pre>
<p>And then you can register your object via DSL functions:</p>

<pre>    register ua =&gt; sub { LWP::UserAgent-&gt;new };
</pre> <h3>lazy loading and resolve dependencies</h3>
<p>The object that is registered by 'register' method is not initialized until calling 'get' method.</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', sub { WWW::Mechanize-&gt;new }); # doesn't initialize here
    my $mech = Object::Container-&gt;get('WWW::Mechanize'); # initialize here
</pre>
<p>This feature helps you to create less resource and fast runtime script in case of lots of object registered.</p>
<p>And you can resolve dependencies between multiple modules with Singleton interface.</p>
<p>For example:</p>

<pre>    Object::Container-&gt;register('HTTP::Cookies', sub { HTTP::Cookies-&gt;new( file =&gt; '/path/to/cookie.dat' ) });
    Object::Container-&gt;register('LWP::UserAgent', sub {
        my $cookies = Object::Container-&gt;get('HTTP::Cookies');
        LWP::UserAgent-&gt;new( cookie_jar =&gt; $cookies );
    });
</pre>
<p>You can resolve dependencies by calling 'get' method in initializer like above.</p>
<p>In that case, only LWP::UserAgent and HTTP::Cookies are initialized.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create new object.</p> <h3>instance</h3>
<p>Create singleton object and return it.</p> <h3>register( $class, @args )</h3> <h3>register( $class_or_name, $initialize_code )</h3> <h3>register( { class =&gt; $class_or_name ... } )</h3>
<p>Register classes to container.</p>
<p>Most simple usage is:</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize');
</pre>
<p>First argument is class name to object. In this case, execute 'WWW::Mechanize-&gt;new' when first get method call.</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', @args );
</pre>
<p>is also execute 'WWW::Mechanize-&gt;new(@args)'.</p>
<p>If you use different constructor from 'new', want to custom initializer, or want to include dependencies, you can custom initializer to pass a coderef as second argument.</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', sub {
        my $mech = WWW::Mechanize-&gt;new( stack_depth );
        $mech-&gt;agent_alias('Windows IE 6');
        return $mech;
    });
</pre>
<p>This coderef (initialize) should return object to contain.</p>
<p>With last way you can pass any name to first argument instead of class name.</p>

<pre>    Object::Container-&gt;register('ua1', sub { LWP::UserAgent-&gt;new });
    Object::Container-&gt;register('ua2', sub { LWP::UserAgent-&gt;new });
</pre>
<p>If you want to initialize and register at the same time, the following can.</p>

<pre>    Object::Container-&gt;register({ class =&gt; 'LWP::UserAgent', preload =&gt; 1 });
</pre>
<p><i>initializer</i> option can be specified.</p>

<pre>    Object::Container-&gt;register({ class =&gt; 'WWW::Mechanize', initializer =&gt; sub {
        my $mech = WWW::Mechanize-&gt;new( stack_depth );
        $mech-&gt;agent_alias('Windows IE 6');
        return $mech;
    }, preload =&gt; 1 });
</pre>
<p>This is the same as written below.</p>

<pre>    Object::Container-&gt;register('WWW::Mechanize', sub {
        my $mech = WWW::Mechanize-&gt;new( stack_depth );
        $mech-&gt;agent_alias('Windows IE 6');
        return $mech;
    });
    Object::Container-&gt;get('WWW::Mechanize');
</pre>
<p>If you specify <i>args</i> option is:</p>

<pre>    Object::Container-&gt;register({ class =&gt; 'LWP::UserAgent', args =&gt; \@args, preload =&gt; 1 });
</pre>
<p>It is, as you know, the same below.</p>

<pre>    Object::Container-&gt;register('LWP::UserAgent', @args);
    Object::Container-&gt;get('LWP::UserAgent');
</pre> <h3>unregister($class_or_name)</h3>
<p>Unregister classes from container.</p> <h3>get($class_or_name)</h3>
<p>Get the object that registered by 'register' method.</p>
<p>First argument is same as 'register' method.</p> <h3>remove($class_or_name)</h3>
<p>Remove the cached object that is created at &quot;get&quot; method above.</p>
<p>Return value is the deleted object if it's exists.</p> <h3>ensure_class_loaded($class)</h3>
<p>This is utility method that load $class if $class is not loaded.</p>
<p>It's useful when you want include dependency in initializer and want lazy load the modules.</p> <h3>load_all</h3> <h3>load_all_except(@classes_or_names)</h3>
<p>This module basically does lazy object initializations, but in some situation, for Copy-On-Write or for runtime speed for example, you might want to preload objects. For the purpose &quot;load_all&quot; and &quot;load_all_except&quot; method are exists.</p>

<pre>    Object::Container-&gt;load_all;
</pre>
<p>This method is load all registered object at once.</p>
<p>Also if you have some objects that keeps lazy loading, do like following:</p>

<pre>    Object::Container-&gt;load_all_except(qw/Foo Bar/);
</pre>
<p>This means all objects except 'Foo' and 'Bar' are loaded.</p> <h2>EXPORT FUNCTIONS ON SUBCLASS INTERFACE</h2>
<p>Same functions for &quot;load_all&quot; and &quot;load_all_except&quot; exists at subclass interface. Below is list of these functions.</p> <h3>preload(@classes_or_names)</h3> <h3>preload_all</h3> <h3>preload_all_except</h3>
<p>As predictable by name, &quot;preload_all&quot; is equals to &quot;load_all&quot; and &quot;preload_all_except&quot; is equals to &lt;load_all_except&gt;.</p> <h2>SEE ALSO</h2>
<p>Class::Singleton, Object::Registrar.</p> <h2>AUTHOR</h2>
<p>Daisuke Murase &lt;typester@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009 KAYAC Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
