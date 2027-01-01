---
title: "Class::MethodMaker::Engine(3)"
name: "class-methodmaker-engine"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-methodmaker-engine/"
description: "Class::MethodMaker::Engine – The parameter passing, method installation & non-data-structure methods of Class::MethodMaker."
---

<p>Class::MethodMaker::Engine – The parameter passing, method installation &amp; non-data-structure methods of Class::MethodMaker.</p> <h2>SYNOPSIS</h2>
<p>This class is for internal implementation only. It is not a public API.</p><p>The non-data-structure methods do form part of the public API, but not called directly: rather, called through the "use"/"import" interface, as for data-structure methods.</p><h2>The Class::MethodMaker Method Installation Engine</h2> <h3>import</h3>
<p>This performs argument parsing ready for calling create_methods. In particular, this is the point at which v1 &amp; v2 calls are distinguished.</p>
<p>This is implicitly called as part of a &quot;use&quot; statement:</p>

<pre>  use Class::MethodMaker
    [ scalar =&gt; [qw/ foo bar baz /],
      new    =&gt; [qw/ new /]        ,
    ];
</pre>
<p>is equivalent to</p>

<pre>  Class::MethodMaker-&gt;import([scalar =&gt; [qw/ foo bar baz /],
                              new    =&gt; [qw/ new /]        ,
                             ]);
</pre>
<p>See perldoc -f use for details of this equivalence.</p>
<p>The methods created are installed into the class calling the import - or more accurately, the first class up the calling stack that is not &quot;Class::MethodMaker&quot; or a subclass thereof.</p>
<dl> 
<dt>SYNOPSIS</dt> 
<dd> <pre>  Class::MethodMaker-&gt;import([scalar =&gt; [+{ -type   =&gt; 'File::Stat',
                                            -forward =&gt; [qw/ mode size /],
                                            '*_foo' =&gt; '*_fig',
                                            '*_gop' =&gt; undef,
                                            '*_bar' =&gt; '*_bar',
                                            '*_hal' =&gt; '*_sal',
                                           },
                                         qw/ -static bob /,
                                        ]
                             ]);
    </pre> </dd>
</dl> <h3>parse_options</h3>
<p>Parse the arguments given to import and call create_methods appropriately. See main text for options syntax.</p>
<dl> 
<dt>SYNOPSIS</dt> 
<dd> <pre>  Class::MethodMaker-&gt;parse_options('TargetClass',
                                    [scalar =&gt;
                                      [{ -type =&gt; 'File::stat',
                                         -forward =&gt; [qw/ mode
                                                          size /],
                                         '*_foo' =&gt; '*_fig',
                                         '*_gop' =&gt; undef,
                                         '*_bar' =&gt; '*_bar',
                                         '*_hal' =&gt; '*_sal',
                                       },
                                       qw( -static bob ),
                                      ]])},
  Class::MethodMaker-&gt;parse_options('TargetClass2',
                                    [scalar =&gt;
                                      ['baz',
                                       { -type =&gt; 'File::stat',
                                         -forward =&gt; [qw/ mode
                                                          size /],
                                         '*_foo' =&gt; '*_fog',
                                         '*_bar' =&gt; '*_bar',
                                         '*_hal' =&gt; '*_sal',
                                       },
                                       qw( -static bob ),
                                      ]],
                                    +{ -type =&gt; 'Math::BigInt', },
                                    +{'*_foo' =&gt; '*_fig',
                                      '*_gop' =&gt; undef,},
                                   )},
    </pre> </dd> 
<dt>ARGUMENTS</dt> 

