---
title: "Mock::Quick::Class(3)"
name: "mock-quick-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mock-quick-class/"
description: "Mock::Quick::Class – Class mocking for Mock::Quick"
---

<p>Mock::Quick::Class – Class mocking for Mock::Quick</p> <h2>DESCRIPTION</h2>
<p>Provides class mocking for Mock::Quick</p> <h2>SYNOPSIS</h2>
<h3>IMPLEMENT A CLASS</h3><p>This will implement a class at the namespace provided via the -implement argument. The class must not already be loaded. Once complete the real class will be prevented from loading until you call undefine() on the control object.</p><pre><code>    use Mock::Quick::Class;
    my $control = Mock::Quick::Class-&gt;new(
        -implement =&gt; 'My::Package',
        # Insert a generic new() method (blessed hash)
        -with_new =&gt; 1,
        # Inheritance
        -subclass =&gt; 'Some::Class',
        # Can also do
        -subclass =&gt; [ 'Class::A', 'Class::B' ],
        # generic get/set attribute methods.
        -attributes =&gt; [ qw/a b c d/ ],
        # Method that simply returns a value.
        simple =&gt; 'value',
        # Custom method.
        method =&gt; sub { ... },
    );
    my $obj = $control-&gt;package-&gt;new;
    # OR
    my $obj = My::Package-&gt;new;
    # Override a method
    $control-&gt;override( foo =&gt; sub { ... });
    # Restore it to the original
    $control-&gt;restore( 'foo' );
    # Remove the namespace we created, which would allow the real thing to load
    # in a require or use statement.
    $control-&gt;undefine();</code></pre><p>You can also use the 'implement' method instead of new:</p><pre><code>    use Mock::Quick::Class;
    my $control = Mock::Quick::Class-&gt;implement(
        'Some::Package',
        %args
    );</code></pre><h3>ANONYMOUS MOCKED CLASS</h3><p>This is if you just need to generate a class where the package name does not matter. This is done when the -takeover and -implement arguments are both omitted.</p><pre><code>    use Mock::Quick::Class;
    my $control = Mock::Quick::Class-&gt;new(
        # Insert a generic new() method (blessed hash)
        -with_new =&gt; 1,
        # Inheritance
        -subclass =&gt; 'Some::Class',
        # Can also do
        -subclass =&gt; [ 'Class::A', 'Class::B' ],
        # generic get/set attribute methods.
        -attributes =&gt; [ qw/a b c d/ ],
        # Method that simply returns a value.
        simple =&gt; 'value',
        # Custom method.
        method =&gt; sub { ... },
    );
    my $obj = $control-&gt;package-&gt;new;
    # Override a method
    $control-&gt;override( foo =&gt; sub { ... });
    # Restore it to the original
    $control-&gt;restore( 'foo' );
    # Remove the anonymous namespace we created.
    $control-&gt;undefine();</code></pre><h3>TAKING OVER EXISTING/LOADED CLASSES</h3><pre><code>    use Mock::Quick::Class;
    my $control = Mock::Quick::Class-&gt;takeover( 'Some::Package' );
    # Override a method
    $control-&gt;override( foo =&gt; sub { ... });
    # Restore it to the original
    $control-&gt;restore( 'foo' );
    # Destroy the control object and completely restore the original class
    # Some::Package.
    $control = undef;
You can also do this through new()
    use Mock::Quick::Class;
    my $control = Mock::Quick::Class-&gt;new(
        -takeover =&gt; 'Some::Package',
        %overrides
    );</code></pre><h2>ACCESSING THE CONTROL OBJECY</h2>
<p>While the control object exists, it can be accessed via &quot;YOUR::PACKAGE-&quot;<b>MQ_CONTROL()</b>&gt;. It is important to note that this method will disappear whenever the control object you track falls out of scope.</p>
<p>Example (taken from Class.t):</p>

<pre>    $obj = $CLASS-&gt;new( -takeover =&gt; 'Baz' );
    $obj-&gt;override( 'foo', sub {
        my $class = shift;
        return &quot;PREFIX: &quot; . $class-&gt;MQ_CONTROL-&gt;original( 'foo' )-&gt;();
    });
    is( Baz-&gt;foo, &quot;PREFIX: foo&quot;, &quot;Override and accessed original through MQ_CONTROL&quot; );
    $obj = undef;
    is( Baz-&gt;foo, 'foo', 'original' );
    ok( !Baz-&gt;can('MQ_CONTROL'), &quot;Removed control&quot; );
</pre> <h2>METHODS</h2>
<dl> 
<dt>$package = $obj-&gt;<b>package()</b></dt> 
<dd>Get the name of the package controlled by this object.</dd> 
<dt>$bool = $obj-&gt;<b>is_takeover()</b></dt> 
<dd>Check if the control object was created to takeover an existing class.</dd> 
<dt>$bool = $obj-&gt;<b>is_implement()</b></dt> 
<dd>Check if the control object was created to implement a class.</dd> 
<dt>$data = $obj-&gt;<b>metrics()</b></dt> 
<dd>Returns a hash where keys are method names, and values are the number of times the method has been called. When a method is altered or removed the key is deleted.</dd> 
<dt>$obj-&gt;override( name =&gt; sub { ... })</dt> 
<dd>Override a method.</dd> 
<dt>$obj-&gt;original( $name );</dt> 
<dd>Get the original method (coderef). Note: The first time this is called it find and remembers the value of package-&gt;can( $name ). This means that if you modify or replace the method without using Mock::Quick before this is called, it will have the updated method, not the true original. <p>The <b>override()</b> method will call this first to ensure the original method is cached and available for <b>restore()</b>. Once a value is set it is never replaced or cleared.</p> </dd> 
<dt>$obj-&gt;restore( $name )</dt> 
<dd>Restore a method (Resets metrics)</dd> 
<dt>$obj-&gt;<b>undefine()</b></dt> 
<dd>Undefine the package controlled by the control.</dd>
</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum exodist7@gmail.com</dt> 
 
<dt>Glen Hinkle glen@empireenterprises.com</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Chad Granum</p>
<p>Mock-Quick is free software; Standard perl licence.</p>
<p>Mock-Quick is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
