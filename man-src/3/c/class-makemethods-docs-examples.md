---
title: "Class::MakeMethods::Docs::Examples(3)"
name: "class-makemethods-docs-examples"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-docs-examples/"
description: "Class::MakeMethods::Docs::Examples – Sample Declarations and Usage"
---

<p>Class::MakeMethods::Docs::Examples – Sample Declarations and Usage</p> <h2>EXAMPLES</h2>
<p>The following examples indicate some of the capabilities of Class::MakeMethods.</p> <h3>A Contrived Example</h3>
<p>Object-oriented Perl code is widespread -- you've probably seen code like the below a million times:</p>

<pre>  my $obj = MyStruct-&gt;new( foo=&gt;&quot;Foozle&quot;, bar=&gt;&quot;Bozzle&quot; );
  if ( $obj-&gt;foo() =~ /foo/i ) {
    $obj-&gt;bar(&quot;Barbados!&quot;);
  }
</pre>
<p>Here's a possible implementation for the class whose interface is shown above:</p>

<pre>  package MyStruct;
  
  sub new {
    my $callee = shift;
    my $self = bless { @_ }, (ref $callee || $callee);
    return $self;
  }
  sub foo {
    my $self = shift;
    if ( scalar @_ ) {
      $self-&gt;{'foo'} = shift();
    } else {
      $self-&gt;{'foo'}
    }
  }
  sub bar {
    my $self = shift;
    if ( scalar @_ ) {
      $self-&gt;{'bar'} = shift();
    } else {
      $self-&gt;{'bar'}
    }
  }
</pre>
<p>Class::MakeMethods allows you to simply declare those methods to be of a predefined type, and it generates and installs the necessary methods in your package at compile-time.</p>
<p>Here's the equivalent declaration for that same basic class:</p>

<pre>  package MyStruct;
  use Class::MakeMethods::Standard::Hash (
    'new'       =&gt; 'new',
    'scalar'    =&gt; 'foo',
    'scalar'    =&gt; 'bar',
  );
</pre> <h3>A Typical Example</h3>
<p>The following example shows a common case of constructing a class with several types of accessor methods</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Hash (
    new =&gt; 'new',
    scalar =&gt; [ 'foo', 'bar' ],
    array =&gt; 'my_list',
    hash =&gt; 'my_index',
  );
</pre>
<p>This class now has a constructor named new, two scalar accessors named foo and bar, and a pair of reference accessors named my_list and my_index. Typical usage of the class might include calls like the following:</p>

