---
title: "Class::Accessor::Classy(3)"
name: "class-accessor-classy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-accessor-classy/"
description: "Class::Accessor::Classy – accessors with minimal inheritance"
---

<p>Class::Accessor::Classy – accessors with minimal inheritance</p> <h2>SYNOPSIS</h2>
<pre><code>  package YourPackage;
  use Class::Accessor::Classy;
    with qw(new);              # with a new() method
    ro qw(foo);                # read-only
    rw qw(bar);                # read-write
    rs baz =&gt; \ (my $set_baz); # read-only, plus a secret writer
    # alternatively:
    my $set_bip = rs 'bip';
    ro_c suitcase =&gt; 'red';    # read-only class data
    rw_c hat      =&gt; 'black';  # read-write class data
    rs_c socks    =&gt; \ (my $set_socks) =&gt; undef;
    # alternative secret writer syntax
    my $set_shoes = rs_c shoes =&gt; undef;
    # also class read-only:
    constant seven =&gt; 7;
    constant eight =&gt; this-&gt;seven + 1;
  no  Class::Accessor::Classy;
  # ^-- removes all of the syntax bits from your namespace
  package whatever;
  YourPackage-&gt;set_hat(undef);
  my $obj = YourPackage-&gt;new(foo =&gt; 4, bar =&gt; 2);
  # NOTE I'm thinking of deprecating the get_foo() usage
  warn "foo ", $obj-&gt;foo;
  YourPackage-&gt;$set_socks("tube");</code></pre><h2>About</h2>
<p>This module provides an extremely small-footprint accessor/mutator declaration scheme for fast and convenient object attribute setup. It is intended as a simple and speedy mechanism for preventing hash-key typos rather than a full-blown object system with type checking and so on.</p>
<p>The accessor methods appear as a hidden parent class of your package and generally try to stay out of the way. The accessors and mutators generated are of the form &quot;foo()&quot; and &quot;set_foo()&quot;, respectively.</p> <h2>Frontend</h2>
<p>Unlike other class-modifying code, this is not designed to be inherited from. Instead, you simply use it and get an invisible subclass containing your accessors. If you use the 'no' syntax (to call unimport), you are left with a squeaky-clean namespace.</p>
<p>After 'use' and before 'no', the following pieces of syntax are available.</p> <h3>with</h3>
<p>Add a 'standard' method to your class.</p>
<dl> 
<dt>new</dt> 

</dl> <h3>ro</h3>
<p>Read-only properties (accessors only.)</p>

<pre>  ro qw(foo bar baz);
</pre> <h3>rw</h3>
<p>Define read-write (accessor + mutator) properties.</p>

<pre>  rw qw(foo bar baz);
</pre> <h3>lv</h3>
<p>Properties with lvalue accessors.</p>

<pre>  lv qw(thing deal stuff);
</pre> <h3>ri</h3>
<p>Immutable properties. Once set, further calls to the mutator throw errors.</p>

<pre>  ri qw(foo bar baz);
</pre> <h3>rs</h3>
<p>Read-only properties with a secret mutator.</p>

<pre>  rs foo =&gt; \(my $set_foo);
</pre> <h3>lo</h3>
<p>Read-only list properties. These are stored as an array-ref, but the accessor returns a list.</p>

<pre>  lo qw(foo bar baz);
</pre> <h3>lw</h3>
<p>Read-write list properties. The mutator takes a list.</p>

<pre>  lw 'foo';
</pre>
<p>This defaults to create <b>foo()</b>|<b>get_foo()</b>, <b>set_foo()</b>, and <b>add_foo()</b> methods. Other features are possible here, but currently experimental.</p> <h3>ls</h3>
<p>List property with a secret mutator.</p>

<pre>  ls foo =&gt; \(my $set_foo);
</pre> <h3>this</h3>
<p>A shortcut for your classname. Useful for e.g. defining one constant in terms of another.</p>

<pre>  this-&gt;some_class_method;
</pre> <h3>getter</h3>
<p>Define a custom getter.</p> <h3>setter</h3>
<p>Define a custom setter.</p> <h3>constant</h3>
<p>A class constant.</p>

<pre>  constant foo =&gt; 7;
</pre> <h3>ro_c</h3>
<p>Read-only class method.</p> <h3>rw_c</h3>
<p>A read-write class method, with a default.</p>

<pre>  rw_c foo =&gt; 9;
</pre> <h3>rs_c</h3>
<p>A class method with a secret setter.</p>

<pre>  rs_c bar =&gt; \(my $set_bar) =&gt; 12;
</pre> <h3>in</h3>
<p>Specify the destination package. You need to set this before defining anything else (but it is usually best to just not set it.)</p>

<pre>  in 'why_be_so_secretive';
</pre> <h3>aka</h3>
<p>Add an alias for an existing method.</p>

