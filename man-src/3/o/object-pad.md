---
title: "Object::Pad(3)"
name: "object-pad"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-pad/"
description: "\"Object::Pad\" – a simple syntax for lexical field-based objects"
---

<p>&quot;Object::Pad&quot; – a simple syntax for lexical field-based objects</p> <h2>SYNOPSIS</h2>
<p>On perl version 5.26 onwards:</p><pre><code>   use v5.26;
   use Object::Pad;
   class Point {
      field $x :param = 0;
      field $y :param = 0;
      method move ($dX, $dY) {
         $x += $dX;
         $y += $dY;
      }
      method describe () {
         print "A point at ($x, $y)\n";
      }
   }
   Point-&gt;new(x =&gt; 5, y =&gt; 10)-&gt;describe;</code></pre><p>Or, for older perls that lack signatures:</p><pre><code>   use Object::Pad;
   class Point {
      field $x :param = 0;
      field $y :param = 0;
      method move {
         my ($dX, $dY) = @_;
         $x += $dX;
         $y += $dY;
      }
      method describe {
         print "A point at ($x, $y)\n";
      }
   }
   Point-&gt;new(x =&gt; 5, y =&gt; 10)-&gt;describe;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple syntax for creating object classes, which uses private variables that look like lexicals as object member fields.</p> <h3>Relation to &quot;use feature 'class'&quot;</h3>
<p>Since its original creation, this module has evolved to become the test-bed for refining the design of what a good class-based object system would look like for Perl. While useful in its own right, it also acts as a preview of what Perl's &quot;use feature 'class'&quot; syntax will likely become. Being a CPAN module, this can be iterated much faster than core Perl, which only gets one major release per year. Getting the design right in this module first therefore helps to reduce the amount of development time needed in core Perl.</p>
<p>Where features overlap, both this module and the &quot;class&quot; feature added to recent Perl versions should largely agree on syntax and semantics. This module will likely always be ahead of core Perl in terms of exact abilties because it is acting as a test-bed for these new ideas. However, where both implementations support the same idea, they should in general use the same syntax and semantics to provide it.</p>
<p>If you are interested in using this object system in new code in a way that will be forward-compatible with the feature added directly in newer Perl versions, while also supporting versions of Perl before this feature was added, you may wish to use instead the module Feature::Compat::Class. That module enables the core Perl feature on the latest version of Perl, or uses &quot;Object::Pad&quot; to fill in the missing syntax and features on older Perl versions.</p> <h3>Experimental Features</h3>
<p><i>Since version 0.63.</i></p>
<p>While most of this module has evolved into a stable state, recently-added parts remain <b>experimental</b> because the design is still evolving, and many features and ideas have yet to implemented. Of these experimental features, feel free to try them out in newly-developed code, but don't complain if a later version is incompatible with your current code and you'll have to change it. Once individual features are stable and no longer declared experimental, they should have the same stability guarantees as any other long-term supported CPAN module, or core Perl itself.</p>
<p>That all said, please do get in contact if you find the module overall useful. The more feedback you provide in terms of what features you are using, what you find works, and what doesn't, will help the ongoing development and hopefully eventual stability of the design - both within this CPAN module and as the wider experiment to provide it as a core Perl feature. See the &quot;FEEDBACK&quot; section.</p>
<p>Features of this module that are currently marked as experimental provoke warnings in the &quot;experimental&quot; category, unless silenced. You can silence this with &quot;no warnings 'experimental'&quot; but then that will silence every experimental warning, which may hide others unintentionally. For a more fine-grained approach you can instead use the import line for this module to only silence the module's warnings selectively:</p>

<pre>   use Object::Pad ':experimental(mop)';
   use Object::Pad ':experimental(custom_field_attr)';
   use Object::Pad ':experimental(composed_adjust)';
   use Object::Pad ':experimental(inherit_field)';
   use Object::Pad ':experimental(apply_phaser)';
   use Object::Pad ':experimental(lexical_class)';
   use Object::Pad ':experimental(:all)';  # all of the above
</pre>
<p><i>Since version 0.64.</i></p>
<p>Multiple experimental features can be enabled at once by giving multiple names in the parens, separated by spaces:</p>

<pre>   use Object::Pad ':experimental(mop custom_field_attr)';
</pre>
<p><i>Since version 0.810</i> attempting to request all of the experiments at once by using an empty :experimental() is currently accepted, but yields a warning. This may be removed in future.</p> <h3>Automatic Construction</h3>
<p>Classes are automatically provided with a constructor method, called &quot;new&quot;, which helps create the object instances. This may respond to passed arguments, automatically assigning values of fields, and invoking other blocks of code provided by the class. It proceeds in the following stages:</p>
<p><i>The BUILDARGS phase</i></p>
<p>If the class provides a &quot;BUILDARGS&quot; class method, that is used to mangle the list of arguments before the &quot;BUILD&quot; blocks are called. Note this must be a class method not an instance method (and so implemented using &quot;sub&quot;). It should perform any &quot;SUPER&quot; chaining as may be required.</p>

<pre>   @args = $class-&gt;BUILDARGS( @_ )
</pre>
<p><i>Field assignment</i></p>
<p>If any field in the class has the &quot;:param&quot; attribute, then the constructor will expect to receive its argmuents in an even-sized list of name/value pairs. This applies even to fields inherited from the parent class or applied roles. It is therefore a good idea to shape the parameters to the constructor in this way in roles, and in classes if you intend your class to be extended.</p>
<p>The constructor will also check for required parameters (these are all the parameters for fields that do not have default initialisation expressions). If any of these are missing an exception is thrown.</p>
<p><i>The BUILD phase</i></p>
<p>As part of the construction process, every &quot;BUILD&quot; phaser of every component class will be invoked. Each will be passed in the list of arguments the constructor was invoked with as arguments. Each class should perform its required setup behaviour, but does not need to chain to the &quot;SUPER&quot; class first; this is handled automatically.</p>
<p><i>The ADJUST phase</i></p>
<p>Next, every &quot;ADJUST&quot; phaser of every component class is invoked. This happens after the fields are assigned their initial values and the &quot;BUILD&quot; blocks have been run.</p>
<p><i>The strict-checking phase</i></p>
<p>Finally, before the object is returned, if the &quot;:strict(params)&quot; class attribute is present, then the constructor will throw an exception if there are any remaining named arguments left over after assigning them to fields as per &quot;:param&quot; declarations, and running any &quot;ADJUST&quot; blocks.</p> <h2>KEYWORDS</h2> <h3>class</h3>
<pre>   class Name :ATTRS... {
      ...
   }
   class Name :ATTRS...;
</pre>
<p>Behaves similarly to the &quot;package&quot; keyword, but provides a package that defines a new class. Such a class provides an automatic constructor method called &quot;new&quot;.</p>
<p>As with &quot;package&quot;, an optional block may be provided. If so, the contents of that block define the new class and the preceding package continues afterwards. If not, it sets the class as the package context of following keywords and definitions.</p>
<p>As with &quot;package&quot;, an optional version declaration may be given. If so, this sets the value of the package's $VERSION variable.</p>

<pre>   class Name VERSION { ... }
   class Name VERSION;
