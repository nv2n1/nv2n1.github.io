---
title: "Mock::Quick(3)"
name: "mock-quick"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mock-quick/"
description: "Mock::Quick – Quickly mock objects and classes, even temporarily replace them, side-effect free."
---

<p>Mock::Quick – Quickly mock objects and classes, even temporarily replace them, side-effect free.</p> <h2>DESCRIPTION</h2>
<p>Mock-Quick is here to solve the current problems with Mocking libraries.</p>
<p>There are a couple Mocking libraries available on CPAN. The primary problems with these libraries include verbose syntax, and most importantly side-effects. Some Mocking libraries expect you to mock a specific class, and will unload it then redefine it. This is particularly a problem if you only want to override a class on a lexical level.</p>
<p>Mock-Quick provides a declarative mocking interface that results in a very concise, but clear syntax. There are separate facilities for mocking object instances, and classes. You can quickly create an instance of an object with custom attributes and methods. You can also quickly create an anonymous class, optionally inheriting from another, with whatever methods you desire.</p>
<p>Mock-Quick also provides a tool that provides an OO interface to overriding methods in existing classes. This tool also allows for the restoration of the original class methods. Best of all this is a localized tool, when your control object falls out of scope the original class is restored.</p> <h2>SYNOPSIS</h2>
<h3>MOCKING OBJECTS</h3><pre><code>    use Mock::Quick;
    my $obj = qobj(
        foo =&gt; 'bar',            # define attribute
        do_it =&gt; qmeth { ... },  # define method
        ...
    );
    is( $obj-&gt;foo, 'bar' );
    $obj-&gt;foo( 'baz' );
    is( $obj-&gt;foo, 'baz' );
    $obj-&gt;do_it();
    # define the new attribute automatically
    $obj-&gt;bar( 'xxx' );
    # define a new method on the fly
    $obj-&gt;baz( qmeth { ... });
    # remove an attribute or method
    $obj-&gt;baz( qclear() );</code></pre><h3>STRICTER MOCK</h3><pre><code>    use Mock::Quick;
    my $obj = qstrict(
        foo =&gt; 'bar',            # define attribute
        do_it =&gt; qmeth { ... },  # define method
        ...
    );
    is( $obj-&gt;foo, 'bar' );
    $obj-&gt;foo( 'baz' );
    is( $obj-&gt;foo, 'baz' );
    $obj-&gt;do_it();
    # remove an attribute or method
    $obj-&gt;baz( qclear() );</code></pre><p>You can no longer auto-vivify accessors and methods in strict mode:</p><pre><code>    # Cannot define the new attribute automatically
    dies_ok { $obj-&gt;bar( 'xxx' ) };
    # Cannot define a new method on the fly
    dies_ok { $obj-&gt;baz( qmeth { ... }) };</code></pre><p>In order to add methods/accessors you need to create a control object.</p><h3>CONTROL OBJECTS</h3><p>Control objects are objects that let you interface a mocked object. They let you add attributes and methods, or even clear them. This is unnecessary unless you use strict mocking, or choose not to import qmeth() and qclear().</p><dl> 
<dt>Take Control</dt> 
<dd> <pre>    my $control = qcontrol( $obj );
    </pre> </dd> 
<dt>Add Attributes</dt> 
<dd> <pre>    $control-&gt;set_attributes(
        foo =&gt; 'bar',
        ...
    );
    </pre> </dd> 
<dt>Add Methods</dt> 
<dd> <pre>    $control-&gt;set_methods(
        do_it =&gt; sub { ... }, # No need to use qmeth()
        ...
    );
    </pre> </dd> 
<dt>Clear Attributes/Methods</dt> 
<dd> <pre>    $control-&gt;clear( qw/foo do_it .../ );
    </pre> </dd> 
<dt>Toggle strict</dt> 
<dd> <pre>    $control-&gt;strict( $BOOL );
    </pre> </dd> 
<dt>Create With Control</dt> 
<dd> <pre>    my $obj = qobj ...;
    my $obj = qstrict ...;
    my ( $obj,  $control  ) = qobjc ...;
    my ( $sobj, $scontrol ) = qstrictc ...;
    </pre> </dd>
