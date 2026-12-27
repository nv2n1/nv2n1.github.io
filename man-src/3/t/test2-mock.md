---
title: "Test2::Mock(3)"
name: "test2-mock"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-mock/"
description: "Test2::Mock – Module for managing mocked classes and instances."
---

<p>Test2::Mock – Module for managing mocked classes and instances.</p> <h2>DESCRIPTION</h2>
<p>This module lets you add and override methods for any package temporarily. When the instance is destroyed it will restore the package to its original state.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Mock;
    use MyClass;
    my $mock = Test2::Mock-&gt;new(
        track =&gt; $BOOL, # enable call tracking if desired
        class =&gt; 'MyClass',
        override =&gt; [
            name =&gt; sub { 'fred' },
            ...
        ],
        add =&gt; [
            is_mocked =&gt; sub { 1 }
            ...
        ],
        ...
    );
    # Unmock the 'name' sub
    $mock-&gt;restore('name');
    ...
    $mock = undef; # Will remove all the mocking</code></pre> <h2>METHODS</h2>
<dl> 
<dt>$mock = Test2::Mock-&gt;new(class =&gt; $CLASS, ...)</dt> 
<dd>This will create a new instance of Test2::Mock that manages mocking for the specified $CLASS. <p>Any &quot;Test2::Mock&quot; method can be used as a constructor argument, each should be followed by an arrayref of arguments to be used within the method. For instance the add() method:</p>  <pre>    my $mock = Test2::Mock-&gt;new(
        class =&gt; 'AClass',
        add =&gt; [foo =&gt; sub { 'foo' }],
    );
    </pre> <p>is identical to this:</p>  <pre>    my $mock = Test2::Mock-&gt;new(
        class =&gt; 'AClass',
    );
    $mock-&gt;add(foo =&gt; sub { 'foo' });
    </pre> </dd> 
<dt>$mock-&gt;track($bool)</dt> 
<dd>Turn tracking on or off. Any sub added/overridden/set when tracking is on will log every call in a hash retrievable via &quot;$mock-&gt;tracking&quot;. Changing the tracking toggle will not affect subs already altered, but will affect any additional alterations.</dd> 
<dt>$hashref = $mock-&gt;sub_tracking</dt> 
<dd>The tracking data looks like this:  <pre>    {
        sub_name =&gt; [
            {sub_name =&gt; $sub_name, sub_ref =&gt; $mock_subref, args =&gt; [... copy of @_ from the call ... ]},
            ...,
            ...,
        ],
    }
    </pre> <p>Unlike call_tracking, this lists all calls by sub, so you can choose to only look at the sub specific calls.</p> <p><b>Please note:</b> The hashref items with the subname and args are shared with call_tracking, modifying one modifies the other, so copy first!</p> </dd> 
<dt>$arrayref = $mock-&gt;call_tracking</dt> 
<dd>The tracking data looks like this:  <pre>    [
        {sub_name =&gt; $sub_name, sub_ref =&gt; $mock_subref, args =&gt; [... copy of @_ from the call ... ]},
        ...,
        ...,
    ]
    </pre> <p>Unlike sub_tracking this lists all calls to any mocked sub, in the order they were called. To filter by sub use sub_tracking.</p> <p><b>Please note:</b> The hashref items with the subname and args are shared with sub_tracking, modifying one modifies the other, so copy first!</p> </dd> 
<dt>$mock-&gt;<b>clear_sub_tracking()</b></dt> 
 
<dt>$mock-&gt;clear_sub_tracking(\@subnames)</dt> 
<dd>Clear tracking data. With no arguments ALL tracking data is cleared. When arguments are provided then only those specific keys will be cleared.</dd> 
<dt>$mock-&gt;<b>clear_call_tracking()</b></dt> 
<dd>Clear all items from call_tracking.</dd> 
<dt>$mock-&gt;add('symbol' =&gt; ..., 'symbol2' =&gt; ...)</dt> 
 
