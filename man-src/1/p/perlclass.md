---
title: "perlclass(1)"
name: "perlclass"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlclass/"
description: "perlclass – Perl class syntax reference"
---

<p>perlclass – Perl class syntax reference</p> <h2>SYNOPSIS</h2>
<pre><code>    use v5.38;
    use feature 'class';
    class My::Example 1.234 {
        field $x;
        ADJUST {
            $x = "Hello, world";
        }
        method print_message {
            say $x;
        }
    }
    My::Example-&gt;new-&gt;print_message;</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the syntax of Perl's &quot;class&quot; feature, which provides native keywords for object-oriented programming.</p> <h3>History</h3>
<p>Since Perl 5, support for objects revolved around the concept of <i>blessing</i> references with a package name (see &quot;bless REF,CLASSNAME&quot; in perlfunc). Such a reference could then be used to call subroutines from the package it was blessed with (or any of its parents). This system, while bare-bones, was flexible enough to allow creation of multiple more advanced, community-driven systems for object orientation. For more information, see perlmod and perlobj.</p>
<p>The &quot;class&quot; feature is a core implementation of a class syntax that is similar to what one would find in other programming languages. It is not a wrapper around &quot;bless&quot;, but a completely new system built right into the perl interpreter.</p> <h2>KEYWORDS</h2>
<p>Enabling the &quot;class&quot; feature allows the usage of the following new keywords in the current lexical scope:</p> <h3>class</h3>
<pre>    class NAME BLOCK
    class NAME VERSION BLOCK
    class NAME VERSION : ATTRIBUTES... BLOCK
    class NAME;
    class NAME VERSION;
    class NAME VERSION : ATTRIBUTES...;
</pre>
<p>The &quot;class&quot; keyword declares a new package (see &quot;Packages&quot; in perlmod) that is intended to be a class. All other keywords from the &quot;class&quot; feature should be used within the scope of this declaration.</p>

<pre>    class WithVersion 1.000 {
        # class definition goes here
    }
</pre>
<p>Classes can be declared in either block or statement syntax. If a block is used, the body of the block contains the implementation of the class. If the statement form is used, the remainder of the current scope or file is used up until the next &quot;class&quot; or &quot;package&quot; statement.</p>
<p>A &quot;class&quot; declaration can optionally have a version number, similar to the &quot;package&quot; keyword. It can also optionally have attributes. If both are specified, the version number must come first, before the attributes.</p>
<p>&quot;class&quot; and &quot;package&quot; declarations are similar, but classes automatically get a constructor named &quot;new&quot; - you don't have to (and should not) write one. Additionally, in the class BLOCK you are allowed to declare fields and methods.</p> <h3>field</h3>
<pre>    field VARIABLE_NAME;
    field VARIABLE_NAME = EXPR;
    field VARIABLE_NAME : ATTRIBUTES;
    field VARIABLE_NAME : ATTRIBUTES = EXPR;
</pre>
<p>Fields are variables that are visible in the scope of the class - more specifically within &quot;method&quot; and ADJUST blocks. Each class instance gets its own storage of fields, independent of other instances.</p>
<p>A field behaves like a normal lexically scoped variable. It has a sigil and is private to the class (though creation of an accessor method will make it accessible from the outside). The main difference is that different instances access different values in the same scope.</p>

<pre>    class WithFields {
        field $scalar = 42;
        field @array  = qw(this is just an array);
        field %hash   = (species =&gt; 'Martian', planet =&gt; 'Mars');
    }
</pre>
<p>Fields may optionally have initializing expressions. If present, the expression will be evaluated within the constructor of each object instance. During each evaluation, the expression can use the value of any previously-set field, as well as any other variables in scope.</p>

<pre>    class WithACounter {
        my $next_count = 1;
        field $count = $next_count++;
    }
</pre>
<p>When combined with the &quot;:param&quot; field attribute, the defaulting expression can use any of the &quot;=&quot;, &quot;//=&quot; or &quot;||=&quot; operators. Expressions using &quot;=&quot; will apply whenever the caller did not pass the corresponding parameter to the constructor at all. Expressions using &quot;//=&quot; will also apply if the caller did pass the parameter but the value was undefined, and expressions using &quot;||=&quot; will apply if the value was false.</p>
<p>During a field initializing expression, the instance is not yet constructed and so the $self lexical is not available. However, the special &quot;__CLASS__&quot; token may be used to obtain the name of the class being constructed, for example in order to invoke class methods on it to help in constructing values for fields.</p>

<pre>    class WithCustomField {
        use constant DEFAULT_X =&gt; 10;
        field $x = __CLASS__-&gt;DEFAULT_X;
    }
</pre>
<p>This allows subclasses to override the method with different behaviour.</p>

<pre>    class DifferentCustomField :isa(WithCustomField) {
        sub DEFAULT_X { rand &gt; 0.5 ? 20 : 30 }
    }
