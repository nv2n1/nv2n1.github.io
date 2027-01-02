---
title: "Object::InsideOut(3)"
name: "object-insideout"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-insideout/"
description: "Object::InsideOut – Comprehensive inside-out object support module"
---

<p>Object::InsideOut – Comprehensive inside-out object support module</p> <h2>VERSION</h2>
<p>This document describes Object::InsideOut version 4.05</p> <h2>SYNOPSIS</h2>
<pre><code> package My::Class; {
     use Object::InsideOut;
     # Numeric field
     #   With combined get+set accessor
     my @data
            :Field
            :Type(numeric)
            :Accessor(data);
     # Takes 'INPUT' (or 'input', etc.) as a mandatory parameter to -&gt;new()
     my %init_args :InitArgs = (
         'INPUT' =&gt; {
             'Regex'     =&gt; qr/^input$/i,
             'Mandatory' =&gt; 1,
             'Type'      =&gt; 'numeric',
         },
     );
     # Handle class-specific args as part of -&gt;new()
     sub init :Init
     {
         my ($self, $args) = @_;
         # Put 'input' parameter into 'data' field
         $self-&gt;set(\@data, $args-&gt;{'INPUT'});
     }
 }
 package My::Class::Sub; {
     use Object::InsideOut qw(My::Class);
     # List field
     #   With standard 'get_X' and 'set_X' accessors
     #   Takes 'INFO' as an optional list parameter to -&gt;new()
     #     Value automatically added to @info array
     #     Defaults to [ 'empty' ]
     my @info
            :Field
            :Type(list)
            :Standard(info)
            :Arg('Name' =&gt; 'INFO', 'Default' =&gt; 'empty');
 }
 package Foo; {
     use Object::InsideOut;
     # Field containing My::Class objects
     #   With combined accessor
     #   Plus automatic parameter processing on object creation
     my @foo
            :Field
            :Type(My::Class)
            :All(foo);
 }
 package main;
 my $obj = My::Class::Sub-&gt;new('Input' =&gt; 69);
 my $info = $obj-&gt;get_info();               # [ 'empty' ]
 my $data = $obj-&gt;data();                   # 69
 $obj-&gt;data(42);
 $data = $obj-&gt;data();                      # 42
 $obj = My::Class::Sub-&gt;new('INFO' =&gt; 'help', 'INPUT' =&gt; 86);
 $data = $obj-&gt;data();                      # 86
 $info = $obj-&gt;get_info();                  # [ 'help' ]
 $obj-&gt;set_info(qw(foo bar baz));
 $info = $obj-&gt;get_info();                  # [ 'foo', 'bar', 'baz' ]
 my $foo_obj = Foo-&gt;new('foo' =&gt; $obj);
 $foo_obj-&gt;foo()-&gt;data();                   # 86</code></pre><h2>DESCRIPTION</h2>
<p>This module provides comprehensive support for implementing classes using the inside-out object model.</p>
<p>Object::InsideOut implements inside-out objects as anonymous scalar references that are blessed into a class with the scalar containing the ID for the object (usually a sequence number). For Perl 5.8.3 and later, the scalar reference is set as <b>read-only</b> to prevent <i>accidental</i> modifications to the ID. Object data (i.e., fields) are stored within the class's package in either arrays indexed by the object's ID, or hashes keyed to the object's ID.</p>
<p>The virtues of the inside-out object model over the <i>blessed hash</i> object model have been extolled in detail elsewhere. See the informational links under &quot;SEE ALSO&quot;. Briefly, inside-out objects offer the following advantages over <i>blessed hash</i> objects:</p>
<ul> <li>Encapsulation <p>Object data is enclosed within the class's code and is accessible only through the class-defined interface.</p> </li> <li>Field Name Collision Avoidance <p>Inheritance using <i>blessed hash</i> classes can lead to conflicts if any classes use the same name for a field (i.e., hash key). Inside-out objects are immune to this problem because object data is stored inside each class's package, and not in the object itself.</p> </li> <li>Compile-time Name Checking <p>A common error with <i>blessed hash</i> classes is the misspelling of field names:</p>  <pre> $obj-&gt;{'coment'} = 'Say what?';   # Should be 'comment' not 'coment'
    </pre> <p>As there is no compile-time checking on hash keys, such errors do not usually manifest themselves until runtime.</p> <p>With inside-out objects, <i>text</i> hash keys are not used for accessing field data. Field names and the data index (i.e., $$self) are checked by the Perl compiler such that any typos are easily caught using &quot;perl -c&quot;.</p>  <pre> $coment[$$self] = $value;    # Causes a compile-time error
    # or with hash-based fields
 $comment{$$self} = $value;   # Also causes a compile-time error
    </pre> </li>
</ul>
<p>Object::InsideOut offers all the capabilities of other inside-out object modules with the following additional key advantages:</p>
<ul> <li>Speed <p>When using arrays to store object data, Object::InsideOut objects are as much as 40% faster than <i>blessed hash</i> objects for fetching and setting data, and even with hashes they are still several percent faster than <i>blessed</i> <i>hash</i> objects.</p> </li> <li>Threads <p>Object::InsideOut is thread safe, and thoroughly supports sharing objects between threads using threads::shared.</p> </li> <li>Flexibility <p>Allows control over object ID specification, accessor naming, parameter name matching, and much more.</p> </li> <li>Runtime Support <p>Supports classes that may be loaded at runtime (i.e., using &quot;eval { require ...; };&quot;). This makes it usable from within mod_perl, as well. Also supports additions to class hierarchies, and dynamic creation of object fields during runtime.</p> </li> <li>Exception Objects <p>Object::InsideOut uses Exception::Class for handling errors in an OO-compatible manner.</p> </li> <li>Object Serialization <p>Object::InsideOut has built-in support for object dumping and reloading that can be accomplished in either an automated fashion or through the use of class-supplied subroutines. Serialization using Storable is also supported.</p> </li> <li>Foreign Class Inheritance <p>Object::InsideOut allows classes to inherit from foreign (i.e., non-Object::InsideOut) classes, thus allowing you to sub-class other Perl class, and access their methods from your own objects.</p> </li> <li>Introspection <p>Obtain constructor parameters and method metadata for Object::InsideOut classes.</p> </li>
</ul> <h2>CLASSES</h2>
<p>To use this module, each of your classes will start with &quot;use Object::InsideOut;&quot;:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     ...
 }
</pre>
<p>Sub-classes (child classes) inherit from base classes (parent classes) by telling Object::InsideOut what the parent class is:</p>

<pre> package My::Sub; {
     use Object::InsideOut qw(My::Parent);
     ...
 }
</pre>
<p>Multiple inheritance is also supported:</p>

<pre> package My::Project; {
     use Object::InsideOut qw(My::Class Another::Class);
     ...
 }
</pre>
<p>Object::InsideOut acts as a replacement for the &quot;base&quot; pragma: It loads the parent module(s), calls their &quot;-&gt;import()&quot; methods, and sets up the sub-class's @ISA array. Therefore, you should not &quot;use base ...&quot; yourself, nor try to set up @ISA arrays. Further, you should not use a class's @ISA array to determine a class's hierarchy: See &quot;INTROSPECTION&quot; for details on how to do this.</p>
<p>If a parent class takes parameters (e.g., symbols to be exported via Exporter), enclose them in an array ref (mandatory) following the name of the parent class:</p>

<pre> package My::Project; {
     use Object::InsideOut 'My::Class'      =&gt; [ 'param1', 'param2' ],
                           'Another::Class' =&gt; [ 'param' ];
     ...
 }
</pre> <h2>OBJECTS</h2> <h3>Object Creation</h3>
<p>Objects are created using the &quot;-&gt;new()&quot; method which is exported by Object::InsideOut to each class, and is invoked in the following manner:</p>

<pre> my $obj = My::Class-&gt;new();
</pre>
<p>Object::InsideOut then handles all the messy details of initializing the object in each of the classes in the invoking class's hierarchy. As such, classes do not (normally) implement their own &quot;-&gt;new()&quot; method.</p>
<p>Usually, object fields are initially populated with data as part of the object creation process by passing parameters to the &quot;-&gt;new()&quot; method. Parameters are passed in as combinations of &quot;key =&gt; value&quot; pairs and/or hash refs:</p>

<pre> my $obj = My::Class-&gt;new('param1' =&gt; 'value1');
     # or
 my $obj = My::Class-&gt;new({'param1' =&gt; 'value1'});
     # or even
 my $obj = My::Class-&gt;new(
     'param_X' =&gt; 'value_X',
     'param_Y' =&gt; 'value_Y',
     {
         'param_A' =&gt; 'value_A',
         'param_B' =&gt; 'value_B',
     },
     {
         'param_Q' =&gt; 'value_Q',
     },
 );
</pre>
<p>Additionally, parameters can be segregated in hash refs for specific classes:</p>

<pre> my $obj = My::Class-&gt;new(
     'foo' =&gt; 'bar',
     'My::Class'      =&gt; { 'param' =&gt; 'value' },
     'Parent::Class'  =&gt; { 'data'  =&gt; 'info'  },
 );
</pre>
<p>The initialization methods for both classes in the above will get 'foo' =&gt; 'bar', &quot;My::Class&quot; will also get 'param' =&gt; 'value', and &quot;Parent::Class&quot; will also get 'data' =&gt; 'info'. In this scheme, class-specific parameters will override general parameters specified at a higher level:</p>

<pre> my $obj = My::Class-&gt;new(
     'default' =&gt; 'bar',
     'Parent::Class'  =&gt; { 'default' =&gt; 'baz' },
 );
</pre>
<p>&quot;My::Class&quot; will get 'default' =&gt; 'bar', and &quot;Parent::Class&quot; will get 'default' =&gt; 'baz'.</p>
<p>Calling &quot;-&gt;new()&quot; on an object works, too, and operates the same as calling &quot;-&gt;new()&quot; for the class of the object (i.e., &quot;$obj-&gt;new()&quot; is the same as &quot;ref($obj)-&gt;new()&quot;).</p>
<p>How the parameters passed to the &quot;-&gt;new()&quot; method are used to initialize the object is discussed later under &quot;OBJECT INITIALIZATION&quot;.</p>
<p>NOTE: You cannot create objects from Object::InsideOut itself:</p>

<pre> # This is an error
 # my $obj = Object::InsideOut-&gt;new();
</pre>
<p>In this way, Object::InsideOut is not an object class, but functions more like a pragma.</p> <h3>Object IDs</h3>
<p>As stated earlier, this module implements inside-out objects as anonymous, read-only scalar references that are blessed into a class with the scalar containing the ID for the object.</p>
<p>Within methods, the object is passed in as the first argument:</p>

<pre> sub my_method
 {
     my $self = shift;
     ...
 }
</pre>
<p>The object's ID is then obtained by dereferencing the object: $$self. Normally, this is only needed when accessing the object's field data:</p>

<pre> my @my_field :Field;
 sub my_method
 {
     my $self = shift;
     ...
     my $data = $my_field[$$self];
     ...
 }
</pre>
<p>At all other times, and especially in application code, the object should be treated as an <i>opaque</i> entity.</p> <h2>ATTRIBUTES</h2>
<p>Much of the power of Object::InsideOut comes from the use of <i>attributes</i>: <i>Tags</i> on variables and subroutines that the attributes module sends to Object::InsideOut at compile time. Object::InsideOut then makes use of the information in these tags to handle such operations as object construction, automatic accessor generation, and so on.</p>
<p>(Note: The use of attributes is not the same thing as source filtering.)</p>
<p>An attribute consists of an identifier preceded by a colon, and optionally followed by a set of parameters in parentheses. For example, the attributes on the following array declare it as an object field, and specify the generation of an accessor method for that field:</p>

<pre> my @level :Field :Accessor(level);
</pre>
<p>When multiple attributes are assigned to a single entity, they may all appear on the same line (as shown above), or on separate lines:</p>

<pre> my @level
     :Field
     :Accessor(level);
</pre>
<p>However, due to limitations in the Perl parser, the entirety of any one attribute must be on a single line:</p>

<pre> # This doesn't work
 # my @level
 #     :Field
 #     :Accessor('Name'   =&gt; 'level',
 #               'Return' =&gt; 'Old');
 # Each attribute must be all on one line
 my @level
     :Field
     :Accessor('Name' =&gt; 'level', 'Return' =&gt; 'Old');
</pre>
<p>For Object::InsideOut's purposes, the case of an attribute's name does not matter:</p>

<pre> my @data :Field;
    # or
 my @data :FIELD;
</pre>
<p>However, by convention (as denoted in the attributes module), an attribute's name should not be all lowercase.</p> <h2>FIELDS</h2> <h3>Field Declarations</h3>
<p>Object data fields consist of arrays within a class's package into which data are stored using the object's ID as the array index. An array is declared as being an object field by following its declaration with the &quot;:Field&quot; attribute:</p>

<pre> my @info :Field;
</pre>
<p>Object data fields may also be hashes:</p>

<pre> my %data :Field;
</pre>
<p>However, as array access is as much as 40% faster than hash access, you should stick to using arrays. See &quot;HASH ONLY CLASSES&quot; for more information on when hashes may be required.</p> <h3>Getting Data</h3>
<p>In class code, data can be fetched directly from an object's field array (hash) using the object's ID:</p>

<pre> $data = $field[$$self];
     # or
 $data = $field{$$self};
</pre> <h3>Setting Data</h3>
<p>Analogous to the above, data can be put directly into an object's field array (hash) using the object's ID:</p>

<pre> $field[$$self] = $data;
     # or
 $field{$$self} = $data;
</pre>
<p>However, in threaded applications that use data sharing (i.e., use &quot;threads::shared&quot;), the above will not work when the object is shared between threads and the data being stored is either an array, hash or scalar reference (this includes other objects). This is because the $data must first be converted into shared data before it can be put into the field.</p>
<p>Therefore, Object::InsideOut automatically exports a method called &quot;-&gt;set()&quot; to each class. This method should be used in class code to put data into object fields whenever there is the possibility that the class code may be used in an application that uses threads::shared (i.e., to make your class code <b>thread-safe</b>). The &quot;-&gt;set()&quot; method handles all details of converting the data to a shared form, and storing it in the field.</p>
<p>The &quot;-&gt;set()&quot; method, requires two arguments: A reference to the object field array/hash, and the data (as a scalar) to be put in it:</p>

<pre> my @my_field :Field;
 sub store_data
 {
     my ($self, $data) = @_;
     ...
     $self-&gt;set(\@my_field, $data);
 }
</pre>
<p>To be clear, the &quot;-&gt;set()&quot; method is used inside class code; not application code. Use it inside any object methods that set data in object field arrays/hashes.</p>
<p>In the event of a method naming conflict, the &quot;-&gt;set()&quot; method can be called using its fully-qualified name:</p>

<pre> $self-&gt;Object::InsideOut::set(\@field, $data);
</pre> <h2>OBJECT INITIALIZATION</h2>
<p>As stated in &quot;Object Creation&quot;, object fields are initially populated with data as part of the object creation process by passing &quot;key =&gt; value&quot; parameters to the &quot;-&gt;new()&quot; method. These parameters can be processed automatically into object fields, or can be passed to a class-specific object initialization subroutine.</p> <h3>Field-Specific Parameters</h3>
<p>When an object creation parameter corresponds directly to an object field, you can specify for Object::InsideOut to automatically place the parameter into the field by adding the &quot;:Arg&quot; attribute to the field declaration:</p>

<pre> my @foo :Field :Arg(foo);
</pre>
<p>For the above, the following would result in $val being placed in &quot;My::Class&quot;'s @foo field during object creation:</p>