</dl><h3>MOCKING CLASSES</h3><p>Note: the control object returned here is of type Mock::Quick::Class, whereas control objects for qobj style objects are of Mock::Quick::Object::Control.</p><p>IMPLEMENT A CLASS</p><p>This will implement a class at the namespace provided via the -implement argument. The class must not already be loaded. Once complete the real class will be prevented from loading until you call undefine() on the control object.</p><pre><code>    use Mock::Quick;
    my $control = qclass(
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
    $control-&gt;undefine();</code></pre><p>You can also use the qimplement() method instead of qclass:</p><pre><code>    use Mock::Quick;
    my $control = qimplement 'Some::Package' =&gt; ( %args );</code></pre><p>ANONYMOUS MOCKED CLASS</p><p>This is if you just need to generate a class where the package name does not matter. This is done when the -takeover and -implement arguments are both omitted.</p><pre><code>    use Mock::Quick;
    my $control = qclass(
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
    $control-&gt;undefine();</code></pre><p>TAKING OVER EXISTING/LOADED CLASSES</p><pre><code>    use Mock::Quick;
    my $control = qtakeover 'Some::Package' =&gt; ( %overrides );
    # Override a method
    $control-&gt;override( foo =&gt; sub { ... });
    # Restore it to the original
    $control-&gt;restore( 'foo' );
    # Destroy the control object and completely restore the original class
    # Some::Package.
    $control = undef;</code></pre><p>You can also do this through qclass():</p><pre><code>    use Mock::Quick;
    my $control = qclass(
        -takeover =&gt; 'Some::Package',
        %overrides
    );</code></pre><h2>METRICS</h2>
<p>All control objects have a 'metrics' method. The metrics method returns a hash where keys are method names, and values are the number of times the method has been called. When a method is altered or removed the key is deleted.</p>
<p>Metrics only apply to mocked methods. When you takeover an already loaded class metrics will only track overridden methods.</p> <h2>EXPORTS</h2>
<p>Mock-Quick uses Exporter::Declare. This allows for exports to be prefixed or renamed. See &quot;RENAMING IMPORTED ITEMS&quot; in Exporter::Declare for more information.</p>
<dl> 
<dt>$obj = qobj( attribute =&gt; value, ... )</dt> 
 
<dt>( $obj, $control ) = qobjc( attribute =&gt; value, ... )</dt> 
<dd>Create an object. Every possible attribute works fine as a get/set accessor. You can define other methods using qmeth {...} and assigning that to an attribute. You can clear a method using <b>qclear()</b> as an argument. <p>See Mock::Quick::Object for more.</p> </dd> 
<dt>$obj = qstrict( attribute =&gt; value, ... )</dt> 
 
<dt>( $obj, $control ) = qstrictc( attribute =&gt; value, ... )</dt> 
<dd>Create a stricter object, get/set accessors will not autovivify into existence for undefined attributes.</dd> 
<dt>$control = qclass( -config =&gt; ..., name =&gt; $value || sub { ... }, ... )</dt> 
<dd>Define an anonymous package with the desired methods and specifications. <p>See Mock::Quick::Class for more.</p> </dd> 
<dt>$control = qclass( -takeover =&gt; $package, %overrides )</dt> 
 
<dt>$control = qtakeover( $package, %overrides );</dt> 
<dd>Take over an existing class. <p>See Mock::Quick::Class for more.</p> </dd> 
<dt>$control = qimplement( $package, -config =&gt; ..., name =&gt; $value || sub { ... }, ... )</dt> 
 
<dt>$control = qclass( -implement =&gt; $package, ... )</dt> 
<dd>Implement the given package to specifications, altering %INC so that the real class will not load. Destroying the control object will once again allow the original to load.</dd> 
<dt><b>qclear()</b></dt> 
<dd>Returns a special reference that when used as an argument, will cause Mock::Quick::Object methods to be cleared.</dd> 
<dt>qmeth { my $self = shift; ... }</dt> 
<dd>Define a method for an Mock::Quick::Object instance. <p>default_export qcontrol =&gt; sub { Mock::Quick::Object::Control-&gt;new( @_ ) };</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p>
<p>Ben Hengst notbenh@cpan.org</p> <h2>CONTRIBUTORS</h2>
<p>Contributors are listed as authors in modules they have touched.</p>
<dl> 
<dt>Ben Hengst notbenh@cpan.org</dt> 
 
<dt>Glen Hinkle glen@empireenterprises.com</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Chad Granum</p>
<p>Mock-Quick is free software; Standard perl licence.</p>
<p>Mock-Quick is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
