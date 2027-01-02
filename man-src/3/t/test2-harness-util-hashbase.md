---
title: "Test2::Harness::Util::HashBase(3)"
name: "test2-harness-util-hashbase"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-hashbase/"
description: "Test2::Harness::Util::HashBase – Build hash based classes."
---

<p>Test2::Harness::Util::HashBase – Build hash based classes.</p> <h2>SYNOPSIS</h2>
<p>A class:</p><pre><code>    package My::Class;
    use strict;
    use warnings;
    # Generate 3 accessors
    use Test2::Harness::Util::HashBase qw/foo -bar ^baz &lt;bat &gt;ban +boo/;
    # Chance to initialize defaults
    sub init {
        my $self = shift;    # No other args
        $self-&gt;{+FOO} ||= "foo";
        $self-&gt;{+BAR} ||= "bar";
        $self-&gt;{+BAZ} ||= "baz";
        $self-&gt;{+BAT} ||= "bat";
        $self-&gt;{+BAN} ||= "ban";
        $self-&gt;{+BOO} ||= "boo";
    }
    sub print {
        print join ", " =&gt; map { $self-&gt;{$_} } FOO, BAR, BAZ, BAT, BAN, BOO;
    }</code></pre><p>Subclass it</p><pre><code>    package My::Subclass;
    use strict;
    use warnings;
    # Note, you should subclass before loading HashBase.
    use base 'My::Class';
    use Test2::Harness::Util::HashBase qw/bub/;
    sub init {
        my $self = shift;
        # We get the constants from the base class for free.
        $self-&gt;{+FOO} ||= 'SubFoo';
        $self-&gt;{+BUB} ||= 'bub';
        $self-&gt;SUPER::init();
    }</code></pre><p>use it:</p><pre><code>    package main;
    use strict;
    use warnings;
    use My::Class;
    # These are all functionally identical
    my $one   = My::Class-&gt;new(foo =&gt; 'MyFoo', bar =&gt; 'MyBar');
    my $two   = My::Class-&gt;new({foo =&gt; 'MyFoo', bar =&gt; 'MyBar'});
    my $three = My::Class-&gt;new(['MyFoo', 'MyBar']);
    # Readers!
    my $foo = $one-&gt;foo;    # 'MyFoo'
    my $bar = $one-&gt;bar;    # 'MyBar'
    my $baz = $one-&gt;baz;    # Defaulted to: 'baz'
    my $bat = $one-&gt;bat;    # Defaulted to: 'bat'
    # '&gt;ban' means setter only, no reader
    # '+boo' means no setter or reader, just the BOO constant
    # Setters!
    $one-&gt;set_foo('A Foo');
    #'-bar' means read-only, so the setter will throw an exception (but is defined).
    $one-&gt;set_bar('A bar');
    # '^baz' means deprecated setter, this will warn about the setter being
    # deprecated.
    $one-&gt;set_baz('A Baz');
    # '&lt;bat' means no setter defined at all
    # '+boo' means no setter or reader, just the BOO constant
    $one-&gt;{+FOO} = 'xxx';</code></pre><h2>DESCRIPTION</h2>
<p>This package is used to generate classes based on hashrefs. Using this class will give you a new() method, as well as generating accessors you request. Generated accessors will be getters, &quot;set_ACCESSOR&quot; setters will also be generated for you. You also get constants for each accessor (all caps) which return the key into the hash for that accessor. Single inheritance is also supported.</p> <h2>THIS IS A BUNDLED COPY OF HASHBASE</h2>
<p>This is a bundled copy of Object::HashBase. This file was generated using the &quot;/home/exodist/perl5/perlbrew/perls/main/bin/hashbase_inc.pl&quot; script.</p> <h2>METHODS</h2> <h3>PROVIDED BY HASH BASE</h3>
<dl> 
<dt>$it = $class-&gt;new(%PAIRS)</dt> 
 
<dt>$it = $class-&gt;new(\%PAIRS)</dt> 
 
<dt>$it = $class-&gt;new(\@ORDERED_VALUES)</dt> 
<dd>Create a new instance. <p>HashBase will not export new() if there is already a new() method in your packages inheritance chain.</p> <p><b>If you do not want this method you can define your own</b> you just have to declare it before loading Test2::Harness::Util::HashBase.</p>  <pre>    package My::Package;
    # predeclare new() so that HashBase does not give us one.
    sub new;
    use Test2::Harness::Util::HashBase qw/foo bar baz/;
    # Now we define our own new method.
    sub new { ... }
    </pre> <p>This makes it so that HashBase sees that you have your own new() method. Alternatively you can define the method before loading HashBase instead of just declaring it, but that scatters your use statements.</p> <p>The most common way to create an object is to pass in key/value pairs where each key is an attribute and each value is what you want assigned to that attribute. No checking is done to verify the attributes or values are valid, you may do that in init() if desired.</p> <p>If you would like, you can pass in a hashref instead of pairs. When you do so the hashref will be copied, and the copy will be returned blessed as an object. There is no way to ask HashBase to bless a specific hashref.</p> <p>In some cases an object may only have 1 or 2 attributes, in which case a hashref may be too verbose for your liking. In these cases you can pass in an arrayref with only values. The values will be assigned to attributes in the order the attributes were listed. When there is inheritance involved the attributes from parent classes will come before subclasses.</p> </dd>