<pre> my $obj = My::Class-&gt;new('foo' =&gt; $val);
</pre> <h3>Object Initialization Subroutines</h3>
<p>Many times, object initialization parameters do not correspond directly to object fields, or they may require special handling. For these, parameter processing is accomplished through a combination of an &quot;:InitArgs&quot; labeled hash, and an &quot;:Init&quot; labeled subroutine.</p>
<p>The &quot;:InitArgs&quot; labeled hash specifies the parameters to be extracted from the argument list supplied to the &quot;-&gt;new()&quot; method. Those parameters (and only those parameters) which match the keys in the &quot;:InitArgs&quot; hash are then packaged together into a single hash ref. The newly created object and this parameter hash ref are then sent to the &quot;:Init&quot; subroutine for processing.</p>
<p>Here is an example of a class with an <i>automatically handled</i> field and an <i>:Init handled</i> field:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     # Automatically handled field
     my @my_data  :Field  :Acc(data)  :Arg(MY_DATA);
     # ':Init' handled field
     my @my_field :Field;
     my %init_args :InitArgs = (
         'MY_PARAM' =&gt; '',
     );
     sub _init :Init
     {
         my ($self, $args) = @_;
         if (exists($args-&gt;{'MY_PARAM'})) {
             $self-&gt;set(\@my_field, $args-&gt;{'MY_PARAM'});
         }
     }
     ...
 }
</pre>
<p>An object for this class would be created as follows:</p>

<pre> my $obj = My::Class-&gt;new('MY_DATA'  =&gt; $dat,
                          'MY_PARAM' =&gt; $parm);
</pre>
<p>This results in, first of all, $dat being placed in the object's @my_data field because the &quot;MY_DATA&quot; key is specified in the &quot;:Arg&quot; attribute for that field.</p>
<p>Then, &quot;_init&quot; is invoked with arguments consisting of the object (i.e., $self) and a hash ref consisting only of &quot;{ 'MY_PARAM' =&gt; $param }&quot; because the key &quot;MY_PARAM&quot; is specified in the &quot;:InitArgs&quot; hash. &quot;_init&quot; checks that the parameter &quot;MY_PARAM&quot; exists in the hash ref, and then (since it does exist) adds $parm to the object's @my_field field.</p>
<dl> 
<dt>Setting Data</dt> 
<dd>Data processed by the &quot;:Init&quot; subroutine may be placed directly into the class's field arrays (hashes) using the object's ID (i.e., $$self):  <pre> $my_field[$$self] = $args-&gt;{'MY_PARAM'};
    </pre> <p>However, as shown in the example above, it is strongly recommended that you use the -&gt;<b>set()</b> method:</p>  <pre> $self-&gt;set(\@my_field, $args-&gt;{'MY_PARAM'});
    </pre> <p>which handles converting the data to a shared format when needed for applications using threads::shared.</p> </dd> 
<dt>All Parameters</dt> 
<dd>The &quot;:InitArgs&quot; hash and the &quot;:Arg&quot; attribute on fields act as filters that constrain which initialization parameters are and are not sent to the &quot;:Init&quot; subroutine. If, however, a class does not have an &quot;:InitArgs&quot; hash <b>and</b> does not use the &quot;:Arg&quot; attribute on any of its fields, then its &quot;:Init&quot; subroutine (if it exists, of course) will get all the initialization parameters supplied to the &quot;-&gt;new()&quot; method.</dd>
</dl> <h3>Mandatory Parameters</h3>
<p>Field-specific parameters may be declared mandatory as follows:</p>

<pre> my @data :Field
          :Arg('Name' =&gt; 'data', 'Mandatory' =&gt; 1);
</pre>
<p>If a mandatory parameter is missing from the argument list to &quot;-&gt;new()&quot;, an error is generated.</p>
<p>For &quot;:Init&quot; handled parameters, use:</p>

<pre> my %init_args :InitArgs = (
     'data' =&gt; {
         'Mandatory' =&gt; 1,
     },
 );
</pre>
<p>&quot;Mandatory&quot; may be abbreviated to &quot;Mand&quot;, and &quot;Required&quot; or &quot;Req&quot; are synonymous.</p> <h3>Default Values</h3>
<p>For optional parameters, defaults can be specified for field-specific parameters using either of these syntaxes:</p>

<pre> my @data :Field
          :Arg('Name' =&gt; 'data', 'Default' =&gt; 'foo');
 my @info :Field  :Arg(info)  :Default('bar');
</pre>
<p>If an optional parameter with a specified default is missing from the argument list to &quot;-&gt;new()&quot;, then the default is assigned to the field when the object is created (before the &quot;:Init&quot; subroutine, if any, is called).</p>
<p>The format for &quot;:Init&quot; handled parameters is:</p>

<pre> my %init_args :InitArgs = (
     'data' =&gt; {
         'Default' =&gt; 'foo',
     },
 );
</pre>
<p>In this case, if the parameter is missing from the argument list to &quot;-&gt;new()&quot;, then the parameter key is paired with the default value and added to the &quot;:Init&quot; argument hash ref (e.g., &quot;{ 'data' =&gt; 'foo' }&quot;).</p>
<p>Fields can also be assigned a default value even if not associated with an initialization parameter:</p>

<pre> my @hash  :Field  :Default({});
 my @tuple :Field  :Default([1, 'bar']);
</pre>
<p>Note that when using &quot;:Default&quot;, the value must be properly structured Perl code (e.g., strings must be quoted as illustrated above).</p>
<p>&quot;Default&quot; and &quot;:Default&quot; may be abbreviated to &quot;Def&quot; and &quot;:Def&quot; respectively.</p>
<p><i>Generated Default Values</i></p>
<p>It is also possible to <i>generate</i> default values on a per object basis by using code in the &quot;:Default&quot; directive.</p>

<pre> my @IQ :Field  :Default(50 + rand 100);
 my @ID :Field  :Default(our $next; ++$next);
</pre>
<p>The above, for example, will initialize the &quot;IQ&quot; attribute of each new object to a different random number, while its &quot;ID&quot; attribute will be initialized with a sequential integer.</p>
<p>The code in a &quot;:Default&quot; specifier can also refer to the object being initialized, either as $_[0] or as $self. For example:</p>

<pre> my @unique_ID :Field  :Default($self-&gt;gen_unique_ID);
</pre>
<p>Any code specified as a default will <i>not</i> have access to the surrounding lexical scope. For example, this will not work:</p>

<pre> my $MAX = 100;
 my $MIN = 0;
 my @bar :Field
         :Default($MIN + rand($MAX-$MIX));     # Error
</pre>
<p>For anything lexical or complex, you should factor the initializer out into a utility subroutine:</p>

<pre> sub _rand_max :Restricted
 {
     $MIN + rand($MAX-$MIX)
 }
 my @bar :Field
         :Default(_rand_max);
</pre>
<p>When specifying a generated default using the &quot;Default&quot; tag inside an &quot;:Arg&quot; directive, you will need to wrap the code in a &quot;sub { }&quot;, and $_[0] (but not $self) can be used to access the object being initialized:</p>

<pre> my @baz :Field
         :Arg(Name =&gt; 'baz', Default =&gt; sub { $_[0]-&gt;biz });
</pre>
<p>System functions need to similarly be wrapped in &quot;sub { }&quot;:</p>

<pre> my @rand :Field
          :Type(numeric)
          :Arg(Name =&gt; 'Rand', Default =&gt; sub { rand });
</pre>
<p>Subroutines can be accessed using a code reference:</p>

<pre> my @data :Field
          :Arg(Name =&gt; 'Data', Default =&gt; \&amp;gen_default);
</pre>
<p>On the other hand, the above can also be simplified by using the &quot;:Default&quot; directive instead:</p>

<pre> my @baz  :Field  :Arg(baz)   :Default($self-&gt;biz);
 my @rand :Field  :Arg(Rand)  :Default(rand)  :Type(numeric);
 my @data :Field  :Arg(Data)  :Default(gen_default);
</pre>
<p>Using generated defaults in the &quot;:InitArgs&quot; hash requires the use of the same types of syntax as with the &quot;Default&quot; tag in an &quot;:Arg&quot; directive:</p>

<pre> my %init_args :InitArgs = (
     'Baz' =&gt; {
         'Default' =&gt; sub { $_[0]-&gt;biz },
     },
     'Rand' =&gt; {
         'Default' =&gt; sub { rand },
     },
     'Data' =&gt; {
         'Default' =&gt; \&amp;gen_default,
     },
 );
</pre>
<p><i>Sequential defaults</i></p>
<p>In the previous section, one of the examples is not as safe or as convenient as it should be:</p>

<pre> my @ID :Field  :Default(our $next; ++$next);
</pre>
<p>The problem is the shared variable ($next) that's needed to track the allocation of &quot;ID&quot; values. Because it has to persist between calls, that variable has to be a package variable, except under Perl 5.10 or later where it could be a state variable instead:</p>

<pre> use feature 'state';
 my @ID :Field  :Default(state $next; ++$next);
</pre>
<p>The version with the package variable is unsafe, because anyone could then spoof ID numbers just by reassigning that universally accessible variable:</p>

<pre>    $MyClass::next = 0;        # Spoof the next object
    my $obj = MyClass-&gt;new;    # Object now has ID 1
</pre>
<p>The state-variable version avoids this problem, but even that version is more complicated (and hence more error-prone) than it needs to be.</p>
<p>The &quot;:SequenceFrom&quot; directive (which can be abbreviated to &quot;:SeqFrom&quot; or &quot;:Seq&quot;) makes it much easier to specify that an attribute's default value is taken from a linearly increasing sequence. For instance, the ID example above could be rewritten as:</p>