<dt>$mock-&gt;override('symbol1' =&gt; ..., 'symbol2' =&gt; ...)</dt> 
 
<dt>$mock-&gt;set('symbol1' =&gt; ..., 'symbol2' =&gt; ...)</dt> 
<dd>add() and override() are the primary ways to add/modify methods for a class. Both accept the exact same type of arguments. The difference is that &quot;override&quot; will fail unless the symbol you are overriding already exists, &quot;add&quot; on the other hand will fail if the symbol does already exist. <p>set() was more recently added for cases where you may not know if the sub already exists. These cases are rare, and set should be avoided (think of it like 'no strict'). However there are valid use cases, so it was added.</p> <p><b>Note:</b> Think of override as a push operation. If you call override on the same symbol multiple times it will track that. You can use restore() as a pop operation to go back to the previous mock. &quot;reset&quot; can be used to remove all the mocking for a symbol.</p> <p>Arguments must be a symbol name, with optional sigil, followed by a new specification of the symbol. If no sigil is specified then '&amp;' (sub) is assumed. A simple example of overriding a sub:</p>  <pre>    $mock-&gt;override(foo =&gt; sub { 'overridden foo' });
    my $val = $class-&gt;foo; # Runs our override
    # $val is now set to 'overridden foo'
    </pre> <p>You can also simply provide a value and it will be wrapped in a sub for you:</p>  <pre>    $mock-&gt;override( foo =&gt; 'foo' );
    </pre> <p>The example above will generate a sub that always returns the string 'foo'.</p> <p>There are three *special* values that can be used to generate accessors:</p>  <pre>    $mock-&gt;add(
        name =&gt; 'rw',   # Generates a read/write accessor
        age  =&gt; 'ro',   # Generates a read only accessor
        size =&gt; 'wo',   # Generates a write only accessor
    );
    </pre> <p>If you want to have a sub that actually returns one of the three special strings, or that returns a coderef, you can use a hashref as the spec:</p>  <pre>    my $ref = sub { 'my sub' };
    $mock-&gt;add(
        rw_string =&gt; { val =&gt; 'rw' },
        ro_string =&gt; { val =&gt; 'ro' },
        wo_string =&gt; { val =&gt; 'wo' },
        coderef   =&gt; { val =&gt; $ref }, # the coderef method returns $ref each time
    );
    </pre> <p>You can also override/add other symbol types, such as hash:</p>  <pre>    package Foo;
    ...
    $mock-&gt;add('%foo' =&gt; {a =&gt; 1});
    print $Foo::foo{a}; # prints '1'
    </pre> <p>You can also tell mock to deduce the symbol type for the add/override from the reference, rules are similar to glob assignments:</p>  <pre>    $mock-&gt;add(
        -foo =&gt; sub { 'foo' },     # Adds the &amp;foo sub to the package
        -foo =&gt; { foo =&gt; 1 },      # Adds the %foo hash to the package
        -foo =&gt; [ 'f', 'o', 'o' ], # Adds the @foo array to the package
        -foo =&gt; \&quot;foo&quot;,            # Adds the $foo scalar to the package
    );
    </pre> </dd> 
<dt>$mock-&gt;restore($SYMBOL)</dt> 
<dd>Restore the symbol to what it was before the last override. If the symbol was recently added this will remove it. If the symbol has been overridden multiple times this will ONLY restore it to the previous state. Think of &quot;override&quot; as a push operation, and &quot;restore&quot; as the pop operation.</dd> 
<dt>$mock-&gt;reset($SYMBOL)</dt> 
<dd>Remove all mocking of the symbol and restore the original symbol. If the symbol was initially added then it will be completely removed.</dd> 
<dt>$mock-&gt;orig($SYMBOL)</dt> 
<dd>This will return the original symbol, before any mocking. For symbols that were added this will return undef.</dd> 
<dt>$mock-&gt;current($SYMBOL)</dt> 
<dd>This will return the current symbol.</dd> 
<dt>$mock-&gt;reset_all</dt> 
<dd>Remove all added symbols, and restore all overridden symbols to their originals.</dd> 
<dt>$mock-&gt;add_constructor($NAME =&gt; $TYPE)</dt> 
 