</dl> <h3>HOOKS</h3>
<dl> 
<dt>$self-&gt;<b>init()</b></dt> 
<dd>This gives you the chance to set some default values to your fields. The only argument is $self with its indexes already set from the constructor. <p><b>Note:</b> Test2::Harness::Util::HashBase checks for an init using &quot;$class-&gt;can('init')&quot; during construction. It DOES NOT call can() on the created object. Also note that the result of the check is cached, it is only ever checked once, the first time an instance of your class is created. This means that adding an init() method AFTER the first construction will result in it being ignored.</p> </dd>
</dl> <h2>ACCESSORS</h2> <h3>READ/WRITE</h3>
<p>To generate accessors you list them when using the module:</p>

<pre>    use Test2::Harness::Util::HashBase qw/foo/;
</pre>
<p>This will generate the following subs in your namespace:</p>
<dl> 
<dt><b>foo()</b></dt> 
<dd>Getter, used to get the value of the &quot;foo&quot; field.</dd> 
<dt><b>set_foo()</b></dt> 
<dd>Setter, used to set the value of the &quot;foo&quot; field.</dd> 
<dt><b>FOO()</b></dt> 
<dd>Constant, returns the field &quot;foo&quot;'s key into the class hashref. Subclasses will also get this function as a constant, not simply a method, that means it is copied into the subclass namespace. <p>The main reason for using these constants is to help avoid spelling mistakes and similar typos. It will not help you if you forget to prefix the '+' though.</p> </dd>
</dl> <h3>READ ONLY</h3>
<pre>    use Test2::Harness::Util::HashBase qw/-foo/;
</pre>
<dl> 
<dt><b>set_foo()</b></dt> 
<dd>Throws an exception telling you the attribute is read-only. This is exported to override any active setters for the attribute in a parent class.</dd>
</dl> <h3>DEPRECATED SETTER</h3>
<pre>    use Test2::Harness::Util::HashBase qw/^foo/;
</pre>
<dl> 
<dt><b>set_foo()</b></dt> 
<dd>This will set the value, but it will also warn you that the method is deprecated.</dd>
</dl> <h3>NO SETTER</h3>
<pre>    use Test2::Harness::Util::HashBase qw/&lt;foo/;
</pre>
<p>Only gives you a reader, no &quot;set_foo&quot; method is defined at all.</p> <h3>NO READER</h3>
<pre>    use Test2::Harness::Util::HashBase qw/&gt;foo/;
</pre>
<p>Only gives you a write (&quot;set_foo&quot;), no &quot;foo&quot; method is defined at all.</p> <h3>CONSTANT ONLY</h3>
<pre>    use Test2::Harness::Util::HashBase qw/+foo/;
</pre>
<p>This does not create any methods for you, it just adds the &quot;FOO&quot; constant.</p> <h2>SUBCLASSING</h2>
<p>You can subclass an existing HashBase class.</p>

<pre>    use base 'Another::HashBase::Class';
    use Test2::Harness::Util::HashBase qw/foo bar baz/;
</pre>
<p>The base class is added to @ISA for you, and all constants from base classes are added to subclasses automatically.</p> <h2>GETTING A LIST OF ATTRIBUTES FOR A CLASS</h2>
<p>Test2::Harness::Util::HashBase provides a function for retrieving a list of attributes for an Test2::Harness::Util::HashBase class.</p>
<dl> 
<dt>@list = Test2::Harness::Util::HashBase::attr_list($class)</dt> 
 
<dt>@list = $class-&gt;<b>Test2::Harness::Util::HashBase::attr_list()</b></dt> 
<dd>Either form above will work. This will return a list of attributes defined on the object. This list is returned in the attribute definition order, parent class attributes are listed before subclass attributes. Duplicate attributes will be removed before the list is returned. <p><b>Note:</b> This list is used in the &quot;$class-&gt;new(\@ARRAY)&quot; constructor to determine the attribute to which each value will be paired.</p> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for HashBase can be found at <i>http://github.com/Test-More/HashBase/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2017 Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