<pre> my @ID :Field  :SequenceFrom(1);
</pre>
<p>This directive automatically creates a hidden variable, initializes it to the initial value specified, generates a sequence starting at that initial value, and then uses successive elements of that sequence each time a default value is needed for that attribute during object creation.</p>
<p>If the initial value is a scalar, then the default sequence is generated by by computing &quot;$previous_value++&quot;. If it is an object, it is generated by calling &quot;$obj-&gt;next()&quot; (or by calling &quot;$obj++&quot; if the object doesn't have a &quot;next()&quot; method).</p>
<p>This makes it simple to create a series of objects with attributes whose values default to simple numeric, alphabetic, or alphanumeric sequences, or to the sequence specified by an iterator object of some kind:</p>

<pre> my @ID :Field  :SeqFrom(1);                 # 1, 2, 3...
 my @ID :Field  :SeqFrom('AAA');             # 'AAA', 'AAB', 'AAC'...
 my @ID :Field  :SeqFrom('A01');             # 'A01', 'A02', 'A03'...
 my @ID :Field  :SeqFrom(ID_Iterator-&gt;new);  # -&gt;next, -&gt;next, -&gt;next...
</pre>
<p>In every other respect a &quot;:SequenceFrom&quot; directive is just like a &quot;:Default&quot;. For example, it can be used in conjunction with the &quot;:Arg&quot; directive as follows:</p>

<pre> my @ID :Field  :Arg(ID)  :SeqFrom(1);
</pre>
<p>However, not as a tag inside the &quot;:Arg&quot; directive:</p>

<pre> my @ID :Field  :Arg('Name' =&gt; 'ID', 'SeqFrom' =&gt; 1)   # WRONG
</pre>
<p>For the &quot;:InitArgs&quot; hash, you will need to <i>roll your own</i> sequential defaults if required:</p>

<pre> use feature 'state';
 my %init_args :InitArgs = (
     'Counter' =&gt; {
         'Default' =&gt; sub { state $next; ++$next }
     },
 );
</pre> <h3>Parameter Name Matching</h3>
<p>Rather than having to rely on exact matches to parameter keys in the &quot;-&gt;new()&quot; argument list, you can specify a regular expressions to be used to match them to field-specific parameters:</p>

<pre> my @param :Field
           :Arg('Name' =&gt; 'param', 'Regexp' =&gt; qr/^PARA?M$/i);
</pre>
<p>In this case, the parameter's key could be any of the following: PARAM, PARM, Param, Parm, param, parm, and so on. And the following would result in $data being placed in &quot;My::Class&quot;'s @param field during object creation:</p>

<pre> my $obj = My::Class-&gt;new('Parm' =&gt; $data);
</pre>
<p>For &quot;:Init&quot; handled parameters, you would similarly use:</p>

<pre> my %init_args :InitArgs = (
     'Param' =&gt; {
         'Regex' =&gt; qr/^PARA?M$/i,
     },
 );
</pre>
<p>In this case, the match results in &quot;{ 'Param' =&gt; $data }&quot; being sent to the &quot;:Init&quot; subroutine as the argument hash. Note that the &quot;:InitArgs&quot; hash key is substituted for the original argument key. This eliminates the need for any parameter key pattern matching within the &quot;:Init&quot; subroutine.</p>
<p>&quot;Regexp&quot; may be abbreviated to &quot;Regex&quot; or &quot;Re&quot;.</p> <h3>Object Pre-initialization</h3>
<p>Occasionally, a child class may need to send a parameter to a parent class as part of object initialization. This can be accomplished by supplying a &quot;:PreInit&quot; labeled subroutine in the child class. These subroutines, if found, are called in order from the bottom of the class hierarchy upward (i.e., child classes first).</p>
<p>The subroutine should expect two arguments: The newly created (uninitialized) object (i.e., $self), and a hash ref of all the parameters from the &quot;-&gt;new()&quot; method call, including any additional parameters added by other &quot;:PreInit&quot; subroutines.</p>

<pre> sub pre_init :PreInit
 {
     my ($self, $args) = @_;
     ...
 }
</pre>
<p>The parameter hash ref will not be exactly as supplied to &quot;-&gt;new()&quot;, but will be <i>flattened</i> into a single hash ref. For example,</p>

<pre> my $obj = My::Class-&gt;new(
     'param_X' =&gt; 'value_X',
     {
         'param_A' =&gt; 'value_A',
         'param_B' =&gt; 'value_B',
     },
     'My::Class' =&gt; { 'param' =&gt; 'value' },
 );
</pre>
<p>would produce</p>

<pre> {
     'param_X' =&gt; 'value_X',
     'param_A' =&gt; 'value_A',
     'param_B' =&gt; 'value_B',
     'My::Class' =&gt; { 'param' =&gt; 'value' }
 }
</pre>
<p>as the hash ref to the &quot;:PreInit&quot; subroutine.</p>
<p>The &quot;:PreInit&quot; subroutine may then add, modify or even remove any parameters from the hash ref as needed for its purposes. After all the &quot;:PreInit&quot; subroutines have been executed, object initialization will then proceed using the resulting parameter hash.</p>
<p>The &quot;:PreInit&quot; subroutine should not try to set data in its class's fields or in other class's fields (e.g., using <i>set</i> methods) as such changes will be overwritten during initialization phase which follows pre-initialization. The &quot;:PreInit&quot; subroutine is only intended for modifying initialization parameters prior to initialization.</p> <h3>Initialization Sequence</h3>
<p>For the most part, object initialization can be conceptualized as proceeding from parent classes down through child classes. As such, calling child class methods from a parent class during object initialization may not work because the object will not have been fully initialized in the child classes.</p>
<p>Knowing the order of events during object initialization may help in determining when this can be done safely:</p>
<dl> 
<dt>1. The scalar reference for the object is created, populated with an &quot;Object ID&quot;, and blessed into the appropriate class.</dt> 
 
<dt>2. :PreInit subroutines are called in order from the bottom of the class hierarchy upward (i.e., child classes first).</dt> 
 
<dt>3. From the top of the class hierarchy downward (i.e., parent classes first), &quot;Default Values&quot; are assigned to fields. (These may be overwritten by subsequent steps below.)</dt> 
 
<dt>4. From the top of the class hierarchy downward, parameters to the &quot;-&gt;new()&quot; method are processed for &quot;:Arg&quot; field attributes and entries in the &quot;:InitArgs&quot; hash:</dt> 

</dl> <dl> 
<dt>a. &quot;Parameter Preprocessing&quot; is performed.</dt> 
 
<dt>b. Checks for &quot;Mandatory Parameters&quot; are made.</dt> 
 
<dt>c. &quot;Default Values&quot; specified in the &quot;:InitArgs&quot; hash are added for subsequent processing by the &quot;:Init&quot; subroutine.</dt> 
 
<dt>d. Type checking is performed.</dt> 
 
<dt>e. &quot;Field-Specific Parameters&quot; are assigned to fields.</dt> 

</dl> 
<dl> 
<dt>5. From the top of the class hierarchy downward, :Init subroutines are called with parameters specified in the &quot;:InitArgs&quot; hash.</dt> 
 
<dt>6. Checks are made for any parameters to &quot;-&gt;new()&quot; that were not handled in the above. (See next section.)</dt> 

</dl> <h3>Unhandled Parameters</h3>
<p>It is an error to include any parameters to the &quot;-&gt;new()&quot; method that are not handled by at least one class in the hierarchy. The primary purpose of this is to catch typos in parameter names:</p>

<pre>  my $obj = Person-&gt;new('nane' =&gt; 'John');   # Should be 'name'
</pre>
<p>The only time that checks for unhandled parameters are not made is when at least one class in the hierarchy does not have an &quot;:InitArgs&quot; hash <b>and</b> does not use the &quot;:Arg&quot; attribute on any of its fields <b>and</b> uses an :Init subroutine for processing parameters. In such a case, it is not possible for Object::InsideOut to determine which if any of the parameters are not handled by the &quot;:Init&quot; subroutine.</p>
<p>If you add the following construct to the start of your application:</p>

<pre> BEGIN {
     no warnings 'once';
     $OIO::Args::Unhandled::WARN_ONLY = 1;
 }
</pre>
<p>then unhandled parameters will only generate warnings rather than causing exceptions to be thrown.</p> <h3>Modifying &quot;:InitArgs&quot;</h3>
<p>For performance purposes, Object::InsideOut <i>normalizes</i> each class's &quot;:InitArgs&quot; hash by creating keys in the form of '_X' for the various options it handles (e.g., '_R' for 'Regexp').</p>
<p>If a class has the unusual requirement to modify its &quot;:InitArgs&quot; hash during runtime, then it must renormalize the hash after making such changes by invoking &quot;Object::InsideOut::normalize()&quot; on it so that Object::InsideOut will pick up the changes:</p>

<pre> Object::InsideOut::normalize(\%init_args);
</pre> <h2>ACCESSOR GENERATION</h2>
<p>Accessors are object methods used to get data out of and put data into an object. You can, of course, write your own accessor code, but this can get a bit tedious, especially if your class has lots of fields. Object::InsideOut provides the capability to automatically generate accessors for you.</p> <h3>Basic Accessors</h3>
<p>A <i>get</i> accessor is vary basic: It just returns the value of an object's field:</p>

<pre> my @data :Field;
 sub fetch_data
 {
     my $self = shift;
     return ($data[$$self]);
 }
</pre>
<p>and you would use it as follows:</p>

<pre> my $data = $obj-&gt;fetch_data();
</pre>
<p>To have Object::InsideOut generate such a <i>get</i> accessor for you, add a &quot;:Get&quot; attribute to the field declaration, specifying the name for the accessor in parentheses:</p>

<pre> my @data :Field :Get(fetch_data);
</pre>
<p>Similarly, a <i>set</i> accessor puts data in an object's field. The <i>set</i> accessors generated by Object::InsideOut check that they are called with at least one argument. They are specified using the &quot;:Set&quot; attribute:</p>

<pre> my @data :Field :Set(store_data);
</pre>
<p>Some programmers use the convention of naming <i>get</i> and <i>set</i> accessors using <i>get_</i> and <i>set_</i> prefixes. Such <i>standard</i> accessors can be generated using the &quot;:Standard&quot; attribute (which may be abbreviated to &quot;:Std&quot;):</p>

<pre> my @data :Field :Std(data);
</pre>
<p>which is equivalent to:</p>

<pre> my @data :Field :Get(get_data) :Set(set_data);
</pre>
<p>Other programmers prefer to use a single <i>combination</i> accessors that performs both functions: When called with no arguments, it <i>gets</i>, and when called with an argument, it <i>sets</i>. Object::InsideOut will generate such accessors with the &quot;:Accessor&quot; attribute. (This can be abbreviated to &quot;:Acc&quot;, or you can use &quot;:Get_Set&quot; or &quot;:Combined&quot; or &quot;:Combo&quot; or even &quot;Mutator&quot;.) For example:</p>

<pre> my @data :Field :Acc(data);
</pre>
<p>The generated accessor would be used in this manner:</p>

<pre> $obj-&gt;data($val);           # Puts data into the object's field
 my $data = $obj-&gt;data();    # Fetches the object's field data
</pre> <h3><i>Set</i> Accessor Return Value</h3>
<p>For any of the automatically generated methods that perform <i>set</i> operations, the default for the method's return value is the value being set (i.e., the <i>new</i> value).</p>
<p>You can specify the <i>set</i> accessor's return value using the &quot;Return&quot; attribute parameter (which may be abbreviated to &quot;Ret&quot;). For example, to explicitly specify the default behavior use:</p>

<pre> my @data :Field :Set('Name' =&gt; 'store_data', 'Return' =&gt; 'New');
</pre>
<p>You can specify that the accessor should return the <i>old</i> (previous) value (or &quot;undef&quot; if unset):</p>

<pre> my @data :Field :Acc('Name' =&gt; 'data', 'Ret' =&gt; 'Old');
</pre>
<p>You may use &quot;Previous&quot;, &quot;Prev&quot; or &quot;Prior&quot; as synonyms for &quot;Old&quot;.</p>
<p>Finally, you can specify that the accessor should return the object itself:</p>

<pre> my @data :Field :Std('Name' =&gt; 'data', 'Ret' =&gt; 'Object');
</pre>
<p>&quot;Object&quot; may be abbreviated to &quot;Obj&quot;, and is also synonymous with &quot;Self&quot;.</p> <h3>Method Chaining</h3>
<p>An obvious case where method chaining can be used is when a field is used to store an object: A method for the stored object can be chained to the <i>get</i> accessor call that retrieves that object:</p>

<pre> $obj-&gt;get_stored_object()-&gt;stored_object_method()
</pre>
<p>Chaining can be done off of <i>set</i> accessors based on their return value (see above). In this example with a <i>set</i> accessor that returns the <i>new</i> value:</p>

<pre> $obj-&gt;set_stored_object($stored_obj)-&gt;stored_object_method()
</pre>
<p>the <i></i><b><i>set_stored_object()</i></b><i></i> call stores the new object, returning it as well, and then the <i></i><b><i>stored_object_method()</i></b><i></i> call is invoked via the stored/returned object. The same would work for <i>set</i> accessors that return the <i>old</i> value, too, but in that case the chained method is invoked via the previously stored (and now returned) object.</p>
<p>If the Want module (version 0.12 or later) is available, then Object::InsideOut also tries to do <i>the right thing</i> with method chaining for <i>set</i> accessors that don't store/return objects. In this case, the object used to invoke the <i>set</i> accessor will also be used to invoke the chained method (just as though the <i>set</i> accessor were declared with 'Return' =&gt; 'Object'):</p>

<pre> $obj-&gt;set_data('data')-&gt;do_something();
</pre>
<p>To make use of this feature, just add &quot;use Want;&quot; to the beginning of your application.</p>
<p>Note, however, that this special handling does not apply to <i>get</i> accessors, nor to <i>combination</i> accessors invoked without an argument (i.e., when used as a <i>get</i> accessor). These must return objects in order for method chaining to succeed.</p> <h3>:lvalue Accessors</h3>
<p>As documented in &quot;Lvalue subroutines&quot; in perlsub, an &quot;:lvalue&quot; subroutine returns a modifiable value. This modifiable value can then, for example, be used on the left-hand side (hence &quot;LVALUE&quot;) of an assignment statement, or a substitution regular expression.</p>
<p>For Perl 5.8.0 and later, Object::InsideOut supports the generation of &quot;:lvalue&quot; accessors such that their use in an &quot;LVALUE&quot; context will set the value of the object's field. Just add &quot;'lvalue' =&gt; 1&quot; to the <i>set</i> accessor's attribute. ('lvalue' may be abbreviated to 'lv'.)</p>
<p>Additionally, &quot;:Lvalue&quot; (or its abbreviation &quot;:lv&quot;) may be used for a combined <i>get/set</i> <i>:lvalue</i> accessor. In other words, the following are equivalent:</p>

<pre> :Acc('Name' =&gt; 'email', 'lvalue' =&gt; 1)
 :Lvalue(email)
</pre>
<p>Here is a detailed example:</p>

<pre> package Contact; {
     use Object::InsideOut;
     # Create separate a get accessor and an :lvalue set accessor
     my @name  :Field
               :Get(name)
               :Set('Name' =&gt; 'set_name', 'lvalue' =&gt; 1);
     # Create a standard get_/set_ pair of accessors
     #   The set_ accessor will be an :lvalue accessor
     my @phone :Field
               :Std('Name' =&gt; 'phone', 'lvalue' =&gt; 1);
     # Create a combined get/set :lvalue accessor
     my @email :Field
               :Lvalue(email);
 }
 package main;
 my $obj = Contact-&gt;new();
 # Use :lvalue accessors in assignment statements
 $obj-&gt;set_name()  = 'Jerry D. Hedden';
 $obj-&gt;set_phone() = '800-555-1212';
 $obj-&gt;email()     = 'jdhedden AT cpan DOT org';
 # Use :lvalue accessor in substitution regexp
 $obj-&gt;email() =~ s/ AT (\w+) DOT /\@$1./;
 # Use :lvalue accessor in a 'substr' call
 substr($obj-&gt;set_phone(), 0, 3) = '888';
 print(&quot;Contact info:\n&quot;);
 print(&quot;\tName:  &quot;, $obj-&gt;name(),      &quot;\n&quot;);
 print(&quot;\tPhone: &quot;, $obj-&gt;get_phone(), &quot;\n&quot;);
 print(&quot;\tEmail: &quot;, $obj-&gt;email(),     &quot;\n&quot;);
</pre>
<p>The use of &quot;:lvalue&quot; accessors requires the installation of the Want module (version 0.12 or later) from CPAN. See particularly the section &quot;Lvalue subroutines:&quot; in Want for more information.</p>
<p>&quot;:lvalue&quot; accessors also work like regular <i>set</i> accessors in being able to accept arguments, return values, and so on:</p>

<pre> my @pri :Field
         :Lvalue('Name' =&gt; 'priority', 'Return' =&gt; 'Old');
  ...
 my $old_pri = $obj-&gt;priority(10);
</pre>
<p>&quot;:lvalue&quot; accessors can be used in method chains.</p>
<p><b>Caveats</b>: While still classified as <i>experimental</i>, Perl's support for &quot;:lvalue&quot; subroutines has been around since 5.6.0, and a good number of CPAN modules make use of them.</p>
<p>By definition, because &quot;:lvalue&quot; accessors return the <i>location</i> of a field, they break encapsulation. As a result, some OO advocates eschew the use of &quot;:lvalue&quot; accessors.</p>
<p>&quot;:lvalue&quot; accessors are slower than corresponding <i>non-lvalue</i> accessors. This is due to the fact that more code is needed to handle all the diverse ways in which &quot;:lvalue&quot; accessors may be used. (I've done my best to optimize the generated code.) For example, here's the code that is generated for a simple combined accessor:</p>

<pre> *Foo::foo = sub {
     return ($$field[${$_[0]}]) if (@_ == 1);
     $$field[${$_[0]}] = $_[1];
 };
</pre>
<p>And the corresponding code for an &quot;:lvalue&quot; combined accessor:</p>

<pre> *Foo::foo = sub :lvalue {
     my $rv = !Want::want_lvalue(0);
     Want::rreturn($$field[${$_[0]}]) if ($rv &amp;&amp; (@_ == 1));
     my $assign;
     if (my @args = Want::wantassign(1)) {
         @_ = ($_[0], @args);
         $assign = 1;
     }
     if (@_ &gt; 1) {
         $$field[${$_[0]}] = $_[1];
         Want::lnoreturn if $assign;
         Want::rreturn($$field[${$_[0]}]) if $rv;
     }
     ((@_ &gt; 1) &amp;&amp; (Want::wantref() eq 'OBJECT') &amp;&amp;
      !Scalar::Util::blessed($$field[${$_[0]}]))
            ? $_[0] : $$field[${$_[0]}];
 };
</pre> <h2>ALL-IN-ONE</h2>
<p>Parameter naming and accessor generation may be combined:</p>

<pre> my @data :Field :All(data);
</pre>
<p>This is <i>syntactic shorthand</i> for:</p>

<pre> my @data :Field :Arg(data) :Acc(data);
</pre>
<p>If you want the accessor to be &quot;:lvalue&quot;, use:</p>

<pre> my @data :Field :LV_All(data);
</pre>
<p>If <i>standard</i> accessors are desired, use:</p>

<pre> my @data :Field :Std_All(data);
</pre>
<p>Attribute parameters affecting the <i>set</i> accessor may also be used. For example, if you want <i>standard</i> accessors with an &quot;:lvalue&quot; <i>set</i> accessor:</p>

<pre> my @data :Field :Std_All('Name' =&gt; 'data', 'Lvalue' =&gt; 1);
</pre>
<p>If you want a combined accessor that returns the <i>old</i> value on <i>set</i> operations:</p>

<pre> my @data :Field :All('Name' =&gt; 'data', 'Ret' =&gt; 'Old');
</pre>
<p>And so on.</p>
<p>If you need to add attribute parameters that affect the &quot;:Arg&quot; portion (e.g., &quot;Default&quot;, &quot;Mandatory&quot;, etc.), then you cannot use &quot;:All&quot;. Fall back to using the separate attributes. For example:</p>

<pre> my @data :Field :Arg('Name' =&gt; 'data', 'Mand' =&gt; 1)
                 :Acc('Name' =&gt; 'data', 'Ret' =&gt; 'Old');
</pre> <h2>READONLY FIELDS</h2>
<p>If you want to declare a <i>read-only</i> field (i.e., one that can be initialized and retrieved, but which doesn't have a <i>set</i> accessor):</p>

<pre> my @data :Field :Arg(data) :Get(data);
</pre>
<p>there is a <i>syntactic shorthand</i> for that, too:</p>

<pre> my @data :Field :ReadOnly(data);
</pre>
<p>or just:</p>

<pre> my @data :Field :RO(data);
</pre>
<p>If a <i>standard</i> <i>get</i> accessor is desired, use:</p>

<pre> my @data :Field :Std_RO(data);
</pre>
<p>For obvious reasons, attribute parameters affecting the <i>set</i> accessor cannot be used with read-only fields, nor can &quot;:ReadOnly&quot; be combined with &quot;:LValue&quot;.</p>
<p>As with &quot;:All&quot;, if you need to add attribute parameters that affect the &quot;:Arg&quot; portion then you cannot use the &quot;:RO&quot; shorthand: Fall back to using the separate attributes in such cases. For example:</p>

<pre> my @data :Field :Arg('Name' =&gt; 'data', 'Mand' =&gt; 1)
                 :Get('Name' =&gt; 'data');
</pre> <h2>DELEGATORS</h2>
<p>In addition to autogenerating accessors for a given field, you can also autogenerate <i>delegators</i> to that field. A delegator is an accessor that forwards its call to one of the object's fields.</p>
<p>For example, if your <i>Car</i> object has an @engine field, then you might need to send all acceleration requests to the <i>Engine</i> object stored in that field. Likewise, all braking requests may need to be forwarded to <i>Car</i>'s field that stores the <i>Brakes</i> object:</p>

<pre> package Car; {
     use Object::InsideOut;
     my @engine :Field :Get(engine);
     my @brakes :Field :Get(brakes);
     sub _init :Init(private)  {
         my ($self, $args) = @_;
         $self-&gt;engine(Engine-&gt;new());
         $self-&gt;brakes(Brakes-&gt;new());
     }
     sub accelerate {
         my ($self) = @_;
         $self-&gt;engine-&gt;accelerate();
     }
     sub decelerate {
         my ($self) = @_;
         $self-&gt;engine-&gt;decelerate();
     }
     sub brake {
         my ($self, $foot_pressure) = @_;
         $self-&gt;brakes-&gt;brake($foot_pressure);
     }
 }
</pre>
<p>If the <i>Car</i> needs to forward other method calls to its <i>Engine</i> or <i>Brakes</i>, this quickly becomes tedious, repetitive, and error-prone. So, instead, you can just tell Object::InsideOut that a particular method should be automatically forwarded to a particular field, by specifying a &quot;:Handles&quot; attribute:</p>

<pre> package Car; {
     use Object::InsideOut;
     my @engine :Field
                :Get(engine)
                :Handles(accelerate, decelerate);
     my @brakes :Field
                :Get(brakes)
                :Handles(brake);
     sub _init :Init(private)  {
         my ($self, $args) = @_;
         $self-&gt;engine(Engine-&gt;new());
         $self-&gt;brakes(Brakes-&gt;new());
     }
 }
</pre>
<p>This option generates and installs a single delegator method for each of its arguments, so the second example has exactly the same effect as the first example. The delegator simply calls the corresponding method on the object stored in the field, passing it the same argument list it received.</p>
<p>Sometimes, however, you may need to delegate a particular method to a field, but under a different name. For example, if the <i>Brake</i> class provides an &quot;engage()&quot; method, rather than a &quot;brake()&quot; method, then you'd need &quot;Car::brake()&quot; to be implemented as:</p>

<pre>     sub brake {
         my ($self, $foot_pressure) = @_;
         $self-&gt;brakes-&gt;engage($foot_pressure);
     }
</pre>
<p>You can achieve that using the &quot;:Handles&quot; attribute, like so:</p>

<pre>     my @brakes :Field
                :Get(brakes)
                :Handles(brake--&gt;engage);
</pre>
<p>The long arrow version still creates a delegator method &quot;brake()&quot;, but makes that method delegate to your <i>Brakes</i> object by calling its &quot;engage()&quot; method instead.</p>
<p>If you are delegating a large number of methods to a particular field, the &quot;:Handles&quot; declarations soon become tedious:</p>

<pre> my @onboard_computer :Field :Get(comp)
                      :Type(Computer::Onboard)
                      :Handles(engine_monitor engine_diagnostics)
                      :Handles(engine_control airbag_deploy)
                      :Handles(GPS_control GPS_diagnostics GPS_reset)
                      :Handles(climate_control reversing_camera)
                      :Handles(cruise_control auto_park)
                      :Handles(iPod_control cell_phone_connect);
</pre>
<p>And, of course, every time the interface of the &quot;Computer::Onboard&quot; class changes, you have to change those &quot;:Handles&quot; declarations, too.</p>
<p>Sometimes, all you really want to say is: &quot;This field should handle anything it <i>can</i> handle&quot;. To do that, you write:</p>

<pre> my @onboard_computer :Field :Get(comp)
                      :Type(Computer::Onboard)
                      :Handles(Computer::Onboard);
</pre>
<p>That is, if a &quot;:Handles&quot; directive is given a name that includes a &quot;::&quot;, it treats that name as a class name, rather than a method name. Then it checks that class's metadata (see INTROSPECTION), retrieves a list of all the method names from the class, and uses that as the list of method names to delegate.</p>
<p>Unlike an explicit &quot;:Handles( method_name )&quot;, a &quot;:Handles( Class::Name )&quot; is tolerant of name collisions. If any method of &quot;Class::Name&quot; has the same name as another method or delegator that has already been installed in the current class, then &quot;:Handles&quot; just silently ignores that particular method, and doesn't try to replace the existing one. In other words, a &quot;:Handles(Class::Name)&quot; won't install a delegator to a method in &quot;Class::Name&quot; if that method is already being handled somewhere else by the current class.</p>
<p>For classes that don't have a &quot;::&quot; in their name (e.g., &quot;DateTime&quot; and &quot;POE&quot;), just append a &quot;::&quot; to the class name:</p>

<pre> my @init_time :Field :Get(init_time)
                      :Type(    DateTime        )
                      :Default( DateTime-&gt;now() )
                      :Handles( DateTime::      );
</pre>
<p>Note that, when using the class-based version of &quot;:Handles&quot;, every method is delegated with its name unchanged. If some of the object's methods should be delegated under different names, you have to specify that explicitly (and beforehand):</p>

<pre> my @onboard_computer :Field :Get(comp) :Type(Computer::Onboard)
                # rename this method when delegating...
                      :Handles( iPod_control--&gt;get_iPod )
                # delegate everything else with names unchanged...
                      :Handles( Computer::Onboard );
</pre>
<p>&quot;Handles&quot; may be abbreviated to &quot;Handle&quot; or &quot;Hand&quot;.</p>
<p>NOTES: Failure to add the appropriate object to the delegation field will lead to errors such as: <b>Can't call method &quot;bar&quot; on an undefined value</b>.</p>
<p>Typos in &quot;:Handles&quot; attribute declarations will lead to errors such as: <b>Can't locate object method &quot;bat&quot; via package &quot;Foo&quot;</b>. Adding an object of the wrong class to the delegation field will lead to the same error, but can be avoided by adding a &quot;:Type&quot; attribute for the appropriate class.</p> <h2>PERMISSIONS</h2> <h3>Restricted and Private Accessors</h3>
<p>By default, automatically generated accessors, can be called at any time. In other words, their access permission is <i>public</i>.</p>
<p>If desired, accessors can be made <i>restricted</i> - in which case they can only be called from within the class and any child classes in the hierarchy that are derived from it - or <i>private</i> - such that they can only be called from within the accessors' class. Here are examples of the syntax for adding permissions:</p>

<pre> my @data     :Field :Std('Name' =&gt; 'data',     'Permission' =&gt; 'private');
 my @info     :Field :Set('Name' =&gt; 'set_info', 'Perm' =&gt; 'restricted');
 my @internal :Field :Acc('Name' =&gt; 'internal', 'Private' =&gt; 1);
 my @state    :Field :Get('Name' =&gt; 'state',    'Restricted' =&gt; 1);
</pre>
<p>When creating a <i>standard</i> pair of <i>get_/set_</i> accessors, the permission setting is applied to both accessors. If different permissions are required on the two accessors, then you'll have to use separate &quot;:Get&quot; and &quot;:Set&quot; attributes on the field.</p>

<pre> # Create a private set method
 #  and a restricted get method on the 'foo' field
 my @foo :Field
         :Set('Name' =&gt; 'set_foo', 'Priv' =&gt; 1)
         :Get('Name' =&gt; 'get_foo', 'Rest' =&gt; 1);
 # Create a restricted set method
 #  and a public get method on the 'bar' field
 my %bar :Field
         :Set('Name' =&gt; 'set_bar', 'Perm' =&gt; 'restrict')
         :Get(get_bar);
</pre>
<p>&quot;Permission&quot; may be abbreviated to &quot;Perm&quot;; &quot;Private&quot; may be abbreviated to &quot;Priv&quot;; and &quot;Restricted&quot; may be abbreviated to &quot;Restrict&quot;.</p> <h3>Restricted and Private Methods</h3>
<p>In the same vein as describe above, access to methods can be narrowed by use of &quot;:Restricted&quot; and &quot;:Private&quot; attributes.</p>

<pre> sub foo :Restricted
 {
     my $self = shift;
     ...
 }
</pre>
<p>Without either of these attributes, most methods have <i>public</i> access. If desired, you may explicitly label them with the &quot;:Public&quot; attribute.</p> <h3>Exemptions</h3>
<p>It is also possible to specify classes that are exempt from the <i>Restricted</i> and <i>Private</i> access permissions (i.e., the method may be called from those classes as well):</p>

<pre> my %foo :Field
         :Acc('Name' =&gt; 'foo', 'Perm' =&gt; 'Restrict(Exempt::Class)')
         :Get(get_bar);
 sub bar :Private(Some::Class, Another::Class)
 {
     my $self = shift;
     ...
 }
</pre>
<p>An example of when this might be needed is with delegation mechanisms.</p> <h3>Hidden Methods</h3>
<p>For subroutines marked with the following attributes (most of which are discussed later in this document):</p>
<dl> 
<dt>:ID</dt> 
 
<dt>:PreInit</dt> 
 
<dt>:Init</dt> 
 
<dt>:Replicate</dt> 
 
<dt>:Destroy</dt> 
 
<dt>:Automethod</dt> 
 
<dt>:Dumper</dt> 
 
<dt>:Pumper</dt> 
 
<dt>:MOD_*_ATTRS</dt> 
 
<dt>:FETCH_*_ATTRS</dt> 

</dl>
<p>Object::InsideOut normally renders them uncallable (hidden) to class and application code (as they should normally only be needed by Object::InsideOut itself). If needed, this behavior can be overridden by adding the &quot;Public&quot;, &quot;Restricted&quot; or &quot;Private&quot; attribute parameters:</p>

<pre> sub _init :Init(private)    # Callable from within this class
 {
     my ($self, $args) = @_;
     ...
 }
</pre> <h3>Restricted and Private Classes</h3>
<p>Permission for object creation on a class can be narrowed by adding a &quot;:Restricted&quot; or &quot;:Private&quot; flag to its &quot;use Object::InsideOut ...&quot; declaration. This basically adds &quot;:Restricted/:Private&quot; permissions on the &quot;-&gt;new()&quot; method for that class. Exemptions are also supported.</p>

<pre> package Foo; {
     use Object::InsideOut;
     ...
 }
 package Bar; {
     use Object::InsideOut 'Foo', ':Restricted(Ping, Pong)';
     ...
 }
</pre>
<p>In the above, class &quot;Bar&quot; inherits from class &quot;Foo&quot;, and its constructor is restricted to itself, classes that inherit from &quot;Bar&quot;, and the classes &quot;Ping&quot; and &quot;Pong&quot;.</p>
<p>As constructors are inherited, any class that inherits from &quot;Bar&quot; would also be a restricted class. To overcome this, any child class would need to add its own permission declaration:</p>

<pre> package Baz; {
     use Object::InsideOut qw/Bar :Private(My::Class)/;
     ...
 }
</pre>
<p>Here, class &quot;Baz&quot; inherits from class &quot;Bar&quot;, and its constructor is restricted to itself (i.e., private) and class &quot;My::Class&quot;.</p>
<p>Inheriting from a &quot;:Private&quot; class is permitted, but objects cannot be created for that class unless it has a permission declaration of its own:</p>

<pre> package Zork; {
     use Object::InsideOut qw/:Public Baz/;
     ...
 }
</pre>
<p>Here, class &quot;Zork&quot; inherits from class &quot;Baz&quot;, and its constructor has unrestricted access. (In general, don't use the &quot;:Public&quot; declaration for a class except to overcome constructor permissions inherited from parent classes.)</p> <h2>TYPE CHECKING</h2>
<p>Object::InsideOut can be directed to add type-checking code to the <i>set/combined</i> accessors it generates, and to perform type checking on object initialization parameters.</p> <h3>Field Type Checking</h3>
<p>Type checking for a field can be specified by adding the &quot;:Type&quot; attribute to the field declaration:</p>

<pre> my @count :Field :Type(numeric);
 my @objs :Field :Type(list(My::Class));
</pre>
<p>The &quot;:Type&quot; attribute results in type checking code being added to <i>set/combined</i> accessors generated by Object::InsideOut, and will perform type checking on object initialization parameters processed by the &quot;:Arg&quot; attribute.</p>
<p>Available Types are:</p>
<dl> 
<dt>'scalar'</dt> 
<dd>Permits anything that is not a reference.</dd> 
<dt>'numeric'</dt> 
<dd>Can also be specified as &quot;Num&quot; or &quot;Number&quot;. This uses <b>Scalar::Util::looks_like_number()</b> to test the input value.</dd> 
<dt>'list' or 'array'</dt> 
 
<dt>'list(_subtype_)' or 'array(_subtype_)'</dt> 
<dd>This type permits an accessor to accept multiple values (which are then placed in an array ref) or a single array ref. <p>For object initialization parameters, it permits a single value (which is then placed in an array ref) or an array ref.</p> <p>When specified, the contents of the resulting array ref are checked against the specified subtype:</p> </dd>
</dl> <dl> 
<dt>'scalar'</dt> 
<dd>Same as for the basic type above.</dd> 
<dt>'numeric'</dt> 
<dd>Same as for the basic type above.</dd> 
<dt>A class name</dt> 
<dd>Same as for the basic type below.</dd> 
<dt>A reference type</dt> 
<dd>Any reference type (in all caps) as returned by <b>ref()</b>).</dd>
</dl> 
<dl> 
<dt>'ARRAY_ref'</dt> 
 
<dt>'ARRAY_ref(_subtype_)'</dt> 
<dd>This specifies that only a single array reference is permitted. Can also be specified as &quot;ARRAYref&quot;. <p>When specified, the contents of the array ref are checked against the specified subtype as per the above.</p> </dd> 
<dt>'HASH'</dt> 
<dd>This type permits an accessor to accept multiple &quot;key =&gt; value&quot; pairs (which are then placed in a hash ref) or a single hash ref. <p>For object initialization parameters, only a single ref is permitted.</p> </dd> 
<dt>'HASH_ref'</dt> 
<dd>This specifies that only a single hash reference is permitted. Can also be specified as &quot;HASHref&quot;.</dd> 
<dt>'SCALAR_ref'</dt> 
<dd>This type permits an accessor to accept a single scalar reference. Can also be specified as &quot;SCALARref&quot;.</dd> 
<dt>A class name</dt> 
<dd>This permits only an object of the specified class, or one of its sub-classes (i.e., type checking is done using &quot;-&gt;isa()&quot;). For example, &quot;My::Class&quot;. The class name &quot;UNIVERSAL&quot; permits any object. The class name &quot;Object::InsideOut&quot; permits any object generated by an Object::InsideOut class.</dd> 
<dt>Other reference type</dt> 
<dd>This permits only a reference of the specified type (as returned by <b>ref()</b>). The type must be specified in all caps. For example, &quot;CODE&quot;.</dd>
</dl>
<p>The &quot;:Type&quot; attribute can also be supplied with a code reference to provide custom type checking. The code ref may either be in the form of an anonymous subroutine, or a fully-qualified subroutine name. The result of executing the code ref on the input argument should be a boolean value. Here's some examples:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     # Type checking using an anonymous subroutine
     #  (This checks that the argument is an object)
     my @data :Field :Type(sub { Scalar::Util::blessed($_[0]) })
                     :Acc(data);
     # Type checking using a fully-qualified subroutine name
     my @num  :Field :Type(\&amp;My::Class::positive)
                     :Acc(num);
     # The type checking subroutine may be made 'Private'
     sub positive :Private
     {
         return (Scalar::Util::looks_like_number($_[0]) &amp;&amp;
                 ($_[0] &gt; 0));
     }
 }
</pre> <h3>Type Checking on &quot;:Init&quot; Parameters</h3>
<p>For object initialization parameters that are sent to the &quot;:Init&quot; subroutine during object initialization, the parameter's type can be specified in the &quot;:InitArgs&quot; hash for that parameter using the same types as specified in the previous section. For example:</p>

<pre> my %init_args :InitArgs = (
     'COUNT' =&gt; {
         'Type' =&gt; 'numeric',
     },
     'OBJS' =&gt; {
         'Type' =&gt; 'list(My::Class)',
     },
 );
</pre>
<p>One exception involves custom type checking: If referenced in an &quot;:InitArgs&quot; hash, the type checking subroutine cannot be made &quot;:Private&quot;:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     sub check_type   # Cannot be :Private
     {
        ...
     }
     my %init_args :InitArgs = (
         'ARG' =&gt; {
             'Type' =&gt; \&amp;check_type,
         },
     );
     ...
 }
</pre>
<p>Also, as shown, it also doesn't have to be a fully-qualified name.</p> <h2>CUMULATIVE METHODS</h2>
<p>Normally, methods with the same name in a class hierarchy are masked (i.e., overridden) by inheritance - only the method in the most-derived class is called. With cumulative methods, this masking is removed, and the same-named method is called in each of the classes within the hierarchy. The return results from each call (if any) are then gathered together into the return value for the original method call. For example,</p>

<pre> package My::Class; {
     use Object::InsideOut;
     sub what_am_i :Cumulative
     {
         my $self = shift;
         my $ima = (ref($self) eq __PACKAGE__)
                     ? q/I was created as a /
                     : q/My top class is /;
         return ($ima . __PACKAGE__);
     }
 }
 package My::Foo; {
     use Object::InsideOut 'My::Class';
     sub what_am_i :Cumulative
     {
         my $self = shift;
         my $ima = (ref($self) eq __PACKAGE__)
                     ? q/I was created as a /
                     : q/I'm also a /;
         return ($ima . __PACKAGE__);
     }
 }
 package My::Child; {
     use Object::InsideOut 'My::Foo';
     sub what_am_i :Cumulative
     {
         my $self = shift;
         my $ima = (ref($self) eq __PACKAGE__)
                     ? q/I was created as a /
                     : q/I'm in class /;
         return ($ima . __PACKAGE__);
     }
 }
 package main;
 my $obj = My::Child-&gt;new();
 my @desc = $obj-&gt;what_am_i();
 print(join(&quot;\n&quot;, @desc), &quot;\n&quot;);
</pre>
<p>produces:</p>

<pre> My top class is My::Class
 I'm also a My::Foo
 I was created as a My::Child
</pre>
<p>When called in a list context (as in the above), the return results of cumulative methods are accumulated, and returned as a list.</p>
<p>In a scalar context, a results object is returned that segregates the results by class for each of the cumulative method calls. Through overloading, this object can then be dereferenced as an array, hash, string, number, or boolean. For example, the above could be rewritten as:</p>

<pre> my $obj = My::Child-&gt;new();
 my $desc = $obj-&gt;what_am_i();        # Results object
 print(join(&quot;\n&quot;, @{$desc}), &quot;\n&quot;);   # Dereference as an array
</pre>
<p>The following uses hash dereferencing:</p>

<pre> my $obj = My::Child-&gt;new();
 my $desc = $obj-&gt;what_am_i();
 while (my ($class, $value) = each(%{$desc})) {
     print(&quot;Class $class reports:\n\t$value\n&quot;);
 }
</pre>
<p>and produces:</p>

<pre> Class My::Class reports:
         My top class is My::Class
 Class My::Child reports:
         I was created as a My::Child
 Class My::Foo reports:
         I'm also a My::Foo
</pre>
<p>As illustrated above, cumulative methods are tagged with the &quot;:Cumulative&quot; attribute (or &quot;:Cumulative(top down)&quot;), and propagate from the <i>top down</i> through the class hierarchy (i.e., from the parent classes down through the child classes). If tagged with &quot;:Cumulative(bottom up)&quot;, they will propagated from the object's class upward through the parent classes.</p> <h2>CHAINED METHODS</h2>
<p>In addition to &quot;:Cumulative&quot;, Object::InsideOut provides a way of creating methods that are chained together so that their return values are passed as input arguments to other similarly named methods in the same class hierarchy. In this way, the chained methods act as though they were <i>piped</i> together.</p>
<p>For example, imagine you had a method called &quot;format_name&quot; that formats some text for display:</p>

<pre> package Subscriber; {
     use Object::InsideOut;
     sub format_name {
         my ($self, $name) = @_;
         # Strip leading and trailing whitespace
         $name =~ s/^\s+//;
         $name =~ s/\s+$//;
         return ($name);
     }
 }
</pre>
<p>And elsewhere you have a second class that formats the case of names:</p>

<pre> package Person; {
     use Lingua::EN::NameCase qw(nc);
     use Object::InsideOut;
     sub format_name
     {
         my ($self, $name) = @_;
         # Attempt to properly case names
         return (nc($name));
     }
 }
</pre>
<p>And you decide that you'd like to perform some formatting of your own, and then have all the parent methods apply their own formatting. Normally, if you have a single parent class, you'd just call the method directly with &quot;$self-&gt;SUPER::format_name($name)&quot;, but if you have more than one parent class you'd have to explicitly call each method directly:</p>

<pre> package Customer; {
     use Object::InsideOut qw(Person Subscriber);
     sub format_name
     {
         my ($self, $name) = @_;
         # Compress all whitespace into a single space
         $name =~ s/\s+/ /g;
         $name = $self-&gt;Subscriber::format_name($name);
         $name = $self-&gt;Person::format_name($name);
         return $name;
     }
 }
</pre>
<p>With Object::InsideOut, you'd add the &quot;:Chained&quot; attribute to each class's &quot;format_name&quot; method, and the methods will be chained together automatically:</p>

<pre> package Subscriber; {
     use Object::InsideOut;
     sub format_name :Chained
     {
         my ($self, $name) = @_;
         # Strip leading and trailing whitespace
         $name =~ s/^\s+//;
         $name =~ s/\s+$//;
         return ($name);
     }
 }
 package Person; {
     use Lingua::EN::NameCase qw(nc);
     use Object::InsideOut;
     sub format_name :Chained
     {
         my ($self, $name) = @_;
         # Attempt to properly case names
         return (nc($name));
     }
 }
 package Customer; {
     use Object::InsideOut qw(Person Subscriber);
     sub format_name :Chained
     {
         my ($self, $name) = @_;
         # Compress all whitespace into a single space
         $name =~ s/\s+/ /g;
         return ($name);
     }
 }
</pre>
<p>So passing in someone's name to &quot;format_name&quot; in &quot;Customer&quot; would cause leading and trailing whitespace to be removed, then the name to be properly cased, and finally whitespace to be compressed to a single space. The resulting $name would be returned to the caller:</p>

<pre> my ($name) = $obj-&gt;format_name($name_raw);
</pre>
<p>Unlike &quot;:Cumulative&quot; methods, &quot;:Chained&quot; methods <b>always</b> returns an array - even if there is only one value returned. Therefore, &quot;:Chained&quot; methods should always be called in an array context, as illustrated above.</p>
<p>The default direction is to chain methods from the parent classes at the top of the class hierarchy down through the child classes. You may use the attribute &quot;:Chained(top down)&quot; to make this more explicit.</p>
<p>If you label the method with the &quot;:Chained(bottom up)&quot; attribute, then the chained methods are called starting with the object's class and working upward through the parent classes in the class hierarchy, similar to how &quot;:Cumulative(bottom up)&quot; works.</p> <h2>ARGUMENT MERGING</h2>
<p>As mentioned under &quot;Object Creation&quot;, the &quot;-&gt;new()&quot; method can take parameters that are passed in as combinations of &quot;key =&gt; value&quot; pairs and/or hash refs:</p>

<pre> my $obj = My::Class-&gt;new(
     'param_X' =&gt; 'value_X',
     'param_Y' =&gt; 'value_Y',
     {
         'param_A' =&gt; 'value_A',
         'param_B' =&gt; 'value_B',
     },
     {
         'param_Q' =&gt; 'value_Q',
     },
 );
</pre>
<p>The parameters are <i>merged</i> into a single hash ref before they are processed.</p>
<p>Adding the &quot;:MergeArgs&quot; attribute to your methods gives them a similar capability. Your method will then get two arguments: The object and a single hash ref of the <i>merged</i> arguments. For example:</p>

<pre> package Foo; {
     use Object::InsideOut;
     ...
     sub my_method :MergeArgs {
         my ($self, $args) = @_;
         my $param = $args-&gt;{'param'};
         my $data  = $args-&gt;{'data'};
         my $flag  = $args-&gt;{'flag'};
         ...
     }
 }
 package main;
 my $obj = Foo-&gt;new(...);
 $obj-&gt;my_method( { 'data' =&gt; 42,
                    'flag' =&gt; 'true' },
                  'param' =&gt; 'foo' );
</pre> <h2>ARGUMENT VALIDATION</h2>
<p>A number of users have asked about argument validation for methods: &lt;http://www.cpanforum.com/threads/3204&gt;. For this, I recommend using Params::Validate:</p>

<pre> package Foo; {
     use Object::InsideOut;
     use Params::Validate ':all';
     sub foo
     {
         my $self = shift;
         my %args = validate(@_, { bar =&gt; 1 });
         my $bar = $args{bar};
         ...
     }
 }
</pre>
<p>Using Attribute::Params::Validate, attributes are used for argument validation specifications:</p>

<pre> package Foo; {
     use Object::InsideOut;
     use Attribute::Params::Validate;
     sub foo :method :Validate(bar =&gt; 1)
     {
         my $self = shift;
         my %args = @_;
         my $bar = $args{bar};
         ...
     }
 }
</pre>
<p>Note that in the above, Perl's &quot;:method&quot; attribute (in all lowercase) is needed.</p>
<p>There is some incompatibility between Attribute::Params::Validate and some of Object::InsideOut's attributes. Namely, you cannot use &quot;:Validate&quot; with &quot;:Private&quot;, &quot;:Restricted&quot;, &quot;:Cumulative&quot;, &quot;:Chained&quot; or &quot;:MergeArgs&quot;. In these cases, use the &quot;validate()&quot; function from Params::Validate instead.</p> <h2>AUTOMETHODS</h2>
<p>There are significant issues related to Perl's &quot;AUTOLOAD&quot; mechanism that cause it to be ill-suited for use in a class hierarchy. Therefore, Object::InsideOut implements its own &quot;:Automethod&quot; mechanism to overcome these problems.</p>
<p>Classes requiring &quot;AUTOLOAD&quot;-type capabilities must provided a subroutine labeled with the &quot;:Automethod&quot; attribute. The &quot;:Automethod&quot; subroutine will be called with the object and the arguments in the original method call (the same as for &quot;AUTOLOAD&quot;). The &quot;:Automethod&quot; subroutine should return either a subroutine reference that implements the requested method's functionality, or else just end with &quot;return;&quot; to indicate that it doesn't know how to handle the request.</p>
<p>Using its own &quot;AUTOLOAD&quot; subroutine (which is exported to every class), Object::InsideOut walks through the class tree, calling each &quot;:Automethod&quot; subroutine, as needed, to fulfill an unimplemented method call.</p>
<p>The name of the method being called is passed as $_ instead of $AUTOLOAD, and is <i>not</i> prefixed with the class name. If the &quot;:Automethod&quot; subroutine also needs to access the $_ from the caller's scope, it is available as $CALLER::_.</p>
<p>Automethods can also be made to act as &quot;CUMULATIVE METHODS&quot; or &quot;CHAINED METHODS&quot;. In these cases, the &quot;:Automethod&quot; subroutine should return two values: The subroutine ref to handle the method call, and a string designating the type of method. The designator has the same form as the attributes used to designate &quot;:Cumulative&quot; and &quot;:Chained&quot; methods:</p>

<pre> ':Cumulative'  or  ':Cumulative(top down)'
 ':Cumulative(bottom up)'
 ':Chained'     or  ':Chained(top down)'
 ':Chained(bottom up)'
</pre>
<p>The following skeletal code illustrates how an &quot;:Automethod&quot; subroutine could be structured:</p>

<pre> sub _automethod :Automethod
 {
     my $self = shift;
     my @args = @_;
     my $method_name = $_;
     # This class can handle the method directly
     if (...) {
         my $handler = sub {
             my $self = shift;
             ...
             return ...;
         };
         ### OPTIONAL ###
         # Install the handler so it gets called directly next time
         # no strict refs;
         # *{__PACKAGE__.'::'.$method_name} = $handler;
         ################
         return ($handler);
     }
     # This class can handle the method as part of a chain
     if (...) {
         my $chained_handler = sub {
             my $self = shift;
             ...
             return ...;
         };
         return ($chained_handler, ':Chained');
     }
     # This class cannot handle the method request
     return;
 }
</pre>
<p>Note: The <i>OPTIONAL</i> code above for installing the generated handler as a method should not be used with &quot;:Cumulative&quot; or &quot;:Chained&quot; automethods.</p> <h2>OBJECT SERIALIZATION</h2> <h3>Basic Serialization</h3>
<dl> 
<dt>my $array_ref = $obj-&gt;<b>dump()</b>;</dt> 
 
<dt>my $string = $obj-&gt;<b>dump</b>(1);</dt> 
<dd>Object::InsideOut exports a method called &quot;-&gt;dump()&quot; to each class that returns either a <i>Perl</i> or a string representation of the object that invokes the method. <p>The <i>Perl</i> representation is returned when &quot;-&gt;dump()&quot; is called without arguments. It consists of an array ref whose first element is the name of the object's class, and whose second element is a hash ref containing the object's data. The object data hash ref contains keys for each of the classes that make up the object's hierarchy. The values for those keys are hash refs containing &quot;key =&gt; value&quot; pairs for the object's fields. For example:</p>  <pre> [
   'My::Class::Sub',
   {
     'My::Class' =&gt; {
                      'data' =&gt; 'value'
                    },
     'My::Class::Sub' =&gt; {
                           'life' =&gt; 42
                         }
   }
 ]
    </pre> <p>The name for an object field (<i>data</i> and <i>life</i> in the example above) can be specified by adding the &quot;:Name&quot; attribute to the field:</p>  <pre> my @life :Field :Name(life);
    </pre> <p>If the &quot;:Name&quot; attribute is not used, then the name for a field will be either the name associated with an &quot;:All&quot; or &quot;:Arg&quot; attribute, its <i>get</i> method name, its <i>set</i> method name, or, failing all that, a string of the form &quot;ARRAY(0x...)&quot; or &quot;HASH(0x...)&quot;.</p> <p>When called with a <i>true</i> argument, &quot;-&gt;dump()&quot; returns a string version of the <i>Perl</i> representation using Data::Dumper.</p> <p>Note that using Data::Dumper directly on an inside-out object will not produce the desired results (it'll just output the contents of the scalar ref). Also, if inside-out objects are stored inside other structures, a dump of those structures will not contain the contents of the object's fields.</p> <p>In the event of a method naming conflict, the &quot;-&gt;dump()&quot; method can be called using its fully-qualified name:</p>  <pre> my $dump = $obj-&gt;Object::InsideOut::dump();
    </pre> </dd> 
<dt>my $obj = Object::InsideOut-&gt;pump($data);</dt> 
<dd>&quot;Object::InsideOut-&gt;pump()&quot; takes the output from the &quot;-&gt;dump()&quot; method, and returns an object that is created using that data. If $data is the array ref returned by using &quot;$obj-&gt;dump()&quot;, then the data is inserted directly into the corresponding fields for each class in the object's class hierarchy. If $data is the string returned by using &quot;$obj-&gt;dump(1)&quot;, then it is &quot;eval&quot;ed to turn it into an array ref, and then processed as above. <p><b>Caveats</b>: If any of an object's fields are dumped to field name keys of the form &quot;ARRAY(0x...)&quot; or &quot;HASH(0x...)&quot; (see above), then the data will not be reloadable using &quot;Object::InsideOut-&gt;pump()&quot;. To overcome this problem, the class developer must either add &quot;:Name&quot; attributes to the &quot;:Field&quot; declarations (see above), or provide a &quot;:Dumper&quot;/&quot;:Pumper&quot; pair of subroutines as described below.</p> <p>Dynamically altering a class (e.g., using -&gt;<b>create_field()</b>) after objects have been dumped will result in &quot;undef&quot; fields when pumped back in regardless of whether or not the added fields have defaults.</p> <p>Modifying the output from &quot;-&gt;dump()&quot;, and then feeding it into &quot;Object::InsideOut-&gt;pump()&quot; will work, but is not specifically supported. If you know what you're doing, fine, but you're on your own.</p> </dd> 
<dt>&quot;:Dumper&quot; Subroutine Attribute</dt> 
<dd>If a class requires special processing to dump its data, then it can provide a subroutine labeled with the &quot;:Dumper&quot; attribute. This subroutine will be sent the object that is being dumped. It may then return any type of scalar the developer deems appropriate. Usually, this would be a hash ref containing &quot;key =&gt; value&quot; pairs for the object's fields. For example:  <pre> my @data :Field;
 sub _dump :Dumper
 {
     my $obj = $_[0];
     my %field_data;
     $field_data{'data'} = $data[$$obj];
     return (\%field_data);
 }
    </pre> <p>Just be sure not to call your &quot;:Dumper&quot; subroutine &quot;dump&quot; as that is the name of the dump method exported by Object::InsideOut as explained above.</p> </dd> 
<dt>&quot;:Pumper&quot; Subroutine Attribute</dt> 
<dd>If a class supplies a &quot;:Dumper&quot; subroutine, it will most likely need to provide a complementary &quot;:Pumper&quot; labeled subroutine that will be used as part of creating an object from dumped data using &quot;Object::InsideOut-&gt;pump()&quot;. The subroutine will be supplied the new object that is being created, and whatever scalar was returned by the &quot;:Dumper&quot; subroutine. The corresponding &quot;:Pumper&quot; for the example &quot;:Dumper&quot; above would be:  <pre> sub _pump :Pumper
 {
     my ($obj, $field_data) = @_;
     $obj-&gt;set(\@data, $field_data-&gt;{'data'});
 }
    </pre> </dd>
</dl> <h3>Storable</h3>
<p>Object::InsideOut also supports object serialization using the Storable module. There are two methods for specifying that a class can be serialized using Storable. The first method involves adding Storable to the Object::InsideOut declaration in your package:</p>

<pre> package My::Class; {
     use Object::InsideOut qw(Storable);
     ...
 }
</pre>
<p>and adding &quot;use Storable;&quot; in your application. Then you can use the &quot;-&gt;store()&quot; and &quot;-&gt;freeze()&quot; methods to serialize your objects, and the &quot;retrieve()&quot; and &quot;thaw()&quot; subroutines to de-serialize them.</p>

<pre> package main;
 use Storable;
 use My::Class;
 my $obj = My::Class-&gt;new(...);
 $obj-&gt;store('/tmp/object.dat');
 ...
 my $obj2 = retrieve('/tmp/object.dat');
</pre>
<p>The other method of specifying Storable serialization involves setting a &quot;::storable&quot; variable inside a &quot;BEGIN&quot; block for the class prior to its use:</p>

<pre> package main;
 use Storable;
 BEGIN {
     $My::Class::storable = 1;
 }
 use My::Class;
</pre>
<p>NOTE: The <i>caveats</i> discussed above for the &quot;-&gt;pump()&quot; method are also applicable when using the Storable module.</p> <h2>OBJECT COERCION</h2>
<p>Object::InsideOut provides support for various forms of object coercion through the overload mechanism. For instance, if you want an object to be usable directly in a string, you would supply a subroutine in your class labeled with the &quot;:Stringify&quot; attribute:</p>

<pre> sub as_string :Stringify
 {
     my $self = $_[0];
     my $string = ...;
     return ($string);
 }
</pre>
<p>Then you could do things like:</p>

<pre> print(&quot;The object says, '$obj'\n&quot;);
</pre>
<p>For a boolean context, you would supply:</p>

<pre> sub as_bool :Boolify
 {
     my $self = $_[0];
     my $true_or_false = ...;
     return ($true_or_false);
 }
</pre>
<p>and use it in this manner:</p>

<pre> if (! defined($obj)) {
     # The object is undefined
     ....
 } elsif (! $obj) {
     # The object returned a false value
     ...
 }
</pre>
<p>The following coercion attributes are supported:</p>
<dl> 
<dt>:Stringify</dt> 
 
<dt>:Numerify</dt> 
 
<dt>:Boolify</dt> 
 
<dt>:Arrayify</dt> 
 
<dt>:Hashify</dt> 
 
<dt>:Globify</dt> 
 
<dt>:Codify</dt> 

</dl>
<p>Coercing an object to a scalar (&quot;:Scalarify&quot;) is <b>not</b> supported as $$obj is the ID of the object and cannot be overridden.</p> <h2>CLONING</h2> <h3>Object Cloning</h3>
<p>Copies of objects can be created using the &quot;-&gt;clone()&quot; method which is exported by Object::InsideOut to each class:</p>

<pre> my $obj2 = $obj-&gt;clone();
</pre>
<p>When called without arguments, &quot;-&gt;clone()&quot; creates a <i>shallow</i> copy of the object, meaning that any complex data structures (i.e., array, hash or scalar refs) stored in the object will be shared with its clone.</p>
<p>Calling &quot;-&gt;clone()&quot; with a <i>true</i> argument:</p>

<pre> my $obj2 = $obj-&gt;clone(1);
</pre>
<p>creates a <i>deep</i> copy of the object such that internally held array, hash or scalar refs are <i>replicated</i> and stored in the newly created clone.</p>
<p><i>Deep</i> cloning can also be controlled at the field level, and is covered in the next section.</p>
<p>Note that cloning does not clone internally held objects. For example, if $foo contains a reference to $bar, a clone of $foo will also contain a reference to $bar; not a clone of $bar. If such behavior is needed, it must be provided using a :Replicate subroutine.</p> <h3>Field Cloning</h3>
<p>Object cloning can be controlled at the field level such that specified fields are <i>deeply</i> copied when &quot;-&gt;clone()&quot; is called without any arguments. This is done by adding the &quot;:Deep&quot; attribute to the field:</p>

<pre> my @data :Field :Deep;
</pre> <h2>WEAK FIELDS</h2>
<p>Frequently, it is useful to store weakened references to data or objects in a field. Such a field can be declared as &quot;:Weak&quot; so that data (i.e., references) set via Object::InsideOut generated accessors, parameter processing using &quot;:Arg&quot;, the &quot;-&gt;set()&quot; method, etc., will automatically be weakened after being stored in the field array/hash.</p>

<pre> my @data :Field :Weak;
</pre>
<p>NOTE: If data in a <i>weak</i> field is set directly (i.e., the &quot;-&gt;set()&quot; method is not used), then <b>weaken()</b> must be invoked on the stored reference afterwards:</p>

<pre> $self-&gt;set(\@field, $data);
 Scalar::Util::weaken($field[$$self]);
</pre>
<p>(This is another reason why the &quot;-&gt;set()&quot; method is recommended for setting field data within class code.)</p> <h2>DYNAMIC FIELD CREATION</h2>
<p>Normally, object fields are declared as part of the class code. However, some classes may need the capability to create object fields <i>on-the-fly</i>, for example, as part of an &quot;:Automethod&quot;. Object::InsideOut provides a class method for this:</p>

<pre> # Dynamically create a hash field with standard accessors
 My::Class-&gt;create_field('%'.$fld, &quot;:Std($fld)&quot;);
</pre>
<p>The first argument is the class into which the field will be added. The second argument is a string containing the name of the field preceded by either a &quot;@&quot; or &quot;%&quot; to declare an array field or hash field, respectively. The remaining string arguments should be attributes declaring accessors and the like. The &quot;:Field&quot; attribute is assumed, and does not need to be added to the attribute list. For example:</p>

<pre> My::Class-&gt;create_field('@data', &quot;:Type(numeric)&quot;,
                                  &quot;:Acc(data)&quot;);
 My::Class-&gt;create_field('@obj', &quot;:Type(Some::Class)&quot;,
                                 &quot;:Acc(obj)&quot;,
                                 &quot;:Weak&quot;);
</pre>
<p>Field creation will fail if you try to create an array field within a class whose hierarchy has been declared :hash_only.</p>
<p>Here's an example of an &quot;:Automethod&quot; subroutine that uses dynamic field creation:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     sub _automethod :Automethod
     {
         my $self = $_[0];
         my $class = ref($self) || $self;
         my $method = $_;
         # Extract desired field name from get_/set_ method name
         my ($fld_name) = $method =~ /^[gs]et_(.*)$/;
         if (! $fld_name) {
             return;    # Not a recognized method
         }
         # Create the field and its standard accessors
         $class-&gt;create_field('@'.$fld_name, &quot;:Std($fld_name)&quot;);
         # Return code ref for newly created accessor
         no strict 'refs';
         return *{$class.'::'.$method}{'CODE'};
     }
 }
</pre> <h2>RUNTIME INHERITANCE</h2>
<p>The class method &quot;-&gt;add_class()&quot; provides the capability to dynamically add classes to a class hierarchy at runtime.</p>
<p>For example, suppose you had a simple <i>state</i> class:</p>

<pre> package Trait::State; {
     use Object::InsideOut;
     my %state :Field :Set(state);
 }
</pre>
<p>This could be added to another class at runtime using:</p>

<pre> My::Class-&gt;add_class('Trait::State');
</pre>
<p>This permits, for example, application code to dynamically modify a class without having it create an actual sub-class.</p> <h2>PREPROCESSING</h2> <h3>Parameter Preprocessing</h3>
<p>You can specify a code ref (either in the form of an anonymous subroutine, or a subroutine name) for an object initialization parameter that will be called on that parameter prior to taking any of the other parameter actions described above. Here's an example:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     # The parameter preprocessing subroutine
     sub preproc
     {
         my ($class, $param, $spec, $obj, $value) = @_;
         # Preform parameter preprocessing
         ...
         # Return result
         return ...;
     }
     my @data :Field
              :Arg('Name' =&gt; 'DATA', 'Preprocess' =&gt; \&amp;My::Class::preproc);
     my %init_args :InitArgs = (
         'PARAM' =&gt; {
             'Preprocess' =&gt; \&amp;preproc,
         },
     );
     ...
 }