</pre>
<p>An optional list of attributes may be supplied in similar syntax as for subs or lexical variables. (These are annotations about the class itself; the concept should not be confused with per-object-instance data, which here is called &quot;fields&quot;).</p>
<p>Whitespace is permitted within the value and is automatically trimmed, but as standard Perl parsing rules, no space is permitted between the attribute's name and the open parenthesis of its value:</p>

<pre>   :attr( value here )     # is permitted
   :attr (value here)      # not permitted
</pre>
<p>The following class attributes are supported:</p>
<p><i>:isa</i></p>

<pre>   :isa(CLASS)
   :isa(CLASS CLASSVER)
</pre>
<p><i>Since version 0.57.</i></p>
<p>Declares a superclass that this class extends. At most one superclass is supported.</p>
<p>If the package providing the superclass does not exist, an attempt is made to load it by code equivalent to</p>

<pre>   require CLASS;
</pre>
<p>and thus it must either already exist, or be locatable via the usual @INC mechanisms.</p>
<p>The superclass may or may not itself be implemented by &quot;Object::Pad&quot;, but if it is not then see &quot;SUBCLASSING CLASSIC PERL CLASSES&quot; for further detail on the semantics of how this operates.</p>
<p>An optional version check can also be supplied; it performs the equivalent of</p>

<pre>   BaseClass-&gt;VERSION( $ver )
</pre>
<p><i>:does</i></p>

<pre>   :does(ROLE)
   :does(ROLE ROLEVER)
</pre>
<p><i>Since version 0.57.</i></p>
<p>Composes a role into the class; optionally requiring a version check on the role package.</p>
<p>Multiple roles can be composed by using multiple &quot;:does&quot; attributes, one per role.</p>
<p>The package will be loaded in a similar way to how the &quot;:isa&quot; attribute is handled.</p>
<p><i>:abstract</i></p>

<pre>   :abstract
</pre>
<p><i>Since version 0.817.</i></p>
<p>Declares that this class is <i>abstract</i>. An abstract class is permitted to define required methods (i.e. named methods without a body definition).</p>
<p>Instances may not be created of this class type directly. Instead, a subclass of this class must be derived that provides method bodies for any of the named required methods. Any subclass of an abstract class must either provide bodies for all remaining required methods, or themselves be declared &quot;:abstract&quot; as well.</p>
<p>This provides a way in which a generic type of class can be created, that is intended for multiple different specialisations to further define different kinds of behaviour by providing bodies for those named methods. Being abstract means that instances cannot be created of this as-yet-incomplete class type.</p>
<p><i>:lexical_new</i></p>

<pre>   :lexical_new
</pre>
<p><i>Since version 0.822.</i></p>
<p>Causes the constructor for this class to be made available to the class body lexically, and <i>not</i> installed as a symbol in the package's symbol table. The effect of this is that code inside the class can make use of it as a lexical function, but it is not available to callers outside the class. In this way, a wrapper method in the class itself is fully in control of how, and when, instances of the class are constructed.</p>
<p>For example, a singleton class could be created by providing a wrapper class method that lazily creates a single instance stored in a lexical variable in the class, ensuring every call returns the same instance.</p>