<pre>  aka have_method =&gt; 'want_method', 'and_also_want';
</pre> <h2>Utilities</h2>
<p>This introspection stuff is unreliable -- don't use it.</p> <h3>find_accessors</h3>
<pre>  @attribs = Class::Accessor::Classy-&gt;find_accessors($class);
</pre> <h3>find_subclasses</h3>
<pre>  @classlist = Class::Accessor::Classy-&gt;find_subclasses($class);
</pre> <h2>Subclassable</h2>
<p>Customized subclasses may override these methods to create a new kind of accessor generator.</p>
<dl> 
<dt>NOTE</dt> 
<dd>You do not subclass Class::Accessor::Classy to construct your objects. <p>If you are just creating MyObject, you are not inheriting any of these methods.</p> <p>The rest of this documentation only pertains to you if you are trying to create something like Class::Accessor::Classy::MyWay.</p> </dd> 
<dt>notation:</dt> 
<dd>Read these as: $CAC = 'Class::Accessor::Classy'; (or whatever subclass you're creating.)</dd>
</dl> <h3>exports</h3>
<pre>  my %exports = $CAC-&gt;exports;
</pre> <h3>import</h3>
<pre>  $CAC-&gt;import;
</pre> <h3>unimport</h3>
<pre>  $CAC-&gt;unimport;
</pre> <h3>create_package</h3>
<p>Creates and returns the package in which the accessors will live. Also pushes the created accessor package into the caller's @ISA.</p>
<p>If it already exists, simply returns the cached value.</p>

<pre>  my $package = $CAC-&gt;create_package(
    class =&gt; $caller,
    in    =&gt; $package, # optional
  );
</pre> <h3>install_sub</h3>
<pre>  $CAC-&gt;install_sub($class, $name, $subref, $note);
</pre> <h3>annotate</h3>
<pre>  $CAC-&gt;annotate($class, $name, $note);
</pre> <h3>get_notes</h3>
<pre>  my %notes = $CAC-&gt;get_notes;
</pre> <h3>make_standards</h3>
<pre>  $CAC-&gt;make_standards($class, @list);
</pre> <h3>_getter</h3>
<p>Returns a compiled getter subref corresponding to whether or not the class has a '--get' method.</p>

<pre>  $CAC-&gt;_getter($class, $item);
</pre> <h3>make_getters</h3>
<pre>  $CAC-&gt;make_getters($class, @list);
</pre> <h3>make_lv_getters</h3>
<pre>  $CAC-&gt;make_lv_getters($class, @list);
</pre> <h3>_setter</h3>
<p>Returns a compiled setter subref corresponding to whether or not the class has a '--set' method.</p>

<pre>  $CAC-&gt;_setter($class, $item);
</pre> <h3>make_setters</h3>
<pre>  $CAC-&gt;make_setters($class, @list);
</pre> <h3>make_immutable</h3>
<p>Creates immutable (one-time-only) setters.</p>

<pre>  CAC-&gt;make_immutable($class, @list);
</pre> <h3>make_secrets</h3>
<pre>  my @names = $CAC-&gt;make_secrets($class, @list);
</pre> <h3>make_aliases</h3>
<p>Constructs 'get_' aliases for a @list of accessors.</p>

<pre>  $CAC-&gt;make_aliases($class, @list);
</pre> <h3>make_aka</h3>
<p>Create a list of alias methods which runtime refer to $realname.</p>

<pre>  $CAC-&gt;make_aka($where, $realname, @aliases);
</pre> <h3>do_eval</h3>
<pre>  my $subref = $package-&gt;do_eval($string, @checks);
</pre> <h2>List Accessors</h2> <h3>make_array_method</h3>
<pre>  $CAC-&gt;make_array_method(
    class     =&gt; $class,
    item      =&gt; $name,
    functions =&gt; [@functions],
    secret    =&gt; $bool,
  );
</pre>
<p>If secret is true, will return the list of names.</p> <h3>_get_array_subs</h3>
<pre>  my %subs = $CAC-&gt;_get_array_subs($name);
</pre> <h2>Class Accessors</h2> <h3>make_class_data</h3>
<pre>  $CAC-&gt;make_class_data($mode, $class, $key, $value);
</pre>
<p>If mode is 'rs', returns the secret setter name.</p> <h2>AUTHOR</h2>
<p>Eric Wilhelm @ &lt;ewilhelm at cpan dot org&gt;</p>
<p>http://scratchcomputing.com/</p> <h2>BUGS</h2>
<p>If you found this module on CPAN, please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>If you pulled this development version from my /svn/, please contact me directly.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2007 Eric L. Wilhelm, All Rights Reserved.</p> <h2>NO WARRANTY</h2>
<p>Absolutely, positively NO WARRANTY, neither express or implied, is offered with this software. You use this software at your own risk. In case of loss, no person or entity owes you anything whatseover. You have been warned.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