</pre>
<p>When an instance of &quot;DifferentCustomField&quot; is constructed, the &quot;__CLASS__&quot; expression in the base will yield the correct class name, and so invoke this overridden method instead.</p> <h3>method</h3>
<pre>    method METHOD_NAME SIGNATURE BLOCK
    method METHOD_NAME BLOCK
    method SIGNATURE BLOCK
    method BLOCK
</pre>
<p>Methods are subroutines intended to be called in the context of class objects.</p>
<p>A variable named $self populated with the current object instance will automatically be created in the lexical scope of &quot;method&quot;.</p>
<p>Methods always act as if &quot;use feature 'signatures'&quot; is in effect, but $self will not appear in the arguments list as far as the signature is concerned.</p>

<pre>    class WithMethods {
        field $greetings;
        ADJUST {
            $greetings = &quot;Hello&quot;;
        }
        method greet($name = &quot;someone&quot;) {
            say &quot;$greetings, $name&quot;;
        }
    }
</pre>
<p>Just like regular subroutines, methods <i>can</i> be anonymous:</p>

<pre>    class AnonMethodFactory {
        method get_anon_method {
            return method {
                return 'this is an anonymous method';
            };
        }
    }
</pre>
<p>Methods can also be declared as lexical subroutines, using the &quot;my&quot; prefix. This creates a subroutine that is lexically visible within the current scope, but does not appear in the symbol table. The effect is that of a <i>private</i> method; one that can be called from within the class's own code, but not from outside.</p>
<p>To invoke these lexical subroutines as methods, it is best to use the &quot;-&gt;&amp;&quot; operator. This bypasses method lookup by name, and directly invokes a lexical subroutine as if it was a method.</p>

<pre>    class LexicalMethod {
        my method abc ($x, $y) {
            say &quot;Internal method abc invoked with x=$x y=$y&quot;;
        }
        method xyz {
            $self-&gt;&amp;abc(&quot;x&quot;, &quot;y&quot;);
        }
    }
    # The `abc` method is not visible from here
</pre> <h2>ATTRIBUTES</h2>
<p>Specific aspects of the keywords mentioned above are managed using <i>attributes</i>. Attributes all start with a colon, and one or more of them can be appended after the item's name, separated by a space.</p> <h3>Class attributes</h3>
<p><i>:isa</i></p>
<p>Classes may inherit from <b>one</b> superclass, by using the &quot;:isa&quot; class attribute.</p>

<pre>    class Example::Base { ... }
    class Example::Subclass :isa(Example::Base) { ... }
</pre>
<p>Inherited methods are visible and may be invoked. Fields are always lexical and therefore not visible by inheritance.</p>
<p>The &quot;:isa&quot; attribute may request a minimum version of the base class. As with &quot;use MODULE VERSION&quot;, if the actual version of the base class is too low, compilation will fail.</p>

<pre>    class Example::Subclass :isa(Example::Base 2.345) { ... }
</pre>
<p>The &quot;:isa&quot; attribute will attempt to &quot;require&quot; the named module if it is not already loaded.</p> <h3>Field attributes</h3>
<p><i>:param</i></p>
<p>A scalar field with a &quot;:param&quot; attribute will take its value from a named parameter passed to the constructor. By default the parameter will have the same name as the field (minus its leading &quot;$&quot; sigil), but a different name can be specified in the attribute.</p>

<pre>    field $x :param;
    field $y :param(the_y_value);
</pre>
<p>If there is no defaulting expression, then the parameter is required by the constructor; the caller must pass it or an exception is thrown. With a defaulting expression this becomes optional.</p>
<p><i>:reader</i></p>
<p>A field with a &quot;:reader&quot; attribute will generate a reader accessor method automatically. The generated method will have an empty (i.e. zero-argument) signature, and its body will simply return the value of the field variable.</p>

<pre>    field $s :reader;
    # Equivalent to
    field $s;
    method s () { return $s; }
</pre>
<p>By default the accessor method will have the same name as the field (minus the leading sigil), but a different name can be specified in the attribute's value.</p>

<pre>    field $x :reader(get_x);
    # Generates a method
    method get_x () { return $x; }
</pre>
<p>Reader methods can be applied to non-scalar fields. When invoked in list context, they yield the contents of the field; in scalar context they yield the count of elements, as if the field variable had been placed in scalar context.</p>

<pre>    field @users :reader;
    ...
    scalar $instance-&gt;users;
</pre>
<p><i>:writer</i></p>
<p>A field with a &quot;:writer&quot; attribute will generate a writer accessor method automatically. The generated method will have a signature that consumes exactly one argument, and its body will assign that scalar argument to the field and return the invocant object itself.</p>

<pre>    field $s :writer;
    # Equivalent to
    field $s;
    method set_s($new) { $s = $new; return $self; }
</pre>
<p>By default the accessor method will have the name of the field minus the leading sigil with the string &quot;set_&quot; prefixed to it, but a different name can be specified in the attribute's value.</p>

<pre>    field $x :writer(write_x);
    # Generates a method
    method write_x ($new) { ... }