<pre>  my $obj = MyObject-&gt;new( foo =&gt; 'Foozle' );
  print $obj-&gt;foo();
  
  $obj-&gt;bar('Barbados'); 
  print $obj-&gt;bar();
  
  $obj-&gt;my_list(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  print $obj-&gt;my_list(1);
  
  $obj-&gt;my_index('broccoli' =&gt; 'Blah!', 'foo' =&gt; 'Fiddle');
  print $obj-&gt;my_index('foo');
</pre> <h3>Lvalue Accessors</h3>
<p>The Template subclasses support an optional &quot;--lvalue&quot; modifier that causes your accessors method to be marked as returning an lvalue which can be assigned to. (This feature is only available on Perl 5.6 or later.)</p>

<pre>  package MyStruct;
  use Class::MakeMethods::Template::Hash (
    'new'                   =&gt; 'new',
    'scalar --get --lvalue' =&gt; 'foo',
    'array --get --lvalue'  =&gt; 'bar',
  );
  $obj-&gt;foo = &quot;Foozle&quot;;
  print $obj-&gt;foo;
  $obj-&gt;bar = ( 'baz', 'beep', 'boop' );
  print $obj-&gt;bar-&gt;[1]; # beep
</pre> <h3>String and Numeric Accessors</h3>
<p>In addition to the &quot;scalar&quot; accessor supported by the &quot;Standard::*&quot; classes, the Template subclasses also provide specialized accessors that can facilitate the use of specific types of data.</p>
<p>For example, we could declare the following class to hold information about available Perl packages:</p>

<pre>  package MyVersionInfo;
  use Class::MakeMethods::Template::Hash (
    'new'     =&gt; 'new',
    'string'  =&gt; 'package',
    'number'  =&gt; 'version',
  );
  sub summary {
    my $self = shift;
    return $self-&gt;package() . &quot; is at version &quot; . $self-&gt;version()
  }
</pre>
<p>You could use this class as follows:</p>

<pre>  package main;
  use MyVersionInfo;
  
  my $obj = MyVersionInfo-&gt;new( package=&gt;&quot;Class::MakeMethods&quot;);
  $obj-&gt;version( 2.0 );
  print $obj-&gt;summary();
</pre>
<p>These accessors will provide a bit of diagnostic type checking; an attempt to call &quot;$obj-&gt;version(&quot;foo&quot;)&quot; will cause your program to croak.</p> <h3>String Concatenation Interface</h3>
<p>The following defines a get_concat method &quot;i&quot;, and specifies a string to use when joining additional values when this method is called.</p>

<pre>  use Class::MakeMethods::Template::Hash
    'string' =&gt; [ '--get_concat', 'i', { join =&gt; ' - ' } ];
</pre>
<p>(See Class::MakeMethods::Template::Generic for information about the &quot;string&quot; &quot;get_concat&quot; interface.)</p> <h3>Access Control Example</h3>
<p>The following defines a secret_password method, which will croak if it is called from outside of the declaring package.</p>

<pre>  use Class::MakeMethods::Composite::Hash
    'scalar' =&gt; [ 'secret_password' =&gt; { permit =&gt; 'pp' } ];
</pre>
<p>(See Class::MakeMethods::Composite for information about the &quot;permit&quot; modifier.)</p>
<p>For template classes, the same thing is accomplished with '--private':</p>

<pre>  use Class::MakeMethods::Template::Hash
    'scalar' =&gt; [ '--private', 'secret_password' ];
</pre>
<p>(See Class::MakeMethods::Template::Universal for information about the &quot;private&quot; modifier.)</p> <h3>Lazy-Init Interface</h3>
<p>Templapte scalar accessors declared with the &quot;init_and_get&quot; interface can be used for &quot;memoization&quot; or lazy-evaluation for object attributes. If the current accessor value is undefined, they will first call a user-provided init_* method and save its value.</p>

<pre>  package MyWidget;
  use Class::MakeMethods::Template::Hash (
    'new --with_values' =&gt; [ 'new' ],
    'scalar --init_and_get' =&gt; [ 'foo', 'count', 'result' ],
  );
  
  sub init_foo { 
    return 'foofle';
  }
  
  sub init_count {
    return '3';
  }
  
  sub init_result {
    my $self = shift;
    return $self-&gt;foo x $self-&gt;count;
  }
  ...
  
  my $widget = MyWidget-&gt;new();
  print $widget-&gt;result; # output: fooflefooflefoofle
  
  # if values are predefined, the init methods are not used
  my $other_widget = MyWidget-&gt;new( foo =&gt; 'bar', count =&gt; 2 );
  print $widget-&gt;result; # output: barbar
</pre>
<p>(See Class::MakeMethods::Template::Generic for more information about &quot;init_and_get&quot;. This interface is also supported by all of Generic's subclasses, so you can add lazy-init methods for global data, class data, array objects, etc. Unfortunately, to date it is only supported for scalar-value accessors...)</p> <h3>Helper Methods</h3>
<p>Template methods often include similarly-named &quot;helper&quot; methods. For example, specifying the &quot;--with_clear&quot; interface for Template::*:scalar methods creates an extra method for each accessor x named clear_x.</p>

<pre>  package MyClass;
  use Class::MakeMethods::Template::Hash('scalar --with_clear' =&gt; 'foo');
  my $obj = MyClass-&gt;new;
  $obj-&gt;foo(23);
  $obj-&gt;clear_foo;
  print $obj-&gt;foo();
</pre> <h3>Reference Accessor and Helper Methods</h3>
<p>For references to arrays and hashes, the Template subclasses provide accessors with extra &quot;helper methods&quot; to facilitate method-based interaction.</p>
<p>Here's a class whose instances each store a string and an array reference, along with a method to search the directories:</p>

<pre>  package MySearchPath;
  use Class::MakeMethods::Template::Hash (
    'new'     =&gt; 'new',
    'string'  =&gt; 'name',
    'array'   =&gt; 'directories',
  );
  
  sub search {
    my $self = shift; 
    my $target = shift;
    foreach my $dir ( $self-&gt;directories ) {
      my $candidate = $dir . '/' . $target;
      return $candidate if ( -e $candidate );
    }
    return;
  }
</pre>
<p>Note that the directories accessor returns the contents of the array when called in a list context, making it easier to loop over.</p>
<p>And here's a sample usage:</p>

<pre>  package main;
  use MySearchPath;
  
  my $libs = MySearchPath-&gt;new( name=&gt;&quot;libs&quot;, directories=&gt;['/usr/lib'] );
  $libs-&gt;push_directories( '/usr/local/lib' );
  
  print &quot;Searching in &quot; . $libs-&gt;count_directories() . &quot;directories.\n&quot;;
  foreach ( 'libtiff', 'libjpeg' ) {
    my $file = $libs-&gt;search(&quot;$_.so&quot;); 
    print &quot;Checking $_: &quot; . ( $file || 'not found' ) . &quot;\n&quot;;
  }
</pre>
<p>Note the use of the push_* and count_* &quot;helper&quot; accessor methods, which are defined by default for all 'Template::*:array' declarations.</p>
<p>Consult Class::MakeMethods::Template::Generic for more information about the available types of reference accessors, and the various methods they define.</p> <h3>Object Accessors</h3>
<p>There's also a specialized accessor for object references:</p>

<pre>  package MyStruct;
  use Class::MakeMethods::Template::Hash (
    'new'    =&gt; 'new',
    'object' =&gt; [ 'widget' =&gt; {class=&gt;'MyWidgetClass', delegate=&gt;&quot;twiddle&quot;} ],
  );
</pre>
<p>(Note that the &quot;class&quot; and &quot;delegate&quot; values specified above are method parameters, which provide additional information about the &quot;widget&quot; declaration; see &quot;Standard Declaration Syntax&quot; for more information.)</p>
<p>The above declaration creates methods equivalent to the following:</p>

<pre>  package MyStruct;
  sub widget {
    my $self = shift;
    if ( scalar @_ ) { 
      if (ref $_[0] and UNIVERSAL::isa($_[0], 'MyWidgetClass')) { 
        $self-&gt;{widget} = shift;
      } else {
        $self-&gt;{widget} = MyWidgetClass-&gt;new(@_);
      }
    } else {
      return $self-&gt;{widget};
    }
  }
  
  sub clear_widget {
    my $self = shift;
    $self-&gt;{widget} = undef;
  }
  
  sub twiddle { 
    my $self = shift;
    my $obj = $self-&gt;widget() 
      or Carp::croak(&quot;Can't forward twiddle because widget is empty&quot;);
    $obj-&gt;twiddle(@_) 
  }
</pre> <h3>Mixing Object and Global Methods</h3>
<p>Here's a package declaration using two of the included subclasses, &quot;Standard::Hash&quot;, for creating and accessing hash-based objects, and &quot;Basic::Global&quot;, for simple global-value accessors:</p>

<pre>  package MyQueueItem;
  
  use Class::MakeMethods::Standard::Hash (
    new =&gt; { name =&gt; 'new', defaults=&gt;{ foo =&gt; 'Foozle' } },
    scalar =&gt; [ 'foo', 'bar' ],
    hash =&gt; 'history'
  );
  
  use Class::MakeMethods::Basic::Global (
    scalar =&gt; 'Debug',
    array  =&gt; 'InQueue',
  );
  
  sub AddQueueItem {
    my $class = shift;
    my $instance = shift;
    $instance-&gt;history('AddQueueItem' =&gt; time());
    $class-&gt;InQueue([0, 0], $instance);    
  }
  
  sub GetQueueItem {
    my $class = shift;
    $class-&gt;InQueue([0, 1], []) or $class-&gt;new
  }
</pre> <h3>Adding Custom Initialization to Constructors</h3>
<p>Frequently you'll want to provide some custom code to initialize new objects of your class. Most of the *:new constructor methods provides a way to ensure that this code is consistently called every time a new instance is created.</p>
<dl> 
<dt>Composite::Hash:new { post_rules =&gt; [] }</dt> 
<dd>The Composite classes allow you to add pre- and post-operations to any method, so you can pass in a code-ref to be executed after the <b>new()</b> method.  <pre>  package MyClass;
  
  sub new_post_init {
    my $self = ${(pop)-&gt;{result}}; # get result of original new()
    length($self-&gt;foo) or $self-&gt;foo('FooBar');   # default value
    warn &quot;Initialized new object '$self'&quot;;       
  }
  
  use Class::MakeMethods (
    'Composite::Hash:new' =&gt; [
        'new' =&gt; { post_rules=&gt;[ \&amp;new_post_init ] } 
    ],
    'Composite::Hash:scalar' =&gt; 'foo;,
  );
  ... 
  package main;
  my $self = MyClass-&gt;new( foo =&gt; 'Foozle' )
    </pre> </dd> 
<dt>Template::Hash:new --and_then_init</dt> 
<dd>Use 'Template::Hash:new --and_then_init', which will first create the object and initialize it with the provided values, and then call an <b>init()</b> method on the new object before returning it.  <pre>  package MyClass;
  use Class::MakeMethods::Template::Hash (
    'new --and_then_init' =&gt; 'new'
    'string'  =&gt; 'foo'
  );
  sub init {
    my $self = shift;
    length($self-&gt;foo) or $self-&gt;foo('FooBar');   # default value
    warn &quot;Initialized new object '$self'&quot;;       
  }
  ... 
  package main;
  my $self = MyClass-&gt;new( foo =&gt; 'Foozle' )
    </pre> </dd> 
<dt>Template::Hash:new --with_init</dt> 
<dd>If you don't want your constructor to use the default hash-of-method-names style of initialization, use 'Template::Hash:new --with_init', which will create an empty object, pass its arguments to the <b>init()</b> method on the new object, and then return it.  <pre>  package MyClass;
  use Class::MakeMethods::Template::Hash (
    'new --with_init' =&gt; 'new'
    'string'  =&gt; 'foo'
  );
  sub init {
    my $self = shift;
    $self-&gt;foo( shift || 'FooBar' ); # init with arg or default
    warn &quot;Initialized new object '$self'&quot;;       
  }
  ... 
  package main;
  my $self = MyClass-&gt;new( 'Foozle' )
    </pre> </dd>
</dl>
<p>Some additional notes about these constructors:</p>
<ul> <li>The &quot;Template::*:new&quot; methods allow you to specify a name for your method other than &quot;init&quot; by passing the &quot;init_method&quot; parameter:  <pre>  use Class::MakeMethods::Template::Hash (
    'new --and_then_init' =&gt; [ 
        'new' =&gt; { init_method =&gt;  'my_init' } 
    ],
  );
    </pre> </li> <li>If you know that you're not going to have a complex class hierarchy, you can reduce resource consumption a bit by changing the above declarations from &quot;*::Hash&quot; to &quot;*::Array&quot; so your objects end up as blessed arrays rather than blessed hashes.</li>
</ul> <h3>Changing Method Names</h3>
<p>The Template subclasses allow you to control the names assigned to the methods you generate by selecting from several naming interfaces.</p>
<p>For example, the accessors declared above use a default, Perl-ish style interface, in which a single method can be called without an argument to retrieve the value, or with an argument to set it. However, you can also select a more Java-like syntax, with separate get* and set* methods, by including the '--java' template specification:</p>

<pre>  package MyStruct;
  use Class::MakeMethods::Template::Hash (
    'new'     =&gt; 'new',
    'scalar'  =&gt; '--java Foo',
  );
</pre>
<p>(Note that the declaration of Foo could also have been written as 'scalar --java' =&gt; 'Foo' or &quot;'scalar' =&gt; ['--java', 'Foo']&quot;, or &quot;'scalar' =&gt; [ 'foo' =&quot; { 'interface'=&gt;'java' } ], all of which are interpreted identically; see the Class::MakeMethods section on &quot;Argument Normalization&quot; for details.)</p>
<p>Usage of this accessor would then be as follows:</p>

<pre>  package main;
  use MyStruct;
  
  my $obj = MyStruct-&gt;new( setFoo =&gt; &quot;Foozle&quot; );
  print $obj-&gt;getFoo();
  $obj-&gt;setFoo(&quot;Bozzle&quot;);
</pre> <h3>Selecting Specific Helper Methods</h3>
<p>You can use the ability to specify interfaces to select specific helper methods rather than getting the default collection.</p>
<p>For example, let's say you wanted to use a Template::Hash:array, but you only wanted two methods to be installed in your class, a <b>foo()</b> accessor and a <b>shift_foo()</b> mutator. Any of the below combinations of syntax should do the trick:</p>

<pre>  use Class::MakeMethods::Template::Hash
    'array' =&gt; [
      'foo' =&gt; { interface=&gt;{'foo'=&gt;'get_set', 'shift_foo'=&gt;'shift'} },
    ];
</pre>
<p>If you're going to have a lot of methods with the same interface, you could pre-declare a named interface once and use it repeatedly:</p>

<pre>  BEGIN {
    require Class::MakeMethods::Template::Hash;
    Class::MakeMethods::Template::Hash-&gt;named_method('array')-&gt;
        {'interface'}-&gt;{'my_get_set_shift'} =
            { '*'=&gt;'get_set', 'shift_*'=&gt;'shift' };
  }
  use Class::MakeMethods::Template::Hash
    'array --my_get_set_shift' =&gt; [ 'foo', 'bar' ];
</pre> <h3>Tree Structure Example</h3>
<p>In this example we will create a pair of classes with references to other objects.</p>
<p>The first class is a single-value data object implemented as a reference to a scalar.</p>

<pre>  package MyTreeData;
  use Class::MakeMethods::Template::Scalar (
    'new'     =&gt; 'new',
    'string'  =&gt; 'value',
  );
</pre>
<p>The second class defines a node in a tree, with a constructor, an accessor for a data object from the class above, and accessors for a list of child nodes.</p>

<pre>  package MyTreeNode;
  use Class::MakeMethods::Template::Hash (
    'new'     =&gt; 'new',
    'object -class MyTreeData'  =&gt; 'data',
    'array_of_objects -class MyTreeNode' =&gt; 'children',
  );
  
  sub depth_first_data {
    my $self = shift;
    return $self-&gt;data, map { $_-&gt;depth_first_data() } $self-&gt;children;
  }
</pre>
<p>Here's a sample of how the above classes could be used in a program.</p>

<pre>  package main;
  use MyTreeData;
  use MyTreeNode;
  my $node = MyTreeNode-&gt;new( 
      data =&gt; { value=&gt;'data1' }, 
      children =&gt; [ { value=&gt;'data3' } ] 
  );
  $node-&gt;push_children( MyTreeNode-&gt;new( data =&gt; { value=&gt;'data2' } ) );
  
  foreach my $data ( $node-&gt;depth_first_data ) {
    print $data-&gt;value();
  }
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p> <h3>Annotated Tutorials</h3>
<p>Ron Savage has posted a pair of annotated examples, linked to below. Each demonstrates building a class with MakeMethods, and each includes scads of comments that walk you through the logic and demonstrate how the various methods work together.</p>

<pre>  http://savage.net.au/Perl-tutorials.html
  http://savage.net.au/Perl-tutorials/tut-33.tgz
  http://savage.net.au/Perl-tutorials/tut-34.tgz
</pre>