</pre>
<p>When used in the &quot;:Arg&quot; attribute, the subroutine name must be fully-qualified, as illustrated. Further, if not referenced in the &quot;:InitArgs&quot; hash, the preprocessing subroutine can be given the &quot;:Private&quot; attribute.</p>
<p>As the above illustrates, the parameter preprocessing subroutine is sent five arguments:</p>
<ul> <li>The name of the class associated with the parameter <p>This would be &quot;My::Class&quot; in the example above.</p> </li> <li>The name of the parameter <p>Either &quot;DATA&quot; or &quot;PARAM&quot; in the example above.</p> </li> <li>A hash ref of the parameter's specifiers <p>This is either a hash ref containing the &quot;:Arg&quot; attribute parameters, or the hash ref paired to the parameter's key in the &quot;:InitArgs&quot; hash.</p> </li> <li>The object being initialized</li> <li>The parameter's value <p>This is the value assigned to the parameter in the &quot;-&gt;new()&quot; method's argument list. If the parameter was not provided to &quot;-&gt;new()&quot;, then &quot;undef&quot; will be sent.</p> </li>
</ul>
<p>The return value of the preprocessing subroutine will then be assigned to the parameter.</p>
<p>Be careful about what types of data the preprocessing subroutine tries to make use of &quot;external&quot; to the arguments supplied. For instance, because the order of parameter processing is not specified, the preprocessing subroutine cannot rely on whether or not some other parameter is set. Such processing would need to be done in the &quot;:Init&quot; subroutine. It can, however, make use of object data set by classes <i>higher up</i> in the class hierarchy. (That is why the object is provided as one of the arguments.)</p>
<p>Possible uses for parameter preprocessing include:</p>
<ul> <li>Overriding the supplied value (or even deleting it by returning &quot;undef&quot;)</li> <li>Providing a dynamically-determined default value</li>
</ul>
<p><i>Preprocess</i> may be abbreviated to <i>Preproc</i> or <i>Pre</i>.</p> <h3><i>Set</i> Accessor Preprocessing</h3>
<p>You can specify a code ref (either in the form of an anonymous subroutine, or a fully-qualified subroutine name) for a <i>set/combined</i> accessor that will be called on the arguments supplied to the accessor prior to its taking the usual actions of type checking and adding the data to the field. Here's an example:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     my @data :Field
              :Acc('Name' =&gt; 'data', 'Preprocess' =&gt; \&amp;My::Class::preproc);
     # The set accessor preprocessing subroutine may be made 'Private'
     sub preproc :Private
     {
         my ($self, $field, @args) = @_;
         # Preform preprocessing on the accessor's arguments
         ...
         # Return result
         return ...;
     }
 }
