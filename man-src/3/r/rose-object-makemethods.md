---
title: "Rose::Object::MakeMethods(3)"
name: "rose-object-makemethods"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-object-makemethods/"
description: "Rose::Object::MakeMethods – A simple method maker base class."
---

<p>Rose::Object::MakeMethods – A simple method maker base class.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyMethodMaker;
  use Rose::Object::MakeMethods;
  our @ISA = qw(Rose::Object::MakeMethods);
  sub widget
  {
    my($class, $name, $args) = @_;
    my $key = $args-&gt;{'hash_key'} || $name;
    my $interface = $args-&gt;{'interface'} || 'get_set';
    my %methods;
    if($interface =~ /^get_set/)
    {
      $methods{$name} = sub
      {
        my($self) = shift;
        if(@_) { ... }
        ...
        return $self-&gt;{$key};
      };
    }
    if($interface eq 'get_set_delete')
    {
      $methods{"delete_$name"} = sub { ... };
    )
    return \%methods;
  }
  ...
  package MyObject;
  sub new { ... }
  use MyMethodMaker
  (
    'widget --get_set_delete' =&gt; 'foo',
    'widget' =&gt; 
    [
      'bar',
      'baz',
    ]
  );
  ...
  $o = MyObject-&gt;new;
  $o-&gt;foo($bar);
  $o-&gt;delete_foo();
  print $o-&gt;bar . $o-&gt;baz;
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::Object::MakeMethods is the base class for a family of method makers. A method maker is a module that's used to define methods in other packages. The actual method makers are subclasses of Rose::Object::MakeMethods that define the names and options of the different kinds of methods that they can make.</p>
<p>There are method makers that make both object methods and class methods. The object method makers are in the &quot;Rose::Object::MakeMethods::*&quot; namespace. The class method makers are in the &quot;Rose::Class::MakeMethods::*&quot; namespace for the sake of clarity, but still inherit from Class::MethodMaker and therefore share the same method making interface.</p>
<p>Several useful method makers are included under the &quot;Rose::Object::MakeMethods::*&quot; and &quot;Rose::Class::MakeMethods::*&quot; namespaces, mostly for use by other &quot;Rose::*&quot; objects and classes.</p>
<p>This family of modules is not as powerful or flexible as the one that inspired it: Class::MethodMaker. I found that I was only using a tiny corner of the functionality provided by Class::MethodMaker, so I wrote this as a simple, smaller replacement.</p>
<p>The fact that many &quot;Rose::*&quot; modules use Rose::Object::MakeMethods subclasses to make their methods should be considered an implementation detail that can change at any time.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>allow_apparent_reload [BOOL]</b></dt> 
<dd>Get or set an attribute that determines whether or not to allow an attempt to re-make the same method using the same class that made it earlier. The default is true. <p>This issue comes up when a module is forcibly reloaded, e.g., by Apache::Reload or Apache::StatINC. When this happens, all the &quot;make methods&quot; actions will be attempted again. In the absence of the &quot;preserve_existing&quot; or &quot;override_existing&quot; options, the allow_apparent_reload attribute will be consulted. If it's true, and if it appears that the method in question was made by this method-maker class, then it behaves as if the &quot;preserve_existing&quot; option had been passed. If it is false, then a fatal &quot;method redefined&quot; error will occur.</p> </dd> 
<dt><b>import SPEC</b></dt> 
<dd>The &quot;import&quot; class method is mean to be called implicitly as a result of a &quot;use&quot; statement. For example:  <pre>    use Rose::Object::MakeMethods::Generic
    (
      SPEC
    );
    </pre> <p>is roughly equivalent to:</p>  <pre>    require Rose::Object::MakeMethods::Generic;
    Rose::Object::MakeMethods::Generic-&gt;import(SPEC);
    </pre> <p>where SPEC is a series of specifications for the methods to be created. (But don't call import explicitly; use make_methods instead.)</p> <p>In response to each method specification, one or more methods are created.</p> <p>The first part of the SPEC argument is an optional hash reference whose contents are intended to modify the behavior of the method maker class itself, rather than the individual methods being made. There are currently only two valid arguments for this hash:</p> </dd>
</dl> <dl> 
<dt><b>target_class CLASS</b></dt> 
<dd>Specifies that class that the methods will be added to. Defaults to the class from which the call was made. For example, this:  <pre>    use Rose::Object::MakeMethods::Generic
    (
      { target_class =&gt; 'Foo' },
      ...
    );
    </pre> <p>Is equivalent to this:</p>  <pre>    package Foo;
    use Rose::Object::MakeMethods::Generic
    (
      ...
    );
    </pre> <p>In general, the &quot;target_class&quot; argument is omitted since methods are usually indented to end up in the class of the caller.</p> </dd> 
<dt><b>override_existing BOOL</b></dt> 
<dd>By default, attempting to create a method that already exists will result in a fatal error. But if the &quot;override_existing&quot; option is set to a true value, the existing method will be replaced with the generated method.</dd> 
<dt><b>preserve_existing BOOL</b></dt> 
<dd>By default, attempting to create a method that already exists will result in a fatal error. But if the &quot;preserve_existing&quot; option is set to a true value, the existing method will be left unmodified. This option takes precedence over the &quot;override_existing&quot; option.</dd>
</dl> <p>After the optional hash reference full off options intended for the method maker class itself, a series of method specifications should be provided. Each method specification defines one or more named methods. The components of such a specification are:</p>
<ul> <li>The Method Type <p>This is the name of the subroutine that will be called in order to generated the methods (see SUBCLASSING for more information). It describes the nature of the generated method. For example, &quot;scalar&quot;, &quot;array&quot;, &quot;bitfield&quot;, &quot;object&quot;</p> </li> <li>Method Type Arguments <p>Name/value pairs that are passed to the method maker of the specified type in order to modify its behavior.</p> </li> <li>Method Names <p>One or more names for the methods that are to be created. Note that a method maker of a particular type may choose to modify or ignore these names. In the common case, for each method name argument, a single method is created with the same name as the method name argument.</p> </li>
</ul> <p>Given the method type &quot;bitfield&quot; and the method arguments &quot;opt1&quot; and &quot;opt2&quot;, the following examples show all valid forms for method specifications, with equivalent forms grouped together.</p>
<p>Create a bitfield method named &quot;my_bits&quot;:</p>

<pre>   bitfield =&gt; 'my_bits'
   bitfield =&gt; [ 'my_bits' ],
   bitfield =&gt; [ 'my_bits' =&gt; {} ],
</pre>
<p>Create a bitfield method named &quot;my_bits&quot;, passing the &quot;opt1&quot; argument with a value of 2.</p>

<pre>   'bitfield --opt1=2' =&gt; 'my_bits'
   'bitfield --opt1=2' =&gt; [ 'my_bits' ]
   bitfield =&gt; [ 'my_bits' =&gt; { opt1 =&gt; 2 } ]
</pre>
<p>Create a bitfield method named &quot;my_bits&quot;, passing the &quot;opt1&quot; argument with a value of 2 and the &quot;opt2&quot; argument with a value of 7.</p>

<pre>   'bitfield --opt1=2 --opt2=7' =&gt; 'my_bits'
   'bitfield --opt1=2 --opt2=7' =&gt; [ 'my_bits' ]
   bitfield =&gt; [ 'my_bits' =&gt; { opt1 =&gt; 2, opt2 =&gt; 7 } ]
   'bitfield --opt2=7' =&gt; [ 'my_bits' =&gt; { opt1 =&gt; 2 } ]
</pre>
<p>In the case of a conflict between the options specified with the &quot;--name=value&quot; syntax and those provided in the hash reference, the ones in the hash reference take precedence. For example, these are equivalent:</p>

<pre>   'bitfield --opt1=99' =&gt; 'my_bits'
   'bitfield --opt1=5' =&gt; [ 'my_bits' =&gt; { opt1 =&gt; 99 } ]
</pre>
<p>If no value is provided for the first option, and if it is specified using the &quot;--name&quot; syntax, then it is taken as the <i>value</i> of the &quot;interface&quot; option. That is, this:</p>

<pre>    'bitfield --foobar' =&gt; 'my_bits'
</pre>
<p>is equivalent to these:</p>

<pre>    'bitfield --interface=foobar' =&gt; 'my_bits'
    bitfield =&gt; [ my_bits =&gt; { interface =&gt; 'foobar' } ]
</pre>
<p>This shortcut supports the convention that the &quot;interface&quot; option is used to decide which set of methods to create. But it's just a convention; the &quot;interface&quot; option is no different from any of the other options when it is eventually passed to the method maker of a given type.</p>
<p>Any option other than the very first that is specified using the &quot;--name&quot; form and that lacks an explicit value is simply set to 1. That is, this:</p>

<pre>    'bitfield --foobar --baz' =&gt; 'my_bits'
</pre>
<p>is equivalent to these:</p>

<pre>    'bitfield --interface=foobar --baz=1' =&gt; 'my_bits'
    bitfield =&gt; 
    [
      my_bits =&gt; { interface =&gt; 'foobar', baz =&gt; 1 }
    ]
</pre>
<p>Multiple method names can be specified simultaneously for a given method type and set of options. For example, to create methods named &quot;my_bits[1-3]&quot;, all of the same type and with the same options, any of these would work:</p>

<pre>     'bitfield --opt1=2' =&gt; 
     [
       'my_bits1',
       'my_bits2',
       'my_bits3',
     ]
     bitfield =&gt; 
     [
       'my_bits1' =&gt; { opt1 =&gt; 2 },
       'my_bits2' =&gt; { opt1 =&gt; 2 },
       'my_bits3' =&gt; { opt1 =&gt; 2 },
     ]
</pre>
<p>When options are provided using the &quot;--name=value&quot; format, they apply to all methods listed inside the array reference, unless overridden. Here's an example of an override:</p>

<pre>     'bitfield --opt1=2' =&gt; 
     [
       'my_bits1',
       'my_bits2',
       'my_bits3' =&gt; { opt1 =&gt; 999 },
     ]
</pre>
<p>In this case, &quot;my_bits1&quot; and &quot;my_bits2&quot; use &quot;opt1&quot; values of 2, but &quot;my_bits3&quot; uses an &quot;opt1&quot; value of 999. Also note that it's okay to mix bare method names (&quot;my_bits1&quot; and &quot;my_bits2&quot;) with method names that have associated hash reference options (&quot;my_bits3&quot;), all inside the same array reference.</p>
<p>Finally, putting it all together, here's a full example using several different formats.</p>

<pre>    use Rose::Object::MakeMethods::Generic
    (
      { override_existing =&gt; 1 },
      'bitfield' =&gt; [ qw(my_bits other_bits) ],
      'bitfield --opt1=5' =&gt; 
      [
        'a',
        'b',
      ],
      'bitfield' =&gt;
      [
        'c',
        'd' =&gt; { opt2 =&gt; 7 },
        'e' =&gt; { opt1 =&gt; 1 },
        'f' =&gt; { }, # empty is okay too
      ]
    );
</pre>
<p>In the documentation for the various Rose::Object::MakeMethods subclasses, any of the valid forms may be used in the examples.</p> <dl> 
<dt><b>make_methods SPEC</b></dt> 
<dd>This method is equivalent to the &quot;import&quot; method, but makes the intent of the code clearer when it is called explicitly. (The &quot;import&quot; method is only meant to be called implicitly by &quot;use&quot;.)</dd>
</dl> <h2>SUBCLASSING</h2>
<p>In order to make a Rose::Object::MakeMethods subclass that can actually make some methods, simply subclass Rose::Object::MakeMethods and define one subroutine for each method type you want to support.</p>
<p>The subroutine will be passed three arguments when it is called:</p>
<ul> <li>The class of the method maker as a string. This argument is usually ignored unless you are going to call some other class method.</li> <li>The method name. In the common case, a single method with this name is defined, but you are free to do whatever you want with it, including ignoring it.</li> <li>A reference to a hash containing the options for the method.</li>
</ul>
<p>The subroutine is expected to return a reference to a hash containing name/code reference pairs. Note that the subroutine does not actually install the methods. It simple returns the name of each method that is to be installed, along with references to the closures that contain the code for those methods.</p>
<p>This subroutine is called for each <i>name</i> in the method specifier. For example, this would result in three separate calls to the &quot;bitfield&quot; subroutine of the &quot;MyMethodMaker&quot; class:</p>

<pre>    use MyMethodMaker
    (
      bitfield =&gt; 
      [
        'my_bits',
        'your_bits'  =&gt; { size =&gt; 32 },
        'other_bits' =&gt; { size =&gt; 128 },
      ]
    );
</pre>
<p>So why not have the subroutine return a single code reference rather than a reference to a hash of name.code reference pairs? There are two reasons.</p>
<p>First, remember that the name argument (&quot;my_bits&quot;, &quot;your_bits&quot;, &quot;other_bits&quot;) may be modified or ignored by the method maker. The actual names of the methods created are determined by the keys of the hash reference returned by the subroutine.</p>
<p>Second, a single call with a single method name argument may result in the creation more than one method--usually a &quot;family&quot; of methods. For example:</p>

<pre>    package MyObject;
    use MyMethodMaker
    (
      # creates add_book(), delete_book(), and books() methods
      'hash --manip' =&gt; 'book',
    );
    ...
    $o = MyObject-&gt;new(...);
    $o-&gt;add_book($book);
    print join(&quot;\n&quot;, map { $_-&gt;title } $o-&gt;books);
    $o-&gt;delete_book($book);
</pre>
<p>Here, the &quot;hash&quot; method type elected to create three methods by prepending &quot;add_&quot; and &quot;delete_&quot; and appending &quot;s&quot; to the supplied method name argument, &quot;book&quot;.</p>
<p>Anything not specified in this documentation is simply a matter of convention. For example, the Rose::Object::MakeMethods subclasses all use a common set of method options: &quot;hash_key&quot;, &quot;interface&quot;, etc. As you read their documentation, this will become apparent.</p>
<p>Finally, here's an example of a subclass that makes scalar accessors:</p>

<pre>    package Rose::Object::MakeMethods::Generic;
    use strict;
    use Carp();
    use Rose::Object::MakeMethods;
    our @ISA = qw(Rose::Object::MakeMethods);
    sub scalar
    {
      my($class, $name, $args) = @_;
      my %methods;
      my $key = $args-&gt;{'hash_key'} || $name;
      my $interface = $args-&gt;{'interface'} || 'get_set';
      if($interface eq 'get_set_init')
      {
        my $init_method = $args-&gt;{'init_method'} || &quot;init_$name&quot;;
        $methods{$name} = sub
        {
          return $_[0]-&gt;{$key} = $_[1]  if(@_ &gt; 1);
          return defined $_[0]-&gt;{$key} ? $_[0]-&gt;{$key} :
            ($_[0]-&gt;{$key} = $_[0]-&gt;$init_method());
        }
      }
      elsif($interface eq 'get_set')
      {
        $methods{$name} = sub
        {
          return $_[0]-&gt;{$key} = $_[1]  if(@_ &gt; 1);
          return $_[0]-&gt;{$key};
        }
      }
      else { Carp::croak &quot;Unknown interface: $interface&quot; }
      return \%methods;
    }
</pre>
<p>It can be used like this:</p>

<pre>    package MyObject;
    use Rose::Object::MakeMethods::Generic
    (
      scalar =&gt; 
      [
        'power',
        'error',
      ],
      'scalar --get_set_init' =&gt; 'name',
    );
    sub init_name { 'Fred' }
    ...
    $o = MyObject-&gt;new(power =&gt; 5);
    print $o-&gt;name; # Fred
    $o-&gt;power(99) or die $o-&gt;error;
</pre>
<p>This is actually a subset of the code in the actual Rose::Object::MakeMethods::Generic module. See the rest of the &quot;Rose::Object::MakeMethods::*&quot; and &quot;Rose::Class::MakeMethods::*&quot; modules for more examples.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