</dl> <dl> 
<dt>target_class</dt> 
<dd>The class into which to install components</dd> 
<dt>args</dt> 
<dd>The arguments to parse, as a single arrayref.</dd> 
<dt>options</dt> 
<dd>A hashref of options to apply to all components created by this call (subject to overriding by explicit option calls).</dd> 
<dt>renames</dt> 
<dd>A hashref of renames to apply to all components created by this call (subject to overriding by explicit rename calls).</dd>
</dl>  <h3>create_methods</h3>
<p>Add methods to a class. Methods for multiple components may be added this way, but create_methods handles only one set of options. parse_options is responsible for sorting which options to apply to which components, and calling create_methods appropriately.</p>
<dl> 
<dt>SYNOPSIS</dt> 
<dd> <pre>  Class::MethodMaker-&gt;create_methods($target_class,
                                     scalar =&gt; bob,
                                     +{ static =&gt; 1,
                                        type   =&gt; 'File::Stat',
                                        forward =&gt; [qw/ mode size /], },
                                     +{ '*_foo' =&gt; '*_fig',
                                        '*_gop' =&gt; undef,
                                        '*_bar' =&gt; '*_bar',
                                        '*_hal' =&gt; '*_sal', }
                                    );
    </pre> </dd> 
<dt>ARGUMENTS</dt> 

</dl> <dl> 
<dt>targetclass</dt> 
<dd>The class to add methods to.</dd> 
<dt>type</dt> 
<dd>The basic data structure to use for the component, e.g., &quot;scalar&quot;.</dd> 
<dt>compname</dt> 
<dd>Component name. The name must be a valid identifier, i.e., a continuous non-empty string of word (&quot;\w&quot;) characters, of which the first may not be a digit.</dd> 
<dt>options</dt> 
<dd>A hashref. Some options (&quot;static&quot;, &quot;type&quot;, &quot;default&quot;, &quot;default_ctor&quot;) are handled by the auto-extender. These will be invoked if the name is present as a key and the value is true. Any other options are passed through to the method in question. The options should be named as-is; no leading hyphen should be applied (i.e., use &quot;{static =&gt; 1}&quot; not &quot;{-static =&gt; 1}&quot;).</dd> 
<dt>renames</dt> 
<dd>A list of customer renames. It is a hashref from method name to rename. The method name is the generic name (i.e., featuring a &quot;*&quot; to replace with the component name). The rename is the value to rename with. It may itself contain a &quot;*&quot; to replace with the component name. If rename is undef, the method is <i>not</i> installed. For methods that would not be installed by default, use a rename value that is the same as the method name. <p>So, if a type would normally install methods</p>  <pre>  '*_foo', '*_gop', '*_tom'
    </pre> <p>and optionally installs (but not by default)</p>  <pre>  '*_bar', '*_wiz', '*_hal'
    </pre> <p>using a renames value of</p>  <pre>  { '*_foo' =&gt; '*_fig',
    '*_gop' =&gt; undef,
    '*_bar' =&gt; '*_bar',
    '*_hal' =&gt; '*_sal',
  }
    </pre> <p>with a component name of &quot;xx&quot;, then *_foo is installed as &quot;xx_fig&quot;, *_bar is installed as &quot;xx_bar&quot;, *_wiz is not installed, *_hal is installed as &quot;xx_sal&quot;, *_gop is not installed, and *_tom is installed as &quot;xx_tom&quot;.</p> <p>The value may actually be an arrayref, in which case the function may be called by any of the multiple names specified.</p> </dd>
</dl>  <h3>install_methods</h3>
<dl> 
<dt>SYNOPSIS</dt> 
<dd> <pre>  Class::MethodMaker-&gt;install_methods
    ($classname, { incr =&gt; sub { $i++ },
                   decr =&gt; sub { $i-- },
                 }
    );
    </pre> </dd> 
<dt>ARGUMENTS</dt> 

</dl> <dl> 
<dt>target</dt> 
<dd>The class into which the methods are to be installed</dd> 
<dt>methods</dt> 
<dd>The methods to install, as a hashref. Keys are the method names; values are the methods themselves, as code refs.</dd>
</dl>  <h2>Non-data-structure components</h2> <h3>new</h3>
<pre>  use Class::MethodMaker
    [ new =&gt; 'new' ];