</pre>
<p>As the above illustrates, the accessor preprocessing subroutine is sent the following arguments:</p>
<ul> <li>The object used to invoke the accessor</li> <li>A reference to the field associated with the accessor</li> <li>The argument(s) sent to the accessor <p>There will always be at least one argument.</p> </li>
</ul>
<p>Usually, the preprocessing subroutine would return just a single value. For fields declared as type &quot;List&quot;, multiple values may be returned.</p>
<p>Following preprocessing, the <i>set</i> accessor will operate on whatever value(s) are returned by the preprocessing subroutine.</p> <h2>SPECIAL PROCESSING</h2> <h3>Object ID</h3>
<p>By default, the ID of an object is derived from a sequence counter for the object's class hierarchy. This should suffice for nearly all cases of class development. If there is a special need for the module code to control the object ID (see Math::Random::MT::Auto as an example), then a subroutine labelled with the &quot;:ID&quot; attribute can be specified:</p>

<pre> sub _id :ID
 {
     my $class = $_[0];
     # Generate/determine a unique object ID
     ...
     return ($id);
 }
</pre>
<p>The ID returned by your subroutine can be any kind of <i>regular</i> scalar (e.g., a string or a number). However, if the ID is something other than a low-valued integer, then you will have to architect <b>all</b> your classes using hashes for the object fields. See &quot;HASH ONLY CLASSES&quot; for details.</p>
<p>Within any class hierarchy, only one class may specify an &quot;:ID&quot; subroutine.</p> <h3>Object Replication</h3>
<p>Object replication occurs explicitly when the &quot;-&gt;clone()&quot; method is called on an object, and implicitly when threads are created in a threaded application. In nearly all cases, Object::InsideOut will take care of all the details for you.</p>
<p>In rare cases, a class may require special handling for object replication. It must then provide a subroutine labeled with the &quot;:Replicate&quot; attribute. This subroutine will be sent three arguments: The parent and the cloned objects, and a flag:</p>