<dt>$mock-&gt;override_constructor($NAME =&gt; $TYPE)</dt> 
<dd>This can be used to inject constructors. The first argument should be the name of the constructor. The second argument specifies the constructor type. <p>The &quot;hash&quot; type is the most common, all arguments are used to create a new hash that is blessed.</p>  <pre>    hash =&gt; sub  {
        my ($class, %params) = @_;
        return bless \%params, $class;
    };
    </pre> <p>The &quot;array&quot; type is similar to the hash type, but accepts a list instead of key/value pairs:</p>  <pre>    array =&gt; sub {
        my ($class, @params) = @_;
        return bless \@params, $class;
    };
    </pre> <p>The &quot;ref&quot; type takes a reference and blesses it. This will modify your original input argument.</p>  <pre>    ref =&gt; sub {
        my ($class, $params) = @_;
        return bless $params, $class;
    };
    </pre> <p>The &quot;ref_copy&quot; type will copy your reference and bless the copy:</p>  <pre>    ref_copy =&gt; sub {
        my ($class, $params) = @_;
        my $type = reftype($params);
        return bless {%$params}, $class
            if $type eq 'HASH';
        return bless [@$params], $class
            if $type eq 'ARRAY';
        croak &quot;Not sure how to construct a '$class' from '$params'&quot;;
    };
    </pre> </dd> 
<dt>$mock-&gt;before($NAME, sub { ... })</dt> 
<dd>This will replace the original sub $NAME with a new sub that calls your custom code just before calling the original method. The return from your custom sub is ignored. Your sub and the original both get the unmodified arguments.</dd> 
<dt>$mock-&gt;after($NAME, sub { ... })</dt> 
<dd>This is similar to before, except your callback runs after the original code. The return from your callback is ignored.</dd> 
<dt>$mock-&gt;around($NAME, sub { ... })</dt> 
<dd>This gives you the chance to wrap the original sub:  <pre>    $mock-&gt;around(foo =&gt; sub {
        my $orig = shift;
        my $self = shift;
        my (@args) = @_;
        ...
        $self-&gt;$orig(@args);
        ...
        return ...;
    });
    </pre> <p>The original sub is passed in as the first argument, even before $self. You are responsible for making sure your wrapper sub returns the correct thing.</p> </dd> 
<dt>$mock-&gt;autoload</dt> 
<dd>This will inject an &quot;AUTOLOAD&quot; sub into the class. This autoload will automatically generate read-write accessors for any sub called that does not already exist.</dd> 
<dt>$mock-&gt;block_load</dt> 
<dd>This will prevent the real class from loading until the mock is destroyed. This will fail if the class is already loaded. This will let you mock a class completely without loading the original module.</dd> 
<dt>$pm_file = $mock-&gt;file</dt> 
<dd>This returns the relative path to the file for the module. This corresponds to the %INC entry.</dd> 
<dt>$bool = $mock-&gt;purge_on_destroy($bool)</dt> 
<dd>When true, this will cause the package stash to be completely obliterated when the mock object falls out of scope or is otherwise destroyed. You do not normally want this.</dd> 
<dt>$stash = $mock-&gt;stash</dt> 
<dd>This returns the stash for the class being mocked. This is the equivalent of:  <pre>    my $stash = \%{&quot;${class}\::&quot;};
    </pre> <p>This saves you from needing to turn off strict.</p> </dd> 
<dt>$class = $mock-&gt;class</dt> 
<dd>The class being mocked by this instance.</dd> 
<dt>$p = $mock-&gt;parent</dt> 
<dd>If you mock a class twice the first instance is the parent, the second is the child. This prevents the parent from being destroyed before the child, which would lead to a very unpleasant situation.</dd> 
<dt>$c = $mock-&gt;child</dt> 
<dd>Returns the child mock, if any.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