</pre>
<p>Creates a basic constructor.</p>
<p>Takes a single string or a reference to an array of strings as its argument. For each string creates a simple method that creates and returns an object of the appropriate class.</p>
<p>The generated method may be called as a class method, as usual, or as in instance method, in which case a new object of the same class as the instance will be created.</p>
<p><i>Options</i></p>
<dl> 
<dt>-hash</dt> 
<dd>The constructor will accept as arguments a list of pairs, from component name to initial value. For each pair, the named component is initialized by calling the method of the same name with the given value. E.g.,  <pre>  package MyClass;
  use Class::MethodMaker
    [ new    =&gt; [qw/ -hash new /],
      scalar =&gt; [qw/ b c /],
    ];
  sub d {
    my $self = shift;
    $self-&gt;{d} = $_[0]
      if @_;
    return $self-&gt;{d};
  }
  package main;
  # The statement below implicitly calls
  # $m-&gt;b(1); $m-&gt;c(2); $m-&gt;d(3)
  # on the newly constructed m.
  my $m = MyClass-&gt;new(b =&gt; 1, c =&gt; 2, d =&gt; 3);
    </pre> <p>Note that this can also call user-supplied methods that have the name of the component.</p> <p>Instead of a list of pairs, a single hashref may also be passed, which will be expanded appropriately. So the above is equivalent to:</p>  <pre>  my $m = MyClass-&gt;new({ b =&gt; 1, c =&gt; 2, d =&gt; 3 });
    </pre> <p><i>Advanced Users:</i> Class::MethodMaker method renaming is taken into account, so even if the &quot;*&quot; method is renamed or removed, this will still work.</p> </dd> 
<dt>-init</dt> 
<dd>This option causes the new method to call an initializer method. The method is called &quot;init&quot; (original, eh?) by default, but the option may be given an alternative value. The init method is passed any arguments that were passed to the constructor, but the method is invoked on the newly constructed instance.  <pre>  use Class::MethodMaker
    [ new =&gt; [qw/ -init new1 /, { -init =&gt; 'bob' } =&gt; 'init2' ]];
    </pre> <p>Constructing with new1 involves an implicit call to &quot;init&quot;, whilst constructing with new2 involves an implicit call to &quot;bob&quot; (<i>instead</i> of &quot;init&quot;).</p> <p>It is the responsibility of the user to ensure that an &quot;init&quot; method (or whatever name) is defined.</p> </dd> 
<dt>-singleton</dt> 
<dd>Creates a basic constructor which only ever returns a single instance of the class: i.e., after the first call, repeated calls to this constructor return the <i>same</i> instance. Note that the instance is instantiated at the time of the first call, not before.</dd>
</dl> <h3>abstract</h3>
<pre>  use Class::MethodMaker
    [ abstract =&gt; [ qw / foo bar baz / ] ];
</pre>
<p>This creates a number of methods that will die if called. This is intended to support the use of abstract methods, that must be overridden in a useful subclass.</p> <h3>copy</h3>
<pre>  use Class::MethodMaker
    [ copy =&gt; [qw/ shallow -deep deep /] ];
</pre>
<p>This creates method that produce a copy of self. The copy is a by default a <i>shallow</i> copy; any references will be shared by the instance upon which the method is called and the returned newborn. One option is taken, &quot;-deep&quot;, which causes the method to create <i>deep</i> copies instead (i.e., references are copied recursively).</p>
<p><b>Implementation Note:</b></p>
<p>Deep copies are performed using the &quot;Storable&quot; module if available, else &quot;Data::Dumper&quot;. The &quot;Storable&quot; module is liable to be much quicker. However, this implementation note is not an API specification: the implementation details are open to change in a future version as faster/better ways of performing a deep copy become available.</p>
<p>Note that deep copying does not currently support the copying of coderefs, ties or XS-based objects.</p> <h2>AUTHOR</h2>
<p>Martyn J. Pearce &lt;fluffy@cpan.org&gt;</p>