<pre> sub _replicate :Replicate
 {
     my ($parent, $clone, $flag) = @_;
     # Special object replication processing
     if ($clone eq 'CLONE') {
        # Handling for thread cloning
        ...
     } elsif ($clone eq 'deep') {
        # Deep copy of the parent
        ...
     } else {
        # Shallow copying
        ...
     }
 }
</pre>
<p>In the case of thread cloning, $flag will be set to the 'CLONE', and the $parent object is just a non-blessed anonymous scalar reference that contains the ID for the object in the parent thread.</p>
<p>When invoked via the &quot;-&gt;clone()&quot; method, $flag will be either an empty string which denotes that a <i>shallow</i> copy is being produced for the clone, or $flag will be set to 'deep' indicating a <i>deep</i> copy is being produced.</p>
<p>The &quot;:Replicate&quot; subroutine only needs to deal with the special replication processing needed by the object: Object::InsideOut will handle all the other details.</p> <h3>Object Destruction</h3>
<p>Object::InsideOut exports a &quot;DESTROY&quot; method to each class that deletes an object's data from the object field arrays (hashes). If a class requires additional destruction processing (e.g., closing filehandles), then it must provide a subroutine labeled with the &quot;:Destroy&quot; attribute. This subroutine will be sent the object that is being destroyed:</p>

<pre> sub _destroy :Destroy
 {
     my $obj = $_[0];
     # Special object destruction processing
 }
</pre>
<p>The &quot;:Destroy&quot; subroutine only needs to deal with the special destruction processing: The &quot;DESTROY&quot; method will handle all the other details of object destruction.</p> <h2>FOREIGN CLASS INHERITANCE</h2>
<p>Object::InsideOut supports inheritance from foreign (i.e., non-Object::InsideOut) classes. This means that your classes can inherit from other Perl class, and access their methods from your own objects.</p>
<p>One method of declaring foreign class inheritance is to add the class name to the Object::InsideOut declaration inside your package:</p>

