---
title: "Object::Accessor(3)"
name: "object-accessor"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-accessor/"
description: "Object::Accessor – interface to create per object accessors"
---

<p>Object::Accessor – interface to create per object accessors</p> <h2>SYNOPSIS</h2>
<pre><code>    ### using the object
    $obj = Object::Accessor-&gt;new;        # create object
    $obj = Object::Accessor-&gt;new(@list); # create object with accessors
    $obj = Object::Accessor-&gt;new(\%h);   # create object with accessors
                                         # and their allow handlers
    $bool   = $obj-&gt;mk_accessors('foo'); # create accessors
    $bool   = $obj-&gt;mk_accessors(        # create accessors with input
               {foo =&gt; ALLOW_HANDLER} ); # validation
    $bool   = $obj-&gt;mk_aliases(          # create an alias to an existing
                alias_name =&gt; 'method'); # method name
    $clone  = $obj-&gt;mk_clone;            # create a clone of original
                                         # object without data
    $bool   = $obj-&gt;mk_flush;            # clean out all data
    @list   = $obj-&gt;ls_accessors;        # retrieves a list of all
                                         # accessors for this object
    $bar    = $obj-&gt;foo('bar');          # set 'foo' to 'bar'
    $bar    = $obj-&gt;foo();               # retrieve 'bar' again
    $sub    = $obj-&gt;can('foo');          # retrieve coderef for
                                         # 'foo' accessor
    $bar    = $sub-&gt;('bar');             # set 'foo' via coderef
    $bar    = $sub-&gt;();                  # retrieve 'bar' by coderef
    ### using the object as base class
    package My::Class;
    use base 'Object::Accessor';
    $obj    = My::Class-&gt;new;               # create base object
    $bool   = $obj-&gt;mk_accessors('foo');    # create accessors, etc...
    ### make all attempted access to non-existent accessors fatal
    ### (defaults to false)
    $Object::Accessor::FATAL = 1;
    ### enable debugging
    $Object::Accessor::DEBUG = 1;
    ### advanced usage -- callbacks
    {   my $obj = Object::Accessor-&gt;new('foo');
        $obj-&gt;register_callback( sub { ... } );
        $obj-&gt;foo( 1 ); # these calls invoke the callback you registered
        $obj-&gt;foo()     # which allows you to change the get/set
                        # behaviour and what is returned to the caller.
    }
    ### advanced usage -- lvalue attributes
    {   my $obj = Object::Accessor::Lvalue-&gt;new('foo');
        print $obj-&gt;foo = 1;            # will print 1
    }
    ### advanced usage -- scoped attribute values
    {   my $obj = Object::Accessor-&gt;new('foo');
        $obj-&gt;foo( 1 );
        print $obj-&gt;foo;                # will print 1
        ### bind the scope of the value of attribute 'foo'
        ### to the scope of '$x' -- when $x goes out of
        ### scope, 'foo's previous value will be restored
        {   $obj-&gt;foo( 2 =&gt; \my $x );
            print $obj-&gt;foo, ' ', $x;   # will print '2 2'
        }
        print $obj-&gt;foo;                # will print 1
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Object::Accessor&quot; provides an interface to create per object accessors (as opposed to per &quot;Class&quot; accessors, as, for example, &quot;Class::Accessor&quot; provides).</p>
<p>You can choose to either subclass this module, and thus using its accessors on your own module, or to store an &quot;Object::Accessor&quot; object inside your own object, and access the accessors from there. See the &quot;SYNOPSIS&quot; for examples.</p> <h2>METHODS</h2> <h3>$object = Object::Accessor-&gt;new( [ARGS] );</h3>
<p>Creates a new (and empty) &quot;Object::Accessor&quot; object. This method is inheritable.</p>
<p>Any arguments given to &quot;new&quot; are passed straight to &quot;mk_accessors&quot;.</p>
<p>If you want to be able to assign to your accessors as if they were &quot;lvalue&quot;s, you should create your object in the &quot;Object::Accessor::Lvalue&quot; namespace instead. See the section on &quot;LVALUE ACCESSORS&quot; below.</p> <h3>$bool = $object-&gt;mk_accessors( @ACCESSORS | \%ACCESSOR_MAP );</h3>
<p>Creates a list of accessors for this object (and &quot;NOT&quot; for other ones in the same class!). Will not clobber existing data, so if an accessor already exists, requesting to create again is effectively a &quot;no-op&quot;.</p>
<p>When providing a &quot;hashref&quot; as argument, rather than a normal list, you can specify a list of key/value pairs of accessors and their respective input validators. The validators can be anything that &quot;Params::Check&quot;'s &quot;allow&quot; function accepts. Please see its manpage for details.</p>
<p>For example:</p>

<pre>    $object-&gt;mk_accessors( {
        foo     =&gt; qr/^\d+$/,       # digits only
        bar     =&gt; [0,1],           # booleans
        zot     =&gt; \&amp;my_sub         # a custom verification sub
    } );
</pre>
<p>Returns true on success, false on failure.</p>
<p>Accessors that are called on an object, that do not exist return &quot;undef&quot; by default, but you can make this a fatal error by setting the global variable $FATAL to true. See the section on &quot;GLOBAL VARIABLES&quot; for details.</p>
<p>Note that you can bind the values of attributes to a scope. This allows you to &quot;temporarily&quot; change a value of an attribute, and have it's original value restored up on the end of it's bound variable's scope;</p>
<p>For example, in this snippet of code, the attribute &quot;foo&quot; will temporarily be set to 2, until the end of the scope of $x, at which point the original value of 1 will be restored.</p>

<pre>    my $obj = Object::Accessor-&gt;new;
    $obj-&gt;mk_accessors('foo');
    $obj-&gt;foo( 1 );
    print $obj-&gt;foo;                # will print 1
    ### bind the scope of the value of attribute 'foo'
    ### to the scope of '$x' -- when $x goes out of
    ### scope, 'foo' previous value will be restored
    {   $obj-&gt;foo( 2 =&gt; \my $x );
        print $obj-&gt;foo, ' ', $x;   # will print '2 2'
    }
    print $obj-&gt;foo;                # will print 1
</pre>
<p>Note that all accessors are read/write for everyone. See the &quot;TODO&quot; section for details.</p> <h3>@list = $self-&gt;ls_accessors;</h3>
<p>Returns a list of accessors that are supported by the current object. The corresponding coderefs can be retrieved by passing this list one by one to the &quot;can&quot; method.</p> <h3>$ref = $self-&gt;ls_allow(KEY)</h3>
<p>Returns the allow handler for the given key, which can be used with &quot;Params::Check&quot;'s allow() handler. If there was no allow handler specified, an allow handler that always returns true will be returned.</p> <h3>$bool = $self-&gt;mk_aliases( alias =&gt; method, [alias2 =&gt; method2, ...] );</h3>
<p>Creates an alias for a given method name. For all intents and purposes, these two accessors are now identical for this object. This is akin to doing the following on the symbol table level:</p>

<pre>  *alias = *method
</pre>
<p>This allows you to do the following:</p>

<pre>  $self-&gt;mk_accessors('foo');
  $self-&gt;mk_aliases( bar =&gt; 'foo' );
  $self-&gt;bar( 42 );
  print $self-&gt;foo;     # will print 42
</pre> <h3>$clone = $self-&gt;mk_clone;</h3>
<p>Makes a clone of the current object, which will have the exact same accessors as the current object, but without the data stored in them.</p> <h3>$bool = $self-&gt;mk_flush;</h3>
<p>Flushes all the data from the current object; all accessors will be set back to their default state of &quot;undef&quot;.</p>
<p>Returns true on success and false on failure.</p> <h3>$bool = $self-&gt;mk_verify;</h3>
<p>Checks if all values in the current object are in accordance with their own allow handler. Specifically useful to check if an empty initialised object has been filled with values satisfying their own allow criteria.</p> <h3>$bool = $self-&gt;register_callback( sub { ... } );</h3>
<p>This method allows you to register a callback, that is invoked every time an accessor is called. This allows you to munge input data, access external data stores, etc.</p>
<p>You are free to return whatever you wish. On a &quot;set&quot; call, the data is even stored in the object.</p>
<p>Below is an example of the use of a callback.</p>

<pre>    $object-&gt;some_method( &quot;some_value&quot; );
    my $callback = sub {
        my $self    = shift; # the object
        my $meth    = shift; # &quot;some_method&quot;
        my $val     = shift; # [&quot;some_value&quot;]
                             # could be undef -- check 'exists';
                             # if scalar @$val is empty, it was a 'get'
        # your code here
        return $new_val;     # the value you want to be set/returned
    }
</pre>
<p>To access the values stored in the object, circumventing the callback structure, you should use the &quot;___get&quot; and &quot;___set&quot; methods documented further down.</p> <h3>$bool = $self-&gt;can( METHOD_NAME )</h3>
<p>This method overrides &quot;UNIVERAL::can&quot; in order to provide coderefs to accessors which are loaded on demand. It will behave just like &quot;UNIVERSAL::can&quot; where it can -- returning a class method if it exists, or a closure pointing to a valid accessor of this particular object.</p>
<p>You can use it as follows:</p>

<pre>    $sub = $object-&gt;can('some_accessor');   # retrieve the coderef
    $sub-&gt;('foo');                          # 'some_accessor' now set
                                            # to 'foo' for $object
    $foo = $sub-&gt;();                        # retrieve the contents
                                            # of 'some_accessor'
</pre>
<p>See the &quot;SYNOPSIS&quot; for more examples.</p> <h3>$val = $self-&gt;___get( METHOD_NAME );</h3>
<p>Method to directly access the value of the given accessor in the object. It circumvents all calls to allow checks, callbacks, etc.</p>
<p>Use only if you &quot;Know What You Are Doing&quot;! General usage for this functionality would be in your own custom callbacks.</p> <h3>$bool = $self-&gt;___set( METHOD_NAME =&gt; VALUE );</h3>
<p>Method to directly set the value of the given accessor in the object. It circumvents all calls to allow checks, callbacks, etc.</p>
<p>Use only if you &quot;Know What You Are Doing&quot;! General usage for this functionality would be in your own custom callbacks.</p> <h3>$bool = $self-&gt;___alias( ALIAS =&gt; METHOD );</h3>
<p>Method to directly alias one accessor to another for this object. It circumvents all sanity checks, etc.</p>
<p>Use only if you &quot;Know What You Are Doing&quot;!</p> <h2>LVALUE ACCESSORS</h2>
<p>&quot;Object::Accessor&quot; supports &quot;lvalue&quot; attributes as well. To enable these, you should create your objects in the designated namespace, &quot;Object::Accessor::Lvalue&quot;. For example:</p>

<pre>    my $obj = Object::Accessor::Lvalue-&gt;new('foo');
    $obj-&gt;foo += 1;
    print $obj-&gt;foo;
</pre>
<p>will actually print 1 and work as expected. Since this is an optional feature, that's not desirable in all cases, we require you to explicitly use the &quot;Object::Accessor::Lvalue&quot; class.</p>
<p>Doing the same on the standard &quot;Object&quot;&gt;Accessor&gt; class would generate the following code &amp; errors:</p>

<pre>    my $obj = Object::Accessor-&gt;new('foo');
    $obj-&gt;foo += 1;
    Can't modify non-lvalue subroutine call
</pre>
<p>Note that &quot;lvalue&quot; support on &quot;AUTOLOAD&quot; routines is a &quot;perl 5.8.x&quot; feature. See perldoc perl58delta for details.</p> <h3>CAVEATS</h3>
<ul> <li>Allow handlers <p>Due to the nature of &quot;lvalue subs&quot;, we never get access to the value you are assigning, so we can not check it against your allow handler. Allow handlers are therefor unsupported under &quot;lvalue&quot; conditions.</p> <p>See &quot;perldoc perlsub&quot; for details.</p> </li> <li>Callbacks <p>Due to the nature of &quot;lvalue subs&quot;, we never get access to the value you are assigning, so we can not check provide this value to your callback. Furthermore, we can not distinguish between a &quot;get&quot; and a &quot;set&quot; call. Callbacks are therefor unsupported under &quot;lvalue&quot; conditions.</p> <p>See &quot;perldoc perlsub&quot; for details.</p> </li>
</ul> <h2>GLOBAL VARIABLES</h2> <h3>$Object::Accessor::FATAL</h3>
<p>Set this variable to true to make all attempted access to non-existent accessors be fatal. This defaults to &quot;false&quot;.</p> <h3>$Object::Accessor::DEBUG</h3>
<p>Set this variable to enable debugging output. This defaults to &quot;false&quot;.</p> <h2>TODO</h2> <h3>Create read-only accessors</h3>
<p>Currently all accessors are read/write for everyone. Perhaps a future release should make it possible to have read-only accessors as well.</p> <h2>CAVEATS</h2>
<p>If you use codereferences for your allow handlers, you will not be able to freeze the data structures using &quot;Storable&quot;.</p>
<p>Due to a bug in storable (until at least version 2.15), &quot;qr//&quot; compiled regexes also don't de-serialize properly. Although this bug has been reported, you should be aware of this issue when serializing your objects.</p>
<p>You can track the bug here:</p>

<pre>    http://rt.cpan.org/Ticket/Display.html?id=1827
</pre> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-object-accessor@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