<pre>   class A::Singleton :lexical_new {
      my $instance;
      method instance :common { $instance //= new(shift); }
      ...
   }
</pre>
<p>Note also that since methods are <i>not</i> considered when resolving bareword function call names, it is possible to provide a &quot;:common&quot; class method called &quot;new&quot;, which can wrap the default provided constructor. This can be useful for providing a constructor whose arguments are passed in some style other than the usual name/value pairs.</p>
<p>For example, if a class only has one parameter it is sometimes common style to simply pass that one value as the only constructor parameter.</p>

<pre>   class Path :lexical_new {
      field $filename :param :reader;
      method new :common ($filename) {
         return &amp;new( $class, filename =&gt; $filename );
      }
   }
   my $null = Path-&gt;new( &quot;/dev/null&quot; );
</pre>
<p>Note carefully that to do this you must use &quot;method&quot;. You cannot use &quot;sub&quot; here as that will redefine the content of the <i>lexical</i> sub &quot;new&quot;, rather than creating a new package-named one.</p>
<p><i>:repr(TYPE)</i></p>
<p>Sets the representation type for instances of this class. Must be one of the following values:</p>

<pre>   :repr(native)
</pre>
<p>The native representation. This is an opaque representation type whose contents are not specified. It only works for classes whose entire inheritance hierarchy is built only from classes based on &quot;Object::Pad&quot;.</p>

<pre>   :repr(HASH)
</pre>
<p>The representation will be a blessed hash reference. The instance data will be stored in an array referenced by a key called &quot;Object::Pad/slots&quot;, which is fairly unlikely to clash with existing storage on the instance. No other keys will be used; they are available for implementions and subclasses to use. The exact format of the value stored here is not specified and may change between module versions, though it can be relied on to be well-behaved as some kind of perl data structure for purposes of modules like Data::Dumper or serialisation into things like &quot;YAML&quot; or &quot;JSON&quot;.</p>

<pre>   :repr(keys)
</pre>
<p><i>Since version 0.803.</i></p>
<p>The representation will be a blessed hash reference. The instance data will be stored in individual keys of the hash, named after the class and the field variable name, separated by a &quot;/&quot; symbol. Objects in this representation should behave predictably with data printing modules like Data::Dumper or serialisation via &quot;YAML&quot; or &quot;JSON&quot;.</p>
<p>These two hash-based representation types may be useful when converting existing classes into using &quot;Object::Pad&quot; where there may be existing subclasses of it that presume a blessed hash for their own use.</p>

<pre>   :repr(magic)
</pre>
<p>The representation will use MAGIC to apply the instance data in a way that is invisible at the Perl level, and shouldn't get in the way of other things the instance is doing even in XS modules.</p>
<p>This representation type is the only one that will work for subclassing existing classes that do not use blessed hashes.</p>

<pre>   :repr(pvobj)
</pre>
<p><i>Since version 0.804.</i></p>
<p>The representation will be the &quot;SVt_PVOBJ&quot; type newly added to Perl, which offers more efficient storage for object instances. This is only available on Perl version 5.38.0 onwards.</p>
<p>This is also newly-added and may not be fully tested and reliable yet. Once it has more real-world testing and has proven reliable it may become the default instance representation on versions of Perl where it is available.</p>

<pre>   :repr(autoselect), :repr(default)
</pre>
<p><i>Since version 0.23.</i></p>
<p>This representation will select one of the representations above depending on what is best for the situation. Classes not derived from a non-&quot;Object::Pad&quot; base class will pick &quot;native&quot;, and classes derived from non-&quot;Object::Pad&quot; bases will pick either the &quot;HASH&quot; or &quot;magic&quot; forms depending on whether the instance is a blessed hash reference or some other kind.</p>
<p>This achieves the best combination of DWIM while still allowing the common forms of hash reference to be inspected by &quot;Data::Dumper&quot;, etc. This is the default representation type, and does not have to be specifically requested.</p>
<p><i>:strict(params)</i></p>
<p><i>Since version 0.43.</i></p>
<p>Can only be applied to classes that contain no &quot;BUILD&quot; phasers. If set, then the constructor will complain about any unrecognised named arguments passed to it (i.e. names that do not correspond to the &quot;:param&quot; of any defined field and left unconsumed by any &quot;ADJUST&quot; phaser).</p>
<p>Since &quot;BUILD&quot; phasers can inspect the arguments arbitrarily, the presence of any such phaser means the constructor cannot determine which named arguments are not recognised.</p>
<p>This attribute is a temporary stepping-stone for compatibility with existing code. It is recommended to enable this whenever possible, as a later version of this module will likely perform this behaviour unconditionally whenever no &quot;BUILD&quot; phasers are present.</p> <h3>class (anon)</h3>
<pre>   my $class = class :ATTRS... { ... };
</pre>
<p><i>Since version 0.809.</i></p>
<p>If a &quot;class&quot; keyword is not followed by a package name, it creates an anonymous class expression. This is an expression that yields a value suitable to use as a constructor invocant for creating instances of that class, without specifying what its package name will actually be.</p>
<p>This is useful for creating small one-off instances inline in expressions, such as in unit tests. Since it still accepts the usual attributes and inner body statements, it can be useful for creating one-off instances of roles, with required methods being applied.</p>

<pre>   my $testobj = (class {
      apply Role::Under::Test;
      method required { return &quot;a useful value&quot;; }
   })-&gt;new;
</pre>
<p>Due to limitations on how classes work in Perl, anonymous classes are still backed by long-lived named classes in the global symbol table, unlike true anonymous functions which can go out of scope and be reclaimed once no references to them remain in existence. This means that anonymous classes will retain references to any variables captured within them, even if the class expression itself goes out of scope and any instances created by it no longer remain.</p> <h3>role</h3>
<pre>   role Name :ATTRS... {
      ...
   }
   role Name :ATTRS...;
</pre>
<p><i>Since version 0.32.</i></p>
<p>Similar to &quot;class&quot;, but provides a package that defines a new role. A role acts similar to a class in some respects, and differently in others.</p>
<p>Like a class, a role can have a version, and named methods.</p>

<pre>   role Name VERSION {
      method a { ... }
      method b { ... }
   }
</pre>
<p>A role does not provide a constructor, and instances cannot directly be constructed. A role cannot extend a class.</p>
<p>A role can declare that it requires methods of given names from any class that implements the role.</p>

<pre>   role Name {
      requires METHOD;
   }
</pre>
<p>A role can provide instance fields. These are visible to any &quot;ADJUST&quot; phasers or methods provided by that role.</p>
<p><i>Since version 0.33.</i></p>

<pre>   role Name {
      field $f;
      ADJUST { $f = &quot;a value&quot;; }
      method f { return $f; }
   }
</pre>
<p><i>Since version 0.57</i> a role can declare that it provides another role:</p>

<pre>   role Name :does(OTHERROLE) { ... }
   role Name :does(OTHERROLE OTHERVER) { ... }
</pre>
<p>This will include all of the methods from the included role. Effectively this means that applying the &quot;outer&quot; role to a class will imply applying the other role as well.</p>
<p>The following role attributes are supported:</p>
<p><i>:compat(invokable)</i></p>
<p><i>Since version 0.35.</i></p>
<p>Enables a form of backward-compatibility behaviour useful for gradually upgrading existing code from classical Perl inheritance or mixins into using roles.</p>
<p>Normally, methods of a role cannot be directly invoked and the role must be applied to an Object::Pad-based class in order to be used. This however presents a problem when gradually upgrading existing code that already uses techniques like roles, multiple inheritance or mixins when that code may be split across multiple distributions, or for some other reason cannot be upgraded all at once. Methods within a role that has the :compat(invokable) attribute applied to it may be directly invoked on any object instance. This allows the creation of a role that can still provide code for existing classes written in classical Perl that has not yet been rewritten to use &quot;Object::Pad&quot;.</p>
<p>The tradeoff is that a :compat(invokable) role may not create field data using the &quot;field&quot; keyword. Whatever behaviours the role wishes to perform must be provided only by calling other methods on $self, or perhaps by making assumptions about the representation type of instances.</p>
<p>It should be stressed again: This option is <i>only</i> intended for gradual upgrade of existing classical Perl code into using &quot;Object::Pad&quot;. When all existing code is using &quot;Object::Pad&quot; then this attribute can be removed from the role.</p> <h3>my class</h3>
<pre>   my class Name :ATTRS... { ... }
</pre>
<p><i>Since version 0.819; experimental</i></p>
<p>If a &quot;class&quot; keyword is preceded by &quot;my&quot; it creates a class that has lexical visiblity, rather than being available globally via a fully-qualified name in the symbol table. This is useful for creating internal helper classes within modules, such as for returning complex structures, or simply to use internally without being visible to the caller. As the class itself is only visible lexically, callers in other scopes are unable to see it to create new instances of it.</p>

<pre>   class My::Module;
   my class HelperStructure
   {
      field $name :param :reader;
      field $value :param :reader;
   }
   method get_thing ()
   {
      return HelperStructure-&gt;new(
         name  =&gt; &quot;the name&quot;,
         value =&gt; &quot;the value&quot;,
      );
   }
</pre>
<p><b>Note:</b> the above is technically a lie. Current versions of perl do not support truely anonymous packages to be used as classes, so even these &quot;lexical&quot; classes are in fact named on the symbol table. However, they are given a name that is syntactically-impossible for regular code to create or use, and a const-returning lexical function is created with the correct lexical name, which returns the true name of the class, so that the &quot;-&gt;new&quot; method can still be called on it.</p>
<p>As a result of this limitation, there are a number of operations that lexical classes do not currently support - such as subclassing. It is hoped that later versions of either this module, or perl itself, will be able to expand on these abilities. For now, this feature remains an experimental best-effort basis.</p>
<p>Due to the way this lexical function works, it can stand in for the class name when used with the &quot;-&gt;isa&quot; method. Note carefully here, that the lexical class is used directly as a bareword and not quoted.</p>

<pre>   if( $obj-&gt;isa( HelperStructure ) ) { ... }
</pre>
<p>Additionally, as the right-hand side operand of the &quot;isa&quot; operator (in Perl version 5.32 or later) does not need quoting, it can be used there directly:</p>

<pre>   if( $obj isa HelperStructure ) { ... }
</pre> <h3>inherit</h3>
<pre>   inherit Classname;
   inherit Classname VER;
   inherit Classname LIST...;
   inherit Classname VER LIST...;
</pre>
<p><i>Since version 0.807.</i></p>
<p>Declares a superclass that this class extends. At most one superclass is supported. If present, this declaration must come before any methods or fields are declared, or any roles applied. (Other compile-time declarations such as &quot;use&quot; statements that import utility functions or other behaviours may be permitted before this, however, provided that they do not interact with the class structure in any way).</p>
<p>This is a newer form of the &quot;:isa&quot; attribute intended to be more flexible if import arguments or other features are added at a later time.</p>
<p>If the package providing the superclass does not exist, an attempt is made to load it by code equivalent to</p>

<pre>   require Classname;
</pre>
<p>and thus it must either already exist, or be locatable via the usual @INC mechanisms.</p>
<p>An optional version check can also be supplied; it performs the equivalent of</p>

<pre>   Classname-&gt;VERSION( $ver )
</pre>
<p>Experimentally <i>since version 0.807</i>, an optional list of arguments can also be provided, in similar syntax to those in a &quot;use&quot; statement. Currently this list of arguments must be names of fields to be inherited. Only fields in the base class that are annotated with the &quot;:inheritable&quot; attribute may be inherited. Once a field is inherited, methods and other expressions in the class body can use that field identically to any fields defined by that class itself.</p>

<pre>   class Class1 {
      field $x :inheritable = 123;
   }
   class Class2 {
      inherit Class1 '$x';
      field $y = 456;
      method describe { say &quot;Class2(x=$x,y=$y)&quot; }
   }
   Class2-&gt;new-&gt;describe;
</pre> <h3>apply</h3>
<pre>   apply Rolename;
   apply Rolename VER;
</pre>
<p><i>Since version 0.807.</i></p>
<p>Composes a role into the class; optionally requiring a version check on the role package. This is a newer form of the &quot;:does&quot; attribute intended to be more flexible if import arguments or other features are added at a later time.</p>
<p>Multiple roles can be composed by using multiple &quot;:does&quot; attributes, one per role.</p>
<p>&quot;apply&quot; statements can be freely mixed with other statements inside the body of the class. In particular, an &quot;apply&quot; statement that adds fields or methods may appear before or after the class has defined some of its own. It is not required that they appear first.</p> <h3>field</h3>
<pre>   field $var;
   field @var;
   field %var;
   field $var :ATTR ATTR...;
   field $var = EXPR;
   field $var //= EXPR;
   field $var ||= EXPR;
   field $var { BLOCK }
</pre>
<p><i>Since version 0.66.</i></p>
<p>Declares that the instances of the class or role have a member field of the given name. This member field will be accessible as a lexical variable within any &quot;method&quot; declarations and &quot;ADJUST&quot; phasers in the class.</p>
<p>Array and hash members are permitted and behave as expected; you do not need to store references to anonymous arrays or hashes.</p>
<p>Member fields are private to a class or role. They are not visible to users of the class, nor inherited by subclasses nor any class that a role is applied to. In order to provide access to them a class may wish to use &quot;method&quot; to create an accessor, or use the attributes such as &quot;:reader&quot; to get one generated.</p>
<p>The following field attributes are supported:</p>
<p><i>:reader, :reader(NAME)</i></p>
<p><i>Since version 0.27.</i></p>
<p>Generates a reader method to return the current value of the field. If no name is given, the name of the field is used. A single prefix character &quot;_&quot; will be removed if present.</p>

<pre>   field $x :reader;
   # equivalent to
   field $x;  method x { return $x }
</pre>
<p><i>Since version 0.55</i> these are permitted on any field type, but prior versions only allowed them on scalar fields. The reader method behaves identically to how a lexical variable would behave in the same context; namely returning a list of values from an array or key/value pairs from a hash when in list context, or the number of items or keys when in scalar context.</p>

<pre>   field @items :reader;
   foreach my $item ( $obj-&gt;items ) { ... }   # iterates the list of items
   my $count = $obj-&gt;items;                   # yields count of items
</pre>
<p><i>:writer, :writer(NAME)</i></p>
<p><i>Since version 0.27.</i></p>
<p>Generates a writer method to set a new value of the field from its arguments. If no name is given, the name of the field is used prefixed by &quot;set_&quot;. A single prefix character &quot;_&quot; will be removed if present.</p>

<pre>   field $x :writer;
   # equivalent to
   field $x;  method set_x { $x = shift; return $self }
</pre>
<p><i>Since version 0.28</i> a generated writer method will return the object invocant itself, allowing a chaining style.</p>

<pre>   $obj-&gt;set_x(&quot;x&quot;)
      -&gt;set_y(&quot;y&quot;)
      -&gt;set_z(&quot;z&quot;);
</pre>
<p><i>Since version 0.55</i> these are permitted on any field type, but prior versions only allowed them on scalar fields. On arrays or hashes, the writer method takes a list of values to be assigned into the field, completely replacing any values previously there.</p>
<p><i>:mutator, :mutator(NAME)</i></p>
<p><i>Since version 0.27.</i></p>
<p>Generates an lvalue mutator method to return or set the value of the field. These are only permitted for scalar fields. If no name is given, the name of the field is used. A single prefix character &quot;_&quot; will be removed if present.</p>

<pre>   field $x :mutator;
   # equivalent to
   field $x;  method x :lvalue { $x }
</pre>
<p><i>Since version 0.28</i> all of these generated accessor methods will include argument checking similar to that used by subroutine signatures, to ensure the correct number of arguments are passed - usually zero, but exactly one in the case of a &quot;:writer&quot; method.</p>
<p><i>:accessor, :accessor(NAME)</i></p>
<p><i>Since version 0.53.</i></p>
<p>Generates a combined reader-writer accessor method to set or return the value of the field. These are only permitted for scalar fields. If no name is given, the name of the field is used. A prefix character &quot;_&quot; will be removed if present.</p>
<p>This method takes either zero or one additional arguments. If an argument is passed, the value of the field is set from this argument (even if it is &quot;undef&quot;). If no argument is passed (i.e. &quot;scalar @_&quot; is false) then the field is not modified. In either case, the value of the field is then returned.</p>

<pre>   field $x :accessor;
   # equivalent to
   field $x;
   method x {
      $x = shift if @_;
      return $x;
   }
</pre>
<p><i>:weak</i></p>
<p><i>Since version 0.44.</i></p>
<p>Generated code which sets the value of this field will weaken it if it contains a reference. This applies to within the constructor if &quot;:param&quot; is given, and to a &quot;:writer&quot; accessor method. Note that this <i>only</i> applies to automatically generated code; not normal code written in regular method bodies. If you assign into the field variable you must remember to call &quot;Scalar::Util::weaken&quot; (or &quot;builtin::weaken&quot; on Perl 5.36 or above) yourself.</p>
<p><i>:param, :param(NAME)</i></p>
<p><i>Since version 0.41.</i></p>
<p>Sets this field to be initialised automatically in the generated constructor. This is only permitted on scalar fields. If no name is given, the name of the field is used. A single prefix character &quot;_&quot; will be removed if present.</p>
<p>Any field that has &quot;:param&quot; but does not have a default initialisation expression or block becomes a required argument to the constructor. Attempting to invoke the constructor without a named argument for this will throw an exception. In order to make a parameter optional, make sure to give it a default expression - even if that expression is &quot;undef&quot;:</p>

<pre>   field $x :param;          # this is required
   field $z :param = undef;  # this is optional
</pre>
<p>Any field that has a &quot;:param&quot; and an initialisation block will only run the code in the block if required by the constructor. If a named parameter is passed to the constructor for this field, then its code block will not be executed.</p>
<p>Values for fields are assigned by the constructor before any &quot;BUILD&quot; phasers are invoked.</p>
<p><i>:inheritable</i></p>
<p>Experimentally <i>since version 0.807</i> fields may be optionally inherited when deriving a subclass from another. Not every field is allowed to be inherited. This attribute marks a field as being available for subclasses to inherit.</p>
<p><i>Field Initialiser Expressions</i></p>
<p><i>Since version 0.54</i> a deferred statement block is also permitted, on any field variable type. This permits code to be executed as part of the instance constructor, rather than running just once when the class is set up. Code in a field initialisation block is roughly equivalent to being placed in a &quot;BUILD&quot; or &quot;ADJUST&quot; phaser.</p>
<p><i>Since version 0.73</i> this may also be written as a plain expression introduced by an equals symbol (&quot;=&quot;). This is equivalent to using a block. Note carefully: the equals symbol is part of the &quot;field&quot; syntax; it is <i>not</i> simply a runtime assignment operator that happens once at the time the class is declared. Just like the block form describe above, the expression is evaluated during the constructor of every instance.</p>
<p><i>Since version 0.74</i> this expression may also be written using a defined-or or logical-or assignment operator (&quot;//=&quot; or &quot;||=&quot;). In these case, the default expression will be evaluated and assigned if the caller did not pass a value to the constructor at all, or if the value passed was undef (for &quot;//=&quot;) or false (for &quot;||=&quot;). For most scalar parameters, where &quot;undef&quot; is not a valid value, you probably wanted to use &quot;//=&quot; to assign defaults.</p>

<pre>   class Action {
      field $timeout :param //= 20;
      ...
   }
   # The default of 20 will apply here too
   my $act = Action-&gt;new( timeout =&gt; $opts{timeout} );
</pre>
<p>Note that $self is specifically <i>not</i> visible during an initialiser expression. This is because the object is not yet fully constructed, so it would be dangerous to allow access to it while in this state. However, the &quot;__CLASS__&quot; keyword is available, so initialiser expressions can make use of class-based dispatch to invoke class-level methods to help provide values.</p>
<p>Field initialier expressions were originally experimental, but <i>since version</i> <i>0.800</i> no longer emit experimental warnings.</p>
<p><i>Since version 0.806</i> fields already declared in a class are visible during the initialisation expression of later fields, and their assigned value can be used here. If the earlier field had a &quot;:param&quot; declaration, it will have been assigned from the value passed to the constructor. Note however that all &quot;ADJUST&quot; phasers happen <i>after</i> field initialisation expressions, so any modified values set in such phasers will not be visible at this time.</p>
<p>Control flow that attempts to leave a field initialiser expression or block is not permitted. This includes any &quot;return&quot; expression, any &quot;next/last/redo&quot; outside of a loop, with a dynamically-calculated label expression, or with a label that it doesn't appear in. &quot;goto&quot; statements are also currently forbidden, though known-safe ones may be permitted in future.</p>
<p>Loop control expressions that are known at compiletime to affect a loop that they appear within are permitted.</p>

<pre>   field $x { foreach(@list) { next; } }       # this is fine
   field $x { LOOP: while(1) { last LOOP; } }  # this is fine too
</pre> <h3>has</h3>
<p><i>Since version 0.813</i> this keyword is no longer recognised.</p>
<p>It used to be an earlier version of what is now the &quot;field&quot; keyword.</p>

<pre>   has $var;
   has @var;
   has %var;
   has $var = EXPR;
   has $var { BLOCK }
</pre>
<p>Because of the one-shot immediate nature of these initialisation expressions (and a bunch of other reasons), the keyword was removed.</p>
<p>If you need to evaluate an expression exactly once during the class declaration and assign its now-constant value to every instace, store it in a regular &quot;my&quot; variable instead:</p>

<pre>   my $default_var = EXPR;
   field $var = $default_var;
</pre> <h3>method</h3>
<pre>   method NAME {
      ...
   }
   method NAME (SIGNATURE) {
      ...
   }
   method NAME :ATTRS... {
      ...
   }
   method NAME;
</pre>
<p>Declares a new named method. This behaves similarly to the &quot;sub&quot; keyword, except that within the body of the method all of the member fields are also accessible. In addition, the method body will have a lexical called $self which contains the invocant object directly; it will already have been shifted from the @_ array.</p>
<p>If the method has no body and is given simply as a name, this declares a <i>required</i> method for a role or abstract class. Such a method must be provided by any class that wishes to be non-abstract. It will be a compiletime error to apply the role to a class, or derive from an abstract class, that does not provide this.</p>
<p>The &quot;signatures&quot; feature is automatically enabled for method declarations. In this case the signature does not have to account for the invocant instance; that is handled directly.</p>

<pre>   method m ($one, $two) {
      say &quot;$self invokes method on one=$one two=$two&quot;;
   }
   ...
   $obj-&gt;m(1, 2);
</pre>
<p>A list of attributes may be supplied as for &quot;sub&quot;. The most useful of these is &quot;:lvalue&quot;, allowing easy creation of read-write accessors for fields (but see also the &quot;:reader&quot;, &quot;:writer&quot; and &quot;:mutator&quot; field attributes).</p>

<pre>   class Counter {
      field $count;
      method count :lvalue { $count }
   }
   my $c = Counter-&gt;new;
   $c-&gt;count++;
</pre>
<p>Every method automatically gets the &quot;:method&quot; attribute applied, which suppresses warnings about ambiguous calls resolved to core functions if the name of a method matches a core function.</p>
<p>The following additional attributes are recognised by &quot;Object::Pad&quot; directly:</p>
<p><i>:override</i></p>
<p><i>Since version 0.29.</i></p>
<p>Marks that this method expects to override another of the same name from a superclass. It is an error at compiletime if the superclass does not provide such a method.</p>
<p><i>:common</i></p>
<p><i>Since version 0.62.</i></p>
<p>Marks that this method is a class-common method, instead of a regular instance method. A class-common method may be invoked on class names instead of instances. Within the method body there is a lexical $class available, rather than $self. Because it is not associated with a particular object instance, a class-common method cannot see instance fields.</p> <h3>method (lexical)</h3>
<pre>   method $var { ... }
   method $var :ATTRS... (SIGNATURE) { ... }
</pre>
<p><i>Since version 0.59.</i></p>
<p>Declares a new lexical method. Lexical methods are not visible via the package namespace, but instead are stored directly in a lexical variable (with the same scoping rules as regular &quot;my&quot; variables). These can be invoked by subsequent method code in the same block by using &quot;$self-&gt;$var(...)&quot; method call syntax.</p>

<pre>   class WithPrivate {
      field $var;
      # Lexical methods can still see instance fields as normal
      method $inc_var { $var++; say &quot;Var was incremented&quot;; }
      method $dec_var { $var--; say &quot;Var was decremented&quot;; }
      method bump {
         $self-&gt;$inc_var;
         say &quot;In the middle&quot;;
         $self-&gt;$dec_var;
      }
   }
   my $obj = WithPrivate-&gt;new;
   $obj-&gt;bump;
   # Neither $inc_var nor $dec_var are visible here
</pre>
<p>This effectively provides the ability to define <b>private</b> methods, as they are inaccessible from outside the block that defines the class. In addition, there is no chance of a name collision because lexical variables in different scopes are independent, even if they share the same name. This is particularly useful in roles or abstract base classes, to create internal helper methods without letting those methods be visible to callers, or risking their names colliding with other named methods defined on the consuming class.</p> <h3>my method</h3>
<pre>   my method NAME { ... }
</pre>
<p><i>Since version 0.814</i> lexical method declarations are supported using the &quot;my&quot; keyword prefix. These become available as lexical functions, rather than being stored in the class package. As a result, they are not available by named method resolution, package &quot;-&gt;can&quot; lookup, or via the MOP. These are a convenient alternative to the syntax given above, where the method is stored anonymously via a lexical variable.</p>
<p>Since lexical methods are not visible to named method resolution, they must be invoked by function-call syntax, remembering to pass in the invocant as the first argument:</p>

<pre>   my method inner { ... }
   method outer {
      inner($self, @args);
   }
</pre> <h3>BUILD</h3>
<pre>   BUILD {
      ...
   }
   BUILD (SIGNATURE) {
      ...
   }
</pre>
<p><i>Since version 0.27.</i></p>
<p>Declares a builder phaser for this component class. A builder phaser may use subroutine signature syntax, as for methods, to assist in unpacking its arguments. A build phaser is not a subroutine and thus is not permitted to use subroutine attributes (for example &quot;:lvalue&quot;).</p>
<p>Note that a &quot;BUILD&quot; phaser is a named phaser block and not a method. Attempts to create a method named &quot;BUILD&quot; (i.e. with syntax &quot;method BUILD {...}&quot;) will fail with a compiletime error, to avoid this confusion.</p> <h3>ADJUST</h3>
<pre>   ADJUST {
      ...
   }
</pre>
<p><i>Since version 0.43.</i></p>
<p>Declares an adjust phaser for this component class. This block of code runs within the constructor, after any &quot;BUILD&quot; phasers and automatic field value assignment. It can make any final adjustments to the instance (such as initialising fields from calculated values).</p>
<p>An adjust phaser is not a subroutine and thus is not permitted to use subroutine attributes (except see below). Note that an &quot;ADJUST&quot; phaser is a named phaser block and not a method; it does not use the &quot;sub&quot; or &quot;method&quot; keyword. But, like with &quot;method&quot;, the member fields are accessible within the code body, as is the special $self lexical.</p>
<p>Currently, an &quot;ADJUST&quot; phaser receives a reference to the hash containing the current constructor arguments, as per &quot;ADJUSTPARAMS&quot; (see below). This was added in version 0.66 but will be removed again as it conflicts with the more flexible and generally nicer named-parameter &quot;ADJUST :params&quot; syntax (see below). Such uses should be considered deprecated. A warning will be printed to indicate this whenever an &quot;ADJUST&quot; phaser uses a signature. This warning can be quieted by using &quot;ADJUSTPARAMS&quot; instead. Additionally, a warning may be printed on code that attempts to access the params hashref via the @_ array.</p>
<p><i>Since version 0.801</i> in a future version of this module, &quot;ADJUST&quot; phasers may be implemented as true blocks and will not permit out-of-block control flow. At present, they are implemented as one full CV per block, but a warning is emitted if out-of-block control flow is attempted.</p>

<pre>   ADJUST {
      return;
   }
   Using return to leave an ADJUST phaser is discouraged and will be removed
   in a later version at FILE line LINE.
</pre>
<p><i>Since version 0.805</i> an experimental feature can be enabled that puts all the &quot;ADJUST&quot; phasers into a single CV, rather than creating one CV for every phaser. This is currently being tested for stability, and may become the default behaviour in a future version. For now it must be requested specially:</p>

<pre>   use Object::Pad ':experimental(composed_adjust)';
</pre> <h3>ADJUST :params</h3>
<pre>   ADJUST :params ( :$var1, :$var2, ... ) {
      ...
   }
   ADJUST :params ( :$var1, :$var2, ..., %varN ) {
      ...
   }
</pre>
<p><i>Since version 0.70; non-experimental since version 0.805.</i></p>
<p>An &quot;ADJUST&quot; phaser can marked with a &quot;:params&quot; attribute, meaning that it consumes additional constructor parameters by assigning them into lexical variables.</p>
<p>Before the phaser itself, a list of lexical variables are introduced, inside parentheses. The name of each one is preceded by a colon, and consumes a constructor parameter of the same name. These parameters are considered &quot;consumed&quot; for the purposes of a :strict(params) check.</p>
<p>A named parameter may be provided with default expression, which is evaluated if no matching named argument is provided to the constructor. As with fields, if a named parameter has no defaulting expression it becomes a required argument to the constructor; an exception is thrown by the constructor if it absent.</p>
<p>For example,</p>

<pre>   ADJUST :params ( :$x, :$y = &quot;default&quot;, :$z ) { ... }
</pre>
<p>Note here that &quot;x&quot; and &quot;z&quot; are required parameters for the constructor of a class containing this phaser, but &quot;y&quot; is an optional parameter whose value will be filled in by the expression if not provided. Because these parameters are named and not positional, there is no ordering constraint; required and optional parameters can be freely mixed.</p>
<p>Optional parameters can also use the &quot;//=&quot; and &quot;||=&quot; operators to provide a default expression. In these cases, the default will be applied if the caller did not provide the named argument at all, or if the provided value was not defined (for &quot;//=&quot;) or not true (for &quot;||=&quot;).</p>

<pre>   ADJUST :params ( :$name //= &quot;unnamed&quot; ) { ... }
</pre>
<p>Like with subroutine signature parameters, every declared named parameter is visible to the defaulting expression of all the later ones. This permits values to be calculated based on other ones. For example,</p>

<pre>   ADJUST :params ( :$thing = undef, :$things = [ $thing ] ) {
      # Here, @$things is a list of values
   }
</pre>
<p>This permits the caller to pass a list of values via an array reference in the &quot;things&quot; parameter, or a single value in &quot;thing&quot;.</p>
<p>The final element may be a regular hash variable. This requests that all remaining named parameters are made available inside it. The code in the phaser should &quot;delete&quot; from this hash any parameters it wishes to consume, as with the earlier case above.</p>
<p>It is <i>unspecified</i> whether named fields or parameters for subclasses yet to be processed are visible to hashes of earlier superclasses. In the current implementation they are, but code should not rely on this fact.</p>
<p>Note also that there must be a space between the &quot;:params&quot; attribute and the parentheses holding the named parameters. If this space is not present, perl will parse the parentheses as if they are the value to the :params() attribute, and this will fail to parse as intended. As with other attributes and subroutine signatures, this whitespace <b>is</b> significant.</p>
<p>(This notation is borrowed from a plan to add named parameter support to perl's subroutine signature syntax).</p> <h3>ADJUSTPARAMS</h3>
<p><i>Since version 0.51.</i></p>

<pre>   ADJUSTPARAMS ( $params ) {    # on perl 5.26 onwards
      ...
   }
   ADJUST {
      my $params = shift;
      ...
   }
</pre>
<p>A variant of an &quot;ADJUST&quot; phaser that receives a reference to the hash containing the current constructor parameters. This hash will not contain any constructor parameters already consumed by &quot;:param&quot; declarations on any fields, but only the leftovers once those are processed.</p>
<p>The code in the phaser should &quot;delete&quot; from this hash any parameters it wishes to consume. Once all the &quot;ADJUST&quot; phasers have run, any remaining keys in the hash will be considered errors, subject to the &quot;:strict(params)&quot; check.</p> <h3>APPLY</h3>
<p><i>Experimental. Since version 0.815.</i></p>

<pre>   APPLY ( $class_mop ) {        # on perl 5.26 onwards
      ...
   }
   APPLY {
      my $class_mop = shift;
      ...
   }
</pre>
<p>Only valid within a &quot;role&quot; definition. Declares a block of code that will be run at compile-time whenever the role is applied to a class. Each time it is applied to a new class, the code will be invoked. It receives as an argument a Object::Pad::MOP::Class instance representing the class to which the role is currently being applied.</p>
<p>The eventual intent is that the presence of any of these phaser blocks will <i>replace</i> the current implicit behaviour of applying a role, though currently they run in addition to it. This is part of an ongoing experiment whose details will change over time.</p> <h3>__CLASS__</h3>
<pre>   my $classname = __CLASS__;
</pre>
<p><i>Since version 0.72.</i></p>
<p>Only valid within the body (or signature) of a &quot;method&quot;, an &quot;ADJUST&quot; phaser, or the initialising expression of a &quot;field&quot;. Yields the class name of the instance that the method, block or expression is invoked on.</p>
<p>This is similar to the core perl &quot;__PACKAGE__&quot; constant, except that it cares about the dynamic class of the actual instance, not the static class the code belongs to. When invoked by a subclass instance that inherited code from its superclass it yields the name of the class of the instance regardless of which class defined the code.</p>
<p>For example,</p>

<pre>   class BaseClass {
      ADJUST { say &quot;Constructing an instance of &quot; . __CLASS__; }
   }
   class DerivedClass :isa(BaseClass) { }
   my $obj = DerivedClass-&gt;new;
</pre>
<p>Will produce the following output</p>

<pre>   Constructing an instance of DerivedClass
</pre>
<p>This is particularly useful in field initialisers for invoking (constant) methods on the invoking class to provide default values for fields. This way a subclass could provide a different value.</p>

<pre>   class Timer {
      use constant DEFAULT_DURATION =&gt; 60;
      field $duration = __CLASS__-&gt;DEFAULT_DURATION;
   }
   class ThreeMinuteTimer :isa(Timer) {
      use constant DEFAULT_DURATION =&gt; 3 * 60;
   }
</pre> <h3>requires</h3>
<pre>   requires NAME;
</pre>
<p>Declares that this role requires a method of the given name from any class that implements it. It is an error at compiletime if the implementing class does not provide such a method.</p>
<p>This form of declaring a required method is now vaguely discouraged, in favour of the bodyless &quot;method&quot; form described above.</p> <h2>CREPT FEATURES</h2>
<p>While not strictly part of being an object system, this module has nevertheless gained a number of behaviours by feature creep, as they have been found useful.</p> <h3>Implied Pragmata</h3>
<p>In order to encourage users to write clean, modern code, the body of the &quot;class&quot; block <b>might</b> act as if the following pragmata are in effect:</p>

<pre>   use strict;
   use warnings;
   no indirect ':fatal';  # or  no feature 'indirect' on perl 5.32 onwards
   use feature 'signatures';
</pre>
<p>This behaviour was designed early around the original &quot;line-0&quot; version of the Perl 7 plan, which has subsequently been found to be a bad design and abandoned. That leaves this module in an unfortunate situation, because its behaviour here does not match the plans for core perl; where the recently-added &quot;class&quot; keyword does none of this, although the &quot;method&quot; keyword always behaves as if signatures were enabled anyway.</p>
<p>If you import this module with a module version number of <i>0.821</i> or higher, this behaviour will not happen. This will be the default behaviour in future versions, and matches how the core perl feature works. (Though &quot;method&quot; will still always parse as if the &quot;signatures&quot; feature is enabled.) In particular, this no longer applies a catch-all &quot;use warnings&quot;, meaning that any prior declarations of &quot;use experimental&quot; or &quot;no warnings 'experimental::...'&quot; will not be overridden.</p>
<p>However, in order to not upset older code that may have relied on these pragmata being present, module imports without such a version number will still enable them. This ensures that code not yet updated for the version <i>0.821</i> semantics is not affected.</p>
<p>In addition, if you import this module with a module version number of <i>0.800</i> or higher (but less than <i>0.821</i>) it will emit a warning if you forget to enable &quot;strict&quot; and &quot;warnings&quot; before using the &quot;class&quot; or &quot;role&quot; keywords:</p>

<pre>   use Object::Pad 0.800;
   class X { ... }
</pre>

<pre>   class keyword enabled 'use strict' but this will be removed in a later version at FILE line 3.
   class keyword enabled 'use warnings' but this will be removed in a later version at FILE line 3.
</pre>
<p>For newly-written code in a modern style, remember that a handy way to enable the &quot;strict&quot; and &quot;warnings&quot; pragmata for the entire file at once is to use the &quot;use VERSION&quot; syntax at the top of the file. A requested version of <i>v5.36</i> or later will already perform all of the pragmata listed above.</p>

<pre>   use v5.36;
</pre> <h3>Yield True</h3>
<p><b>The following behaviour is likely to be removed in a later version of this</b> <b>module.</b></p>
<p>A &quot;class&quot; statement or block will yield a true boolean value. This means that it can be used directly inside a <i>.pm</i> file, avoiding the need to explicitly yield a true value from the end of it.</p>
<p>As with the implied pragmata above, this behaviour has also been found to be a bad design and will likely be removed soon. For now it is suggested not to rely on it and instead either use the new &quot;module_true&quot; feature already part of the &quot;use v5.38&quot; pragma, or on older perls simply remember to put an explicit true value at the end of the file.</p> <h2>SUBCLASSING CLASSIC PERL CLASSES</h2>
<p>There are a number of details specific to the case of deriving an &quot;Object::Pad&quot; class from an existing classic Perl class that is not implemented using &quot;Object::Pad&quot;.</p> <h3>Storage of Instance Data</h3>
<p>Instances will pick either the :repr(HASH) or :repr(magic) storage type.</p> <h3>Object State During Methods Invoked By Superclass Constructor</h3>
<p>It is common in classic Perl OO style to invoke methods on $self during the constructor. This is supported here since &quot;Object::Pad&quot; version 0.19. Note however that any methods invoked by the superclass constructor may not see the object in a fully consistent state. (This fact is not specific to using &quot;Object::Pad&quot; and would happen in classic Perl OO as well). The field initialisers will have been invoked but the &quot;BUILD&quot; and &quot;ADJUST&quot; phasers will not.</p>
<p>For example; in the following</p>

<pre>   package ClassicPerlBaseClass {
      sub new {
         my $self = bless {}, shift;
         say &quot;Value seen by superconstructor is &quot;, $self-&gt;get_value;
         return $self;
      }
      sub get_value { return &quot;A&quot; }
   }
   class DerivedClass :isa(ClassicPerlBaseClass) {
      field $_value = &quot;B&quot;;
      ADJUST {
         $_value = &quot;C&quot;;
      }
      method get_value { return $_value }
   }
   my $obj = DerivedClass-&gt;new;
   say &quot;Value seen by user is &quot;, $obj-&gt;get_value;
</pre>
<p>Until the &quot;ClassicPerlBaseClass::new&quot; superconstructor has returned the &quot;ADJUST&quot; phaser will not have been invoked. The $_value field will still exist, but its value will be &quot;B&quot; during the superconstructor. After the superconstructor, the &quot;BUILD&quot; and &quot;ADJUST&quot; phasers are invoked before the completed object is returned to the user. The result will therefore be:</p>

<pre>   Value seen by superconstructor is B
   Value seen by user is C
</pre> <h2>STYLE SUGGESTIONS</h2>
<p>While in no way required, the following suggestions of code style should be noted in order to establish a set of best practices, and encourage consistency of code which uses this module.</p> <h3>$VERSION declaration</h3>
<p>While it would be nice for CPAN and other toolchain modules to parse the embedded version declarations in &quot;class&quot; statements, the current state at time of writing (June 2020) is that none of them actually do. As such, it will still be necessary to make a once-per-file $VERSION declaration in syntax those modules can parse.</p>
<p>Further note that these modules will also not parse the &quot;class&quot; declaration, so you will have to duplicate this with a &quot;package&quot; declaration as well as a &quot;class&quot; keyword. This does involve repeating the package name, so is slightly undesirable.</p>
<p>It is hoped that eventually upstream toolchain modules will be adapted to accept the &quot;class&quot; syntax as being sufficient to declare a package and set its version.</p>
<p>See also</p>
<dl> 
<dt>•</dt> 
<dd>&lt;https://github.com/Perl-Toolchain-Gang/Module-Metadata/issues/33&gt;</dd>
</dl> <h3>File Layout</h3>
<p>Begin the file with a &quot;use Object::Pad&quot; line; ideally including a minimum-required version. This should be followed by the toplevel &quot;package&quot; and &quot;class&quot; declarations for the file. As it is at toplevel there is no need to use the block notation; it can be a unit class.</p>
<p>There is no need to &quot;use strict&quot; or apply other usual pragmata; these will be implied by the &quot;class&quot; keyword.</p>

<pre>   use Object::Pad 0.16;
   package My::Classname 1.23;
   class My::Classname;
   # other use statements
   # field, methods, etc.. can go here
</pre> <h3>Field Names</h3>
<p>Field names should follow similar rules to regular lexical variables in code - lowercase, name components separated by underscores. For tiny examples such as &quot;dumb record&quot; structures this may be sufficient.</p>

<pre>   class Tag {
      field $name  :mutator;
      field $value :mutator;
   }
</pre>
<p>In larger examples with lots of non-trivial method bodies, it can get confusing to remember where the field variables come from (because we no longer have the &quot;$self-&gt;{ ... }&quot; visual clue). In these cases it is suggested to prefix the field names with a leading underscore, to make them more visually distinct.</p>

<pre>   class Spudger {
      field $_grapefruit;
      ...
      method mangle {
         $_grapefruit-&gt;peel; # The leading underscore reminds us this is a field
      }
   }
</pre> <h2>WITH OTHER MODULES</h2> <h3>Syntax::Keyword::Dynamically</h3>
<p>A cross-module integration test asserts that &quot;dynamically&quot; works correctly on object instance fields:</p>

<pre>   use Object::Pad;
   use Syntax::Keyword::Dynamically;
   class Container {
      field $value = 1;
      method example {
         dynamically $value = 2;
         ,..
         # value is restored to 1 on return from this method
      }
   }
</pre> <h3>Future::AsyncAwait</h3>
<p>As of Future::AsyncAwait version 0.38 and Object::Pad version 0.15, both modules now use XS::Parse::Sublike to parse blocks of code. Because of this the two modules can operate together and allow class methods to be written as async subs which await expressions:</p>

<pre>   use Future::AsyncAwait;
   use Object::Pad;
   class Example
   {
      async method perform ($block)
      {
         say &quot;$self is performing code&quot;;
         await $block-&gt;();
         say &quot;code finished&quot;;
      }
   }
</pre>
<p>These three modules combine; there is additionally a cross-module test to ensure that object instance fields can be &quot;dynamically&quot; set during a suspended &quot;async method&quot;.</p> <h3>Devel::MAT</h3>
<p>When using Devel::MAT to help analyse or debug memory issues with programs that use &quot;Object::Pad&quot;, you will likely want to additionally install the module Devel::MAT::Tool::Object::Pad. This will provide new commands and extend existing ones to better assist with analysing details related to &quot;Object::Pad&quot; classes and instances of them.</p>

<pre>   pmat&gt; fields 0x55d7c173d4b8
   The field AV ARRAY(3)=NativeClass at 0x55d7c173d4b8
   Ix Field   Value
   0  $sfield SCALAR(UV) at 0x55d7c173d938 = 123
   ...
   pmat&gt; identify 0x55d7c17606d8
   REF() at 0x55d7c17606d8 is:
   └─the %hfield field of ARRAY(3)=NativeClass at 0x55d7c173d4b8, which is:
   ...
</pre> <h2>DESIGN TODOs</h2>
<p>The following points are details about the design of pad field-based object systems in general:</p>
<ul> <li>Is multiple inheritance actually required, if role composition is implemented including giving roles the ability to use private fields?</li> <li>Consider the visibility of superclass fields to subclasses. Do subclasses even need to be able to see their superclass's fields, or are accessor methods always appropriate? <p>Concrete example: The &quot;$self-&gt;{split_at}&quot; access that Tickit::Widget::HSplit makes of its parent class Tickit::Widget::LinearSplit.</p> </li>
</ul> <h2>IMPLEMENTATION TODOs</h2>
<p>These points are more about this particular module's implementation:</p>
<ul> <li>Consider multiple inheritance of subclassing, if that is still considered useful after adding roles.</li> <li>Work out why &quot;no indirect&quot; doesn't appear to work properly before perl 5.20.</li> <li>Work out why we don't get a &quot;Subroutine new redefined at ...&quot; warning if we  <pre>  sub new { ... }
    </pre> </li> <li>The &quot;local&quot; modifier does not work on field variables, because they appear to be regular lexicals to the parser at that point. A workaround is to use Syntax::Keyword::Dynamically instead:  <pre>   use Syntax::Keyword::Dynamically;
   field $loglevel;
   method quietly {
      dynamically $loglevel = LOG_ERROR;
      ...
   }
    </pre> </li>
</ul> <h2>FEEDBACK</h2>
<p>The following resources are useful forms of providing feedback, especially in the form of reports of what you find good or bad about the module, requests for new features, questions on best practice, etc...</p>
<ul> <li>The RT queue at &lt;https://rt.cpan.org/Dist/Display.html?Name=Object-Pad&gt;.</li> <li>The &quot;#cor&quot; IRC channel on &quot;irc.perl.org&quot;.</li>
</ul> <h2>SPONSORS</h2>
<p>With thanks to the following sponsors, who have helped me be able to spend time working on this module and other perl features.</p>
<ul> <li>Oetiker+Partner AG &lt;https://www.oetiker.ch/en/&gt;</li> <li>Deriv &lt;http://deriv.com&gt;</li> <li>Perl-Verein Schweiz &lt;https://www.perl-workshop.ch/&gt;</li>
</ul>
<p>Additional details may be found at &lt;https://github.com/Ovid/Cor/wiki/Sponsors&gt;.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