<pre> package My::Class; {
     use Object::InsideOut qw(Foreign::Class);
     ...
 }
</pre>
<p>This allows you to access the foreign class's static (i.e., class) methods from your own class. For example, suppose &quot;Foreign::Class&quot; has a class method called &quot;foo&quot;. With the above, you can access that method using &quot;My::Class-&gt;foo()&quot; instead.</p>
<p>Multiple foreign inheritance is supported, as well:</p>

<pre> package My::Class; {
     use Object::InsideOut qw(Foreign::Class Other::Foreign::Class);
     ...
 }
</pre>
<dl> 
<dt>$self-&gt;inherit($obj, ...);</dt> 
<dd>To use object methods from foreign classes, an object must <i>inherit</i> from an object of that class. This would normally be done inside a class's &quot;:Init&quot; subroutine:  <pre> package My::Class; {
     use Object::InsideOut qw(Foreign::Class);
     sub init :Init
     {
         my ($self, $args) = @_;
         my $foreign_obj = Foreign::Class-&gt;new(...);
         $self-&gt;inherit($foreign_obj);
     }
 }
    </pre> <p>Thus, with the above, if &quot;Foreign::Class&quot; has an object method called &quot;bar&quot;, you can call that method from your own objects:</p>  <pre> package main;
 my $obj = My::Class-&gt;new();
 $obj-&gt;bar();
    </pre> <p>Object::InsideOut's &quot;AUTOLOAD&quot; subroutine handles the dispatching of the &quot;-&gt;bar()&quot; method call using the internally held inherited object (in this case, $foreign_obj).</p> <p>Multiple inheritance is supported, as well: You can call the &quot;-&gt;inherit()&quot; method multiple times, or make just one call with all the objects to be inherited from.</p> <p>&quot;-&gt;inherit()&quot; is a restricted method. In other words, you cannot use it on an object outside of code belonging to the object's class tree (e.g., you can't call it from application code).</p> <p>In the event of a method naming conflict, the &quot;-&gt;inherit()&quot; method can be called using its fully-qualified name:</p>  <pre> $self-&gt;Object::InsideOut::inherit($obj);
    </pre> </dd> 
<dt>my @objs = $self-&gt;<b>heritage()</b>;</dt> 
 
<dt>my $obj = $self-&gt;heritage($class);</dt> 
 
<dt>my @objs = $self-&gt;heritage($class1, $class2, ...);</dt> 
<dd>Your class code can retrieve any inherited objects using the &quot;-&gt;heritage()&quot; method. When called without any arguments, it returns a list of any objects that were stored by the calling class using the calling object. In other words, if class &quot;My::Class&quot; uses object $obj to store foreign objects $fobj1 and $fobj2, then later on in class &quot;My::Class&quot;, &quot;$obj-&gt;heritage()&quot; will return $fobj1 and $fobj2. <p>&quot;-&gt;heritage()&quot; can also be called with one or more class name arguments. In this case, only objects of the specified class(es) are returned.</p> <p>In the event of a method naming conflict, the &quot;-&gt;heritage()&quot; method can be called using its fully-qualified name:</p>  <pre> my @objs = $self-&gt;Object::InsideOut::heritage();
    </pre> </dd> 
<dt>$self-&gt;disinherit($class [, ...])</dt> 
 
<dt>$self-&gt;disinherit($obj [, ...])</dt> 
<dd>The &quot;-&gt;disinherit()&quot; method disassociates (i.e., deletes) the inheritance of foreign object(s) from an object. The foreign objects may be specified by class, or using the actual inherited object (retrieved via &quot;-&gt;heritage()&quot;, for example). <p>The call is only effective when called inside the class code that established the initial inheritance. In other words, if an inheritance is set up inside a class, then disinheritance can only be done from inside that class.</p> <p>In the event of a method naming conflict, the &quot;-&gt;disinherit()&quot; method can be called using its fully-qualified name:</p>  <pre> $self-&gt;Object::InsideOut::disinherit($obj [, ...])
    </pre> </dd>
</dl>
<p><b>NOTE</b>: With foreign inheritance, you only have access to class and object methods. The encapsulation of the inherited objects is strong, meaning that only the class where the inheritance takes place has direct access to the inherited object. If access to the inherited objects themselves, or their internal hash fields (in the case of <i>blessed hash</i> objects), is needed outside the class, then you'll need to write your own accessors for that.</p>
<p><b>LIMITATION</b>: You cannot use fully-qualified method names to access foreign methods (when encapsulated foreign objects are involved). Thus, the following will not work:</p>

<pre> my $obj = My::Class-&gt;new();
 $obj-&gt;Foreign::Class::bar();
</pre>
<p>Normally, you shouldn't ever need to do the above: &quot;$obj-&gt;bar()&quot; would suffice.</p>
<p>The only time this may be an issue is when the <i>native</i> class <i>overrides</i> an inherited foreign class's method (e.g., &quot;My::Class&quot; has its own &quot;-&gt;bar()&quot; method). Such overridden methods are not directly callable. If such overriding is intentional, then this should not be an issue: No one should be writing code that tries to by-pass the override. However, if the overriding is accidentally, then either the <i>native</i> method should be renamed, or the <i>native</i> class should provide a wrapper method so that the functionality of the overridden method is made available under a different name.</p> <h3>&quot;use base&quot; and Fully-qualified Method Names</h3>
<p>The foreign inheritance methodology handled by the above is predicated on non-Object::InsideOut classes that generate their own objects and expect their object methods to be invoked via those objects.</p>
<p>There are exceptions to this rule:</p>
<dl> 
<dt>1. Foreign object methods that expect to be invoked via the inheriting class's object, or foreign object methods that don't care how they are invoked (i.e., they don't make reference to the invoking object).</dt> 
<dd>This is the case where a class provides auxiliary methods for your objects, but from which you don't actually create any objects (i.e., there is no corresponding foreign object, and &quot;$obj-&gt;inherit($foreign)&quot; is not used.) <p>In this case, you can either:</p> <p>a. Declare the foreign class using the standard method (i.e., &quot;use Object::InsideOut qw(Foreign::Class);&quot;), and invoke its methods using their full path (e.g., &quot;$obj-&gt;Foreign::Class::method();&quot;); or</p> <p>b. You can use the base pragma so that you don't have to use the full path for foreign methods.</p>  <pre> package My::Class; {
     use Object::InsideOut;
     use base 'Foreign::Class';
     ...
 }
    </pre> <p>The former scheme is faster.</p> </dd> 
<dt>2. Foreign class methods that expect to be invoked via the inheriting class.</dt> 
<dd>As with the above, you can either invoke the class methods using their full path (e.g., &quot;My::Class-&gt;Foreign::Class::method();&quot;), or you can &quot;use base&quot; so that you don't have to use the full path. Again, using the full path is faster. <p>Class::Singleton is an example of this type of class.</p> </dd> 
<dt>3. Class methods that don't care how they are invoked (i.e., they don't make reference to the invoking class).</dt> 
<dd>In this case, you can either use &quot;use Object::InsideOut qw(Foreign::Class);&quot; for consistency, or use &quot;use base qw(Foreign::Class);&quot; if (slightly) better performance is needed.</dd>
</dl>
<p>If you're not familiar with the inner workings of the foreign class such that you don't know if or which of the above exceptions applies, then the formulaic approach would be to first use the documented method for foreign inheritance (i.e., &quot;use Object::InsideOut qw(Foreign::Class);&quot;). If that works, then I strongly recommend that you just use that approach unless you have a good reason not to. If it doesn't work, then try &quot;use base&quot;.</p> <h2>INTROSPECTION</h2>
<p>For Perl 5.8.0 and later, Object::InsideOut provides an introspection API that allow you to obtain metadata on a class's hierarchy, constructor parameters, and methods.</p>
<dl> 
<dt>my $meta = My::Class-&gt;<b>meta()</b>;</dt> 
 
<dt>my $meta = $obj-&gt;<b>meta()</b>;</dt> 
<dd>The &quot;-&gt;meta()&quot; method, which is exported by Object::InsideOut to each class, returns an Object::InsideOut::Metadata object which can then be <i>queried</i> for information about the invoking class or invoking object's class:  <pre> # Get an object's class hierarchy
 my @classes = $obj-&gt;meta()-&gt;get_classes();
 # Get info on the args for a class's constructor (i.e., -&gt;new() parameters)
 my %args = My::Class-&gt;meta()-&gt;get_args();
 # Get info on the methods that can be called by an object
 my %methods = $obj-&gt;meta()-&gt;get_methods();
    </pre> </dd> 
<dt>My::Class-&gt;<b>isa()</b>;</dt> 
 
<dt>$obj-&gt;<b>isa()</b>;</dt> 
<dd>When called in an array context, calling &quot;-&gt;isa()&quot; without any arguments on an Object::InsideOut class or object returns a list of the classes in the class hierarchy for that class or object, and is equivalent to:  <pre> my @classes = $obj-&gt;meta()-&gt;get_classes();
    </pre> <p>When called in a scalar context, it returns an array ref containing the classes.</p> </dd> 
<dt>My::Class-&gt;<b>can()</b>;</dt> 
 
<dt>$obj-&gt;<b>can()</b>;</dt> 
<dd>When called in an array context, calling &quot;-&gt;can()&quot; without any arguments on an Object::InsideOut class or object returns a list of the method names for that class or object, and is equivalent to:  <pre> my %methods = $obj-&gt;meta()-&gt;get_methods();
 my @methods = keys(%methods);
    </pre> <p>When called in a scalar context, it returns an array ref containing the method names.</p> </dd>
</dl>
<p>See Object::InsideOut::Metadata for more details.</p> <h2>THREAD SUPPORT</h2>
<p>For Perl 5.8.1 and later, Object::InsideOut fully supports threads (i.e., is thread safe), and supports the sharing of Object::InsideOut objects between threads using threads::shared.</p>
<p>To use Object::InsideOut in a threaded application, you must put &quot;use threads;&quot; at the beginning of the application. (The use of &quot;require threads;&quot; after the program is running is not supported.) If object sharing is to be utilized, then &quot;use threads::shared;&quot; should follow.</p>
<p>If you just &quot;use threads;&quot;, then objects from one thread will be copied and made available in a child thread.</p>
<p>The addition of &quot;use threads::shared;&quot; in and of itself does not alter the behavior of Object::InsideOut objects. The default behavior is to <i>not</i> share objects between threads (i.e., they act the same as with &quot;use threads;&quot; alone).</p>
<p>To enable the sharing of objects between threads, you must specify which classes will be involved with thread object sharing. There are two methods for doing this. The first involves setting a &quot;::shared&quot; variable (inside a &quot;BEGIN&quot; block) for the class prior to its use:</p>

<pre> use threads;
 use threads::shared;
 BEGIN {
     $My::Class::shared = 1;
 }
 use My::Class;
</pre>
<p>The other method is for a class to add a &quot;:SHARED&quot; flag to its &quot;use Object::InsideOut ...&quot; declaration:</p>

<pre> package My::Class; {
     use Object::InsideOut ':SHARED';
     ...
 }
</pre>
<p>When either sharing flag is set for one class in an object hierarchy, then all the classes in the hierarchy are affected.</p>
<p>If a class cannot support thread object sharing (e.g., one of the object fields contains code refs [which Perl cannot share between threads]), it should specifically declare this fact:</p>

<pre> package My::Class; {
     use Object::InsideOut ':NOT_SHARED';
     ...
 }
</pre>
<p>However, you cannot mix thread object sharing classes with non-sharing classes in the same class hierarchy:</p>

<pre> use threads;
 use threads::shared;
 package My::Class; {
     use Object::InsideOut ':SHARED';
     ...
 }
 package Other::Class; {
     use Object::InsideOut ':NOT_SHARED';
     ...
 }
 package My::Derived; {
     use Object::InsideOut qw(My::Class Other::Class);   # ERROR!
     ...
 }
</pre>
<p>Here is a complete example with thread object sharing enabled:</p>

<pre> use threads;
 use threads::shared;
 package My::Class; {
     use Object::InsideOut ':SHARED';
     # One list-type field
     my @data :Field :Type(list) :Acc(data);
 }
 package main;
 # New object
 my $obj = My::Class-&gt;new();
 # Set the object's 'data' field
 $obj-&gt;data(qw(foo bar baz));
 # Print out the object's data
 print(join(', ', @{$obj-&gt;data()}), &quot;\n&quot;);       # &quot;foo, bar, baz&quot;
 # Create a thread and manipulate the object's data
 my $rc = threads-&gt;create(
         sub {
             # Read the object's data
             my $data = $obj-&gt;data();
             # Print out the object's data
             print(join(', ', @{$data}), &quot;\n&quot;);  # &quot;foo, bar, baz&quot;
             # Change the object's data
             $obj-&gt;data(@$data[1..2], 'zooks');
             # Print out the object's modified data
             print(join(', ', @{$obj-&gt;data()}), &quot;\n&quot;);  # &quot;bar, baz, zooks&quot;
             return (1);
         }
     )-&gt;join();
 # Show that changes in the object are visible in the parent thread
 # I.e., this shows that the object was indeed shared between threads
 print(join(', ', @{$obj-&gt;data()}), &quot;\n&quot;);       # &quot;bar, baz, zooks&quot;
</pre> <h2>HASH ONLY CLASSES</h2>
<p>For performance considerations, it is recommended that arrays be used for class fields whenever possible. The only time when hash-bases fields are required is when a class must provide its own object ID, and those IDs are something other than low-valued integers. In this case, hashes must be used for fields not only in the class that defines the object ID subroutine, but also in every class in any class hierarchy that include such a class.</p>
<p>The <i>hash only</i> requirement can be enforced by adding the &quot;:HASH_ONLY&quot; flag to a class's &quot;use Object::InsideOut ...&quot; declaration:</p>

<pre> package My::Class; {
     use Object::InsideOut ':hash_only';
     ...
 }
</pre>
<p>This will cause Object::Inside to check every class in any class hierarchy that includes such flagged classes to make sure their fields are hashes and not arrays. It will also fail any -&gt;<b>create_field()</b> call that tries to create an array-based field in any such class.</p> <h2>SECURITY</h2>
<p>In the default case where Object::InsideOut provides object IDs that are sequential integers, it is possible to hack together a <i>fake</i> Object::InsideOut object, and so gain access to another object's data:</p>

<pre> my $fake = bless(\do{my $scalar}, 'Some::Class');
 $$fake = 86;   # ID of another object
 my $stolen = $fake-&gt;get_data();
</pre>
<p>Why anyone would try to do this is unknown. How this could be used for any sort of malicious exploitation is also unknown. However, if preventing this sort of security issue is a requirement, it can be accomplished by adding the &quot;:SECURE&quot; flag to a class's &quot;use Object::InsideOut ...&quot; declaration:</p>

<pre> package My::Class; {
     use Object::InsideOut ':SECURE';
     ...
 }
</pre>
<p>This places the module &quot;Object::InsideOut::Secure&quot; in the class hierarchy. Object::InsideOut::Secure provides an :ID subroutine that generates random integers for object IDs, thus preventing other code from being able to create fake objects by <i>guessing</i> at IDs.</p>
<p>Using &quot;:SECURE&quot; mode requires Math::Random::MT::Auto (v5.04 or later).</p>
<p>Because the object IDs used with &quot;:SECURE&quot; mode are large random values, the :HASH_ONLY flag is forced on all the classes in the hierarchy.</p>
<p>For efficiency, it is recommended that the &quot;:SECURE&quot; flag be added to the topmost class(es) in a hierarchy.</p> <h2>ATTRIBUTE HANDLERS</h2>
<p>Object::InsideOut uses <i>attribute 'modify' handlers</i> as described in &quot;Package-specific Attribute Handling&quot; in attributes, and provides a mechanism for adding attribute handlers to your own classes. Instead of naming your attribute handler as &quot;MODIFY_*_ATTRIBUTES&quot;, name it something else and then label it with the &quot;:MODIFY_*_ATTRIBUTES&quot; attribute (or &quot;:MOD_*_ATTRS&quot; for short). Your handler should work just as described in &quot;Package-specific Attribute Handling&quot; in attributes with regard to its input arguments, and must return a list of the attributes which were not recognized by your handler. Here's an example:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     sub _scalar_attrs :MOD_SCALAR_ATTRS
     {
         my ($pkg, $scalar, @attrs) = @_;
         my @unused_attrs;         # List of any unhandled attributes
         while (my $attr = shift(@attrs)) {
             if ($attr =~ /.../) {
                 # Handle attribute
                 ...
             } else {
                 # We don't handle this attribute
                 push(@unused_attrs, $attr);
             }
         }
         return (@unused_attrs);   # Pass along unhandled attributes
     }
 }