</pre>
<p>Currently, writer accessors can only be applied to scalar fields. Attempts to apply this attribute to a non-scalar field will result in a fatal exception at compile-time. This may be relaxed in a future version to allow writers on array or hash fields. For now, these will have to be created manually.</p> <h3>Method attributes</h3>
<p>None yet.</p> <h2>OBJECT LIFECYCLE</h2> <h3>Construction</h3>
<p>Each object begins its life with a constructor call. The constructor is always named &quot;new&quot; and is invoked like a method call on the class name:</p>

<pre>    my $object = My::Class-&gt;new(%arguments);
</pre>
<p>During object construction, class fields are looked up in the %arguments hash and populated where possible.</p> <h3>Adjustment</h3>
<p>Object adjustment is a way to run arbitrary user-defined code during object construction. This is done by placing code in &quot;ADJUST&quot; blocks. Every time an object is constructed, its &quot;ADJUST&quot; blocks are executed (in the order in which they are declared).</p>

<pre>    class WellAdjusted {
        field $x :param;
        ADJUST {
            say &quot;Hello!&quot;;
        }
        ADJUST {
            say &quot;x = $x&quot;;
        }
    }
    my $object = WellAdjusted-&gt;new(x =&gt; 42);
    # Output:
    #   Hello!
    #   x = 42
</pre>
<p>&quot;ADJUST&quot; blocks are syntactically similar to &quot;BEGIN&quot; or &quot;INIT&quot; blocks, which only run once. However, &quot;ADJUST&quot; blocks, like methods, have access to $self (a lexical variable holding the object being constructed) as well as all object fields created up to that point.</p> <h3>Lifetime</h3>
<p>After the construction phase, the object is ready to be used.</p>
<p>Using &quot;blessed&quot; (&quot;Scalar::Util::blessed&quot; or &quot;builtin::blessed&quot;) on the object will return the name of the class, while &quot;reftype&quot; (&quot;Scalar::Util::reftype&quot; or &quot;builtin::reftype&quot;) will return the string 'OBJECT'.</p> <h3>Destruction</h3>
<p>An object is destroyed when the last reference to it goes away, just as with other data structures in Perl.</p> <h2>TODO</h2>
<p>This feature is still experimental and very incomplete. The following list gives an overview of features still to be added or changed:</p>
<ul> <li>Roles <p>Some syntax for declaring a role (likely a &quot;role&quot; keyword), and for consuming a role into a class (likely a :does() attribute).</p> </li> <li>Parameters to ADJUST blocks <p>Some syntax for declaring that an &quot;ADJUST&quot; block can consume named parameters, which become part of the class constructor's API. This might be inspired by a similar plan to add named arguments to subroutine signatures.</p>  <pre>    class X {
        ADJUST (:$alpha, :$beta = 123) {
           ...
        }
    }
    my $obj = X-&gt;new(alpha =&gt; 456);
    </pre> </li> <li>ADJUST blocks as true blocks <p>Currently, every ADJUST block is wrapped in its own CV (subroutine) that gets invoked with the full ENTERSUB overhead. It should be possible to use the same mechanism that makes all field initializer expressions appear within the same CV on ADJUST blocks as well, merging them all into a single CV per class. This will make it faster to invoke if a class has more than one of them.</p> </li> <li>More accessor generator attributes <p>Attributes to request that other kinds of accessor methods be generated for fields. Likely &quot;:writer&quot;.</p>  <pre>    class X {
        field $name :writer;
    }
    </pre> <p>Equivalent to</p>  <pre>    class X {
        field $name;
        method set_name ($new) { $name = $new; return $self; }
    }
    </pre> </li> <li>Metaprogramming <p>An extension of the metaprogramming API (currently proposed by PPC0022 &lt;https://github.com/Perl/PPCs/pull/25&gt;) which adds knowledge of classes, methods, fields, ADJUST blocks, and other such class-related details.</p> </li> <li>Extension Customisation <p>Ways in which out-of-core modules can interact with the class system, including an ability for them to provide new class or field attributes.</p> </li>
</ul> <h2>KNOWN BUGS</h2>
<p>The following bugs have been found in the experimental &quot;class&quot; feature:</p>
<ul> <li>Since Perl v5.38, inheriting from a parent class which is declared in the same file and which hadn't already been sealed can cause a segmentation fault. [GH #20890 &lt;https://github.com/Perl/perl5/issues/20890&gt;]</li> <li>Since Perl v5.38 and with the experimental &quot;refaliasing&quot; feature, trying to replace a field variable causes a segmentation fault. [GH #20947 &lt;https://github.com/Perl/perl5/issues/20947&gt;]</li> <li>Since Perl v5.38, it's possible to craft a class with leaky encapsulation, which can cause a segmentation fault. [GH #20956 &lt;https://github.com/Perl/perl5/issues/20956&gt;]</li> <li>In Perl v5.38, inheriting from a class would not always attempt to load the parent class (fixed in Perl v5.40). [GH #21332 &lt;https://github.com/Perl/perl5/issues/21332&gt;]</li>
</ul> <h2>AUTHORS</h2>
<p>Paul Evans</p>
<p>Bartosz Jarzyna</p>
