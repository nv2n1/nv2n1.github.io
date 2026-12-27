---
title: "Test2::Tools::Mock(3)"
name: "test2-tools-mock"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-mock/"
description: "Test2::Tools::Mock – Class/Instance mocking for Test2."
---

<p>Test2::Tools::Mock – Class/Instance mocking for Test2.</p> <h2>DESCRIPTION</h2>
<p>Mocking is often an essential part of testing. This library covers some of the most common mocking needs. This plugin is heavily influenced by Mock::Quick, but with an improved API. This plugin is also intended to play well with other plugins in ways Mock::Quick would be unable to.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $mock = mock 'Some::Class' =&gt; (
        track =&gt; $BOOL, # Enable/Disable tracking on subs defined below
        add =&gt; [
            new_method =&gt; sub { ... },
        ],
        override =&gt; [
            replace_method =&gt; sub { ... },
        ],
        set =&gt; [
            replace_or_inject =&gt; sub { ... },
        ],
        track =&gt; $bool, # enable/disable tracking again to affect mocks made after this point
        ..., # Argument keys may be repeated
    );
    Some::Class-&gt;new_method();        # Calls the newly injected method
    Some::Class-&gt;replace_method();    # Calls our replacement method.
    $mock-&gt;override(...) # Override some more
    $mock = undef; # Undoes all the mocking, restoring all original methods.
    my $simple_mock = mock {} =&gt; (
        add =&gt; [
            is_active =&gt; sub { ... }
        ]
    );
    $simple_mock-&gt;is_active();        # Calls our newly mocked method.</code></pre><h2>EXPORTS</h2> <h3>DEFAULT</h3>
<dl> 
<dt>mock</dt> 
<dd>This is a one-stop shop function that delegates to one of the other methods depending on how it is used. If you are not comfortable with a function that has a lot of potential behaviors, you can use one of the other functions directly.</dd> 
<dt>@mocks = mocked($object)</dt> 
 
<dt>@mocks = mocked($class)</dt> 
<dd>Check if an object or class is mocked. If it is mocked the $mock object(s) (Test2::Mock) will be returned.</dd> 
<dt>$mock = mock $class =&gt; ( ... );</dt> 
 
<dt>$mock = mock $instance =&gt; ( ... )</dt> 
 
<dt>$mock = mock 'class', $class =&gt; ( ... )</dt> 
<dd>These forms delegate to mock_class() to mock a package. The third form is to be explicit about what type of mocking you want.</dd> 
<dt>$obj = <b>mock()</b></dt> 
 
<dt>$obj = mock { ... }</dt> 
 
<dt>$obj = mock 'obj', ...;</dt> 
<dd>These forms delegate to mock_obj() to create instances of anonymous packages where methods are vivified into existence as needed.</dd> 
<dt>mock $mock =&gt; sub { ... }</dt> 
 
<dt>mock $method =&gt; ( ... )</dt> 
<dd>These forms go together, the first form will set $mock as the current mock build, then run the sub. Within the sub you can declare mock specifications using the second form. The first form delegates to mock_build(). <p>The second form calls the specified method on the current build. This second form delegates to mock_do().</p> </dd>
</dl> <h3>BY REQUEST</h3>
<p><i>DEFINING MOCKS</i></p>
<dl> 
<dt>$obj = mock_obj( ... )</dt> 
 
<dt>$obj = mock_obj { ... } =&gt; ( ... )</dt> 
 
<dt>$obj = mock_obj sub { ... }</dt> 
 
<dt>$obj = mock_obj { ... } =&gt; sub { ... }</dt> 
<dd>This method lets you quickly generate a blessed object. The object will be an instance of a randomly generated package name. Methods will vivify as read/write accessors as needed. <p>Arguments can be any method available to Test2::Mock followed by an argument. If the very first argument is a hashref then it will be blessed as your new object.</p> <p>If you provide a coderef instead of key/value pairs, the coderef will be run to build the mock. (See the &quot;BUILDING MOCKS&quot; section).</p> </dd> 
<dt>$mock = mock_class $class =&gt; ( ... )</dt> 
 
<dt>$mock = mock_class $instance =&gt; ( ... )</dt> 
 
<dt>$mock = mock_class ... =&gt; sub { ... }</dt> 
<dd>This will create a new instance of Test2::Mock to control the package specified. If you give it a blessed reference it will use the class of the instance. <p>Arguments can be any method available to Test2::Mock followed by an argument. If the very first argument is a hashref then it will be blessed as your new object.</p> <p>If you provide a coderef instead of key/value pairs, the coderef will be run to build the mock. (See the &quot;BUILDING MOCKS&quot; section).</p> </dd>
</dl>
<p><i>BUILDING MOCKS</i></p>
<dl> 
<dt>mock_build $mock =&gt; sub { ... }</dt> 
<dd>Set $mock as the current build, then run the specified code. $mock will no longer be the current build when the sub is complete.</dd> 
<dt>$mock = <b>mock_building()</b></dt> 
<dd>Get the current building $mock object.</dd> 
<dt>mock_do $method =&gt; $args</dt> 
<dd>Run the specified method on the currently building object.</dd>
</dl>
<p><i>METHOD GENERATORS</i></p>
<dl> 
<dt>$sub = mock_accessor $field</dt> 
<dd>Generate a read/write accessor for the specified field. This will generate a sub like the following:  <pre>    $sub = sub {
        my $self = shift;
        ($self-&gt;{$field}) = @_ if @_;
        return $self-&gt;{$field};
    };
    </pre> </dd> 
<dt>$sub = mock_getter $field</dt> 
<dd>Generate a read only accessor for the specified field. This will generate a sub like the following:  <pre>    $sub = sub {
        my $self = shift;
        return $self-&gt;{$field};
    };
    </pre> </dd> 
<dt>$sub = mock_setter $field</dt> 
<dd>Generate a write accessor for the specified field. This will generate a sub like the following:  <pre>    $sub = sub {
        my $self = shift;
        ($self-&gt;{$field}) = @_;
    };
    </pre> </dd> 
<dt>%pairs = mock_accessors(qw/name1 name2 name3/)</dt> 
<dd>Generates several read/write accessors at once, returns key/value pairs where the key is the field name, and the value is the coderef.</dd> 
<dt>%pairs = mock_getters(qw/name1 name2 name3/)</dt> 
<dd>Generates several read only accessors at once, returns key/value pairs where the key is the field name, and the value is the coderef.</dd> 
<dt>%pairs = mock_setters(qw/name1 name2 name3/)</dt> 
<dd>Generates several write accessors at once, returns key/value pairs where the key is the field name, and the value is the coderef.</dd>
</dl> <h2>MOCK CONTROL OBJECTS</h2>
<pre>    my $mock = mock(...);
</pre>
<p>Mock objects are instances of Test2::Mock. See it for their methods.</p> <h2>SOURCE</h2>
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