</pre>
<p>Attribute 'modify' handlers are called <i>upward</i> through the class hierarchy (i.e., <i>bottom up</i>). This provides child classes with the capability to <i>override</i> the handling of attributes by parent classes, or to add attributes (via the returned list of unhandled attributes) for parent classes to process.</p>
<p>Attribute 'modify' handlers should be located at the beginning of a package, or at least before any use of attributes on the corresponding type of variable or subroutine:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     sub _array_attrs :MOD_ARRAY_ATTRS
     {
        ...
     }
     my @my_array :MyArrayAttr;
 }
</pre>
<p>For <i>attribute 'fetch' handlers</i>, follow the same procedures: Label the subroutine with the &quot;:FETCH_*_ATTRIBUTES&quot; attribute (or &quot;:FETCH_*_ATTRS&quot; for short). Contrary to the documentation in &quot;Package-specific Attribute Handling&quot; in attributes, <i>attribute 'fetch' handlers</i> receive <b>two</b> arguments: The relevant package name, and a reference to a variable or subroutine for which package-defined attributes are desired.</p>
<p>Attribute handlers are normal rendered hidden.</p> <h2>SPECIAL USAGE</h2> <h3>Usage With &quot;Exporter&quot;</h3>
<p>It is possible to use Exporter to export functions from one inside-out object class to another:</p>

<pre> use strict;
 use warnings;
 package Foo; {
     use Object::InsideOut 'Exporter';
     BEGIN {
         our @EXPORT_OK = qw(foo_name);
     }
     sub foo_name
     {
         return (__PACKAGE__);
     }
 }
 package Bar; {
     use Object::InsideOut 'Foo' =&gt; [ qw(foo_name) ];
     sub get_foo_name
     {
         return (foo_name());
     }
 }
 package main;
 print(&quot;Bar got Foo's name as '&quot;, Bar::get_foo_name(), &quot;'\n&quot;);
</pre>
<p>Note that the &quot;BEGIN&quot; block is needed to ensure that the Exporter symbol arrays (in this case @EXPORT_OK) get populated properly.</p> <h3>Usage With &quot;require&quot; and &quot;mod_perl&quot;</h3>
<p>Object::InsideOut usage under mod_perl and with runtime-loaded classes is supported automatically; no special coding is required.</p>
<p><b>Caveat</b>: Runtime loading of classes should be performed before any objects are created within any of the classes in their hierarchies. If Object::InsideOut cannot create a hierarchy because of previously created objects (even if all those objects have been destroyed), a runtime error will be generated.</p> <h3>Singleton Classes</h3>
<p>A singleton class is a case where you would provide your own &quot;-&gt;new()&quot; method that in turn calls Object::InsideOut's &quot;-&gt;new()&quot; method:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     my $singleton;
     sub new {
         my $thing = shift;
         if (! $singleton) {
             $singleton = $thing-&gt;Object::InsideOut::new(@_);
         }
         return ($singleton);
     }
 }
</pre> <h2>DIAGNOSTICS</h2>
<p>Object::InsideOut uses &quot;Exception::Class&quot; for reporting errors. The base error class for this module is &quot;OIO&quot;. Here is an example of the basic manner for trapping and handling errors:</p>

<pre> my $obj;
 eval { $obj = My::Class-&gt;new(); };
 if (my $e = OIO-&gt;caught()) {
     warn('Failure creating object: '.$e);
     ...
 }
</pre>
<p>A more comprehensive approach might employ elements of the following:</p>

<pre> eval { ... };
 if (my $e = OIO-&gt;caught()) {
     # An error generated by Object::InsideOut
     ...
 } elsif (my $e = Exception::Class::Base-&gt;caught()) {
     # An error generated by other code that uses Exception::Class
     ...
 } elsif ($@) {
     # An unhandled error (i.e., generated by code that doesn't use
     # Exception::Class)
     ...
 }
</pre>
<p>I have tried to make the messages and information returned by the error objects as informative as possible. Suggested improvements are welcome. Also, please bring to my attention any conditions that you encounter where an error occurs as a result of Object::InsideOut code that doesn't generate an Exception::Class object. Here is one such error:</p>
<dl> 
<dt>Invalid ARRAY/HASH attribute</dt> 
<dd>This error indicates you forgot &quot;use Object::InsideOut;&quot; in your class's code.</dd>
</dl>
<p>Object::InsideOut installs a &quot;__DIE__&quot; handler (see &quot;die LIST&quot; in perlfunc and &quot;eval BLOCK&quot; in perlfunc) to catch any errant exceptions from class-specific code, namely, &quot;:Init&quot;, &quot;:Replicate&quot;, &quot;:Destroy&quot;, etc. subroutines. When using &quot;eval&quot; blocks inside these subroutines, you should localize $SIG{'__DIE__'} to keep Object::InsideOut's &quot;__DIE__&quot; handler from interfering with exceptions generated inside the &quot;eval&quot; blocks. For example:</p>

<pre> sub _init :Init {
     ...
     eval {
         local $SIG{'__DIE__'};
         ...
     };
     if $@ {
         # Handle caught exception
     }
     ...
 }
</pre>
<p>Here's another example, where the &quot;die&quot; function is used as a method of flow control for leaving an &quot;eval&quot; block:</p>

<pre> eval {
     local $SIG{'__DIE__'};           # Suppress any existing __DIE__ handler
     ...
     die({'found' =&gt; 1}) if $found;   # Leave the eval block
     ...
 };
 if ($@) {
     die unless (ref($@) &amp;&amp; $@-&gt;{'found'});   # Propagate any 'real' error
     # Handle 'found' case
     ...
 }
 # Handle 'not found' case
</pre>
<p>Similarly, if calling code from other modules that use the above flow control mechanism, but without localizing $SIG{'__DIE__'}, you can workaround this deficiency with your own &quot;eval&quot; block:</p>

<pre> eval {
     local $SIG{'__DIE__'};     # Suppress any existing __DIE__ handler
     Some::Module::func();      # Call function that fails to localize
 };
 if ($@) {
     # Handle caught exception
 }
</pre>
<p>In addition, you should file a bug report against the offending module along with a patch that adds the missing &quot;local $SIG{'__DIE__'};&quot; statement.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>If you receive an error similar to this:</p>

<pre> ERROR: Attempt to DESTROY object ID 1 of class Foo twice
</pre>
<p>the cause may be that some module used by your application is doing &quot;require threads&quot; somewhere in the background. DBI is one such module. The workaround is to add &quot;use threads;&quot; at the start of your application.</p>
<p>Another cause of the above is returning a non-shared object from a thread either explicitly or implicitly when the result of the last statement in the thread subroutine is an object. For example:</p>

<pre> sub thr_func {
     my $obj = MyClass-&gt;new();
 }
</pre>
<p>which is equivalent to:</p>

<pre> sub thr_func {
     return MyClass-&gt;new();
 }
</pre>
<p>This can be avoided by ensuring your thread subroutine ends with &quot;return;&quot;.</p>
<p>The equality operator (e.g., &quot;if ($obj1 == $obj2) { ...&quot;) is overloaded for &quot;:SHARED&quot; classes when threads::shared is loaded. The overload subroutine compares object classes and IDs because references to the same thread shared object may have different refaddrs.</p>
<p>You cannot overload an object to a scalar context (i.e., can't &quot;:SCALARIFY&quot;).</p>
<p>You cannot use two instances of the same class with mixed thread object sharing in same application.</p>
<p>Cannot use attributes on <i>subroutine stubs</i> (i.e., forward declaration without later definition) with &quot;:Automethod&quot;:</p>

<pre> package My::Class; {
     sub method :Private;   # Will not work
     sub _automethod :Automethod
     {
         # Code to handle call to 'method' stub
     }
 }
</pre>
<p>Due to limitations in the Perl parser, the entirety of any one attribute must be on a single line. (However, multiple attributes may appear on separate lines.)</p>
<p>If a <i>set</i> accessor accepts scalars, then you can store any inside-out object type in it. If its &quot;Type&quot; is set to &quot;HASH&quot;, then it can store any <i>blessed hash</i> object.</p>
<p>Returning objects from threads does not work:</p>

<pre> my $obj = threads-&gt;create(sub { return (Foo-&gt;new()); })-&gt;join();  # BAD
</pre>
<p>Instead, use thread object sharing, create the object before launching the thread, and then manipulate the object inside the thread:</p>

<pre> my $obj = Foo-&gt;new();   # Class 'Foo' is set ':SHARED'
 threads-&gt;create(sub { $obj-&gt;set_data('bar'); })-&gt;join();
 my $data = $obj-&gt;get_data();
</pre>
<p>Due to a limitation in threads::shared version 1.39 and earlier, if storing shared objects inside other shared objects, you should use &quot;delete()&quot; to remove them from internal fields (e.g., &quot;delete($field[$$self]);&quot;) when necessary so that the objects' destructor gets called. Upgrading to version 1.40 or later alleviates most of this issue except during global destruction. See threads::shared for more.</p>
<p>With Perl 5.8.8 and earlier, there are bugs associated with threads::shared that may prevent you from storing objects inside of shared objects, or using foreign inheritance with shared objects. With Perl 5.8.9 (and later) together with threads::shared 1.15 (and later), you can store shared objects inside of other shared objects, and you can use foreign inheritance with shared objects (provided the foreign class supports shared objects as well).</p>
<p>Due to internal complexities, the following actions are not supported in code that uses threads::shared while there are any threads active:</p>
<ul> <li>Runtime loading of Object::InsideOut classes</li> <li>Using -&gt;<b>add_class()</b></li>
</ul>
<p>It is recommended that such activities, if needed, be performed in the main application code before any threads are created (or at least while there are no active threads).</p>
<p>For Perl 5.6.0 through 5.8.0, a Perl bug prevents package variables (e.g., object attribute arrays/hashes) from being referenced properly from subroutine refs returned by an &quot;:Automethod&quot; subroutine. For Perl 5.8.0 there is no workaround: This bug causes Perl to core dump. For Perl 5.6.0 through 5.6.2, the workaround is to create a ref to the required variable inside the &quot;:Automethod&quot; subroutine, and use that inside the subroutine ref:</p>

<pre> package My::Class; {
     use Object::InsideOut;
     my %data;
     sub auto :Automethod
     {
         my $self = $_[0];
         my $name = $_;
         my $data = \%data;      # Workaround for 5.6.X bug
         return sub {
                     my $self = shift;
                     if (! @_) {
                         return ($$data{$name});
                     }
                     $$data{$name} = shift;
                };
     }
 }
</pre>
<p>For Perl 5.8.1 through 5.8.4, a Perl bug produces spurious warning messages when threads are destroyed. These messages are innocuous, and can be suppressed by adding the following to your application code:</p>

<pre> $SIG{'__WARN__'} = sub {
         if ($_[0] !~ /^Attempt to free unreferenced scalar/) {
             print(STDERR @_);
         }
     };
</pre>
<p>A better solution would be to upgrade threads and threads::shared from CPAN, especially if you encounter other problems associated with threads.</p>
<p>For Perl 5.8.4 and 5.8.5, the &quot;Storable&quot; feature does not work due to a Perl bug. Use Object::InsideOut v1.33 if needed.</p>
<p>Due to bugs in the Perl interpreter, using the introspection API (i.e. &quot;-&gt;meta()&quot;, etc.) requires Perl 5.8.0 or later.</p>
<p>The version of Want that is available via PPM for ActivePerl is defective, and causes failures when using &quot;:lvalue&quot; accessors. Remove it, and then download and install the Want module using CPAN.</p>
<p>Devel::StackTrace (used by Exception::Class) makes use of the <i>DB</i> namespace. As a consequence, Object::InsideOut thinks that &quot;package DB&quot; is already loaded. Therefore, if you create a class called <i>DB</i> that is sub-classed by other packages, you may need to &quot;require&quot; it as follows:</p>

<pre> package DB::Sub; {
     require DB;
     use Object::InsideOut qw(DB);
     ...
 }
</pre>
<p>View existing bug reports at, and submit any new bugs, problems, patches, etc. to: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Object-InsideOut&gt;</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>Perl 5.6.0 or later</dt> 
 
<dt>Exception::Class v1.22 or later</dt> 
 
<dt>Scalar::Util v1.10 or later</dt> 
<dd>It is possible to install a <i>pure perl</i> version of Scalar::Util, however, it will be missing the <b>weaken()</b> function which is needed by Object::InsideOut. You'll need to upgrade your version of Scalar::Util to one that supports its &quot;XS&quot; code.</dd> 
<dt>Test::More v0.50 or later</dt> 
<dd>Needed for testing during installation.</dd> 
<dt>Want v0.12 or later</dt> 
<dd>Optional. Provides support for &quot;:lvalue Accessors&quot;.</dd> 
<dt>Math::Random::MT::Auto v5.04 or later)</dt> 
<dd>Optional. Provides support for :SECURE mode.</dd>
</dl>
<p>To cover all of the above requirements and more, it is recommended that you install Bundle::Object::InsideOut using CPAN:</p>

<pre> perl -MCPAN -e 'install Bundle::Object::InsideOut'
</pre>
<p>This will install the latest versions of all the required and optional modules needed for full support of all of the features provided by Object::InsideOut.</p> <h2>SEE ALSO</h2>
<p>Object::InsideOut on MetaCPAN: &lt;https://metacpan.org/release/Object-InsideOut&gt;</p>
<p>Code repository: &lt;https://github.com/jdhedden/Object-InsideOut&gt;</p>
<p>Inside-out Object Model: &lt;http://www.perlfoundation.org/perl5/index.cgi?inside_out_object&gt;, &lt;http://www.perlmonks.org/?node_id=219378&gt;, &lt;http://www.perlmonks.org/?node_id=483162&gt;, &lt;http://www.perlmonks.org/?node_id=515650&gt;, Chapters 15 and 16 of <i>Perl Best Practices</i> by Damian Conway</p>
<p>Object::InsideOut::Metadata</p>
<p>Storable, &lt;Exception:Class&gt;, Want, Math::Random::MT::Auto, attributes, overload</p>
<p>Sample code in the <i>examples</i> directory of this distribution on CPAN.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Abigail &lt;perl AT abigail DOT nl&gt; for inside-out objects in general.</p>
<p>Damian Conway &lt;dconway AT cpan DOT org&gt; for Class::Std, and for delegator methods.</p>
<p>David A. Golden &lt;dagolden AT cpan DOT org&gt; for thread handling for inside-out objects.</p>
<p>Dan Kubb &lt;dan.kubb-cpan AT autopilotmarketing DOT com&gt; for &quot;:Chained&quot; methods.</p> <h2>AUTHOR</h2>
<p>Jerry D. Hedden, &lt;jdhedden AT cpan DOT org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005 - 2012 Jerry D. Hedden. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>TRANSLATIONS</h2>
<p>A Japanese translation of this documentation by TSUJII, Naofumi &lt;tsun DOT nt AT gmail DOT com&gt; is available at &lt;http://perldoc.jp/docs/modules/&gt;.</p>
