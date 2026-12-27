---
title: "UNIVERSAL(3)"
name: "universal"
section: "3"
letter: "u"
url: "/docs/linux/man/3-universal/"
description: "UNIVERSAL – base class for ALL classes (blessed references)"
---

<p>UNIVERSAL – base class for ALL classes (blessed references)</p> <h2>SYNOPSIS</h2>
<pre><code>    my $obj_is_io    = $fd-&gt;isa("IO::Handle");
    my $cls_is_io    = Class-&gt;isa("IO::Handle");
    my $obj_does_log = $obj-&gt;DOES("Logger");
    my $cls_does_log = Class-&gt;DOES("Logger");
    my $obj_sub      = $obj-&gt;can("print");
    my $cls_sub      = Class-&gt;can("print");
    my $eval_sub     = eval { $ref-&gt;can("fandango") };
    my $ver          = $obj-&gt;VERSION;
    # but never do this!
    my $is_io        = UNIVERSAL::isa($fd, "IO::Handle");
    my $sub          = UNIVERSAL::can($obj, "print");</code></pre><h2>DESCRIPTION</h2>
<p>&quot;UNIVERSAL&quot; is the base class from which all blessed references inherit. See perlobj.</p>
<p>&quot;UNIVERSAL&quot; provides the following methods:</p>
<dl> 
<dt>&quot;$obj-&gt;isa( TYPE )&quot;</dt> 
 
<dt>&quot;CLASS-&gt;isa( TYPE )&quot;</dt> 
 
<dt>&quot;eval { VAL-&gt;isa( TYPE ) }&quot;</dt> 
<dd>Where</dd>
</dl> <dl> 
<dt>&quot;TYPE&quot;</dt> 
<dd>is a package name</dd> 
<dt>$obj</dt> 
<dd>is a blessed reference or a package name</dd> 
<dt>&quot;CLASS&quot;</dt> 
<dd>is a package name</dd> 
<dt>&quot;VAL&quot;</dt> 
<dd>is any of the above or an unblessed reference</dd>
</dl> <p>When used as an instance or class method (&quot;$obj-&gt;isa( TYPE )&quot;), &quot;isa&quot; returns <i>true</i> if $obj is blessed into package &quot;TYPE&quot; or inherits from package &quot;TYPE&quot;.</p>
<p>When used as a class method (&quot;CLASS-&gt;isa( TYPE )&quot;, sometimes referred to as a static method), &quot;isa&quot; returns <i>true</i> if &quot;CLASS&quot; inherits from (or is itself) the name of the package &quot;TYPE&quot; or inherits from package &quot;TYPE&quot;.</p>
<p>If you're not sure what you have (the &quot;VAL&quot; case), wrap the method call in an &quot;eval&quot; block to catch the exception if &quot;VAL&quot; is undefined or an unblessed reference. The &quot;isa&quot; operator is an alternative that simply returns false in this case, so the &quot;eval&quot; is not needed.</p>
<p>If you want to be sure that you're calling &quot;isa&quot; on an instance, not a class, check the invocant with &quot;blessed&quot; from Scalar::Util first:</p>

<pre>  use Scalar::Util 'blessed';
  if ( blessed( $obj ) &amp;&amp; $obj-&gt;isa(&quot;Some::Class&quot;) ) {
      ...
  }
</pre> <dl> 
<dt>&quot;$obj-&gt;DOES( ROLE )&quot;</dt> 
 
<dt>&quot;CLASS-&gt;DOES( ROLE )&quot;</dt> 
<dd>&quot;DOES&quot; checks if the object or class performs the role &quot;ROLE&quot;. A role is a named group of specific behavior (often methods of particular names and signatures), similar to a class, but not necessarily a complete class by itself. For example, logging or serialization may be roles. <p>&quot;DOES&quot; and &quot;isa&quot; are similar, in that if either is true, you know that the object or class on which you call the method can perform specific behavior. However, &quot;DOES&quot; is different from &quot;isa&quot; in that it does not care <i>how</i> the invocand performs the operations, merely that it does. (&quot;isa&quot; of course mandates an inheritance relationship. Other relationships include aggregation, delegation, and mocking.)</p> <p>By default, classes in Perl only perform the &quot;UNIVERSAL&quot; role, as well as the role of all classes in their inheritance. In other words, by default &quot;DOES&quot; responds identically to &quot;isa&quot;.</p> <p>There is a relationship between roles and classes, as each class implies the existence of a role of the same name. There is also a relationship between inheritance and roles, in that a subclass that inherits from an ancestor class implicitly performs any roles its parent performs. Thus you can use &quot;DOES&quot; in place of &quot;isa&quot; safely, as it will return true in all places where &quot;isa&quot; will return true (provided that any overridden &quot;DOES&quot; <i>and</i> &quot;isa&quot; methods behave appropriately).</p> </dd> 
<dt>&quot;$obj-&gt;can( METHOD )&quot;</dt> 
 
<dt>&quot;CLASS-&gt;can( METHOD )&quot;</dt> 
 
<dt>&quot;eval { VAL-&gt;can( METHOD ) }&quot;</dt> 
<dd>&quot;can&quot; checks if the object or class has a method called &quot;METHOD&quot;. If it does, then it returns a reference to the sub. If it does not, then it returns <i>undef</i>. This includes methods inherited or imported by $obj, &quot;CLASS&quot;, or &quot;VAL&quot;. <p>&quot;can&quot; cannot know whether an object will be able to provide a method through AUTOLOAD (unless the object's class has overridden &quot;can&quot; appropriately), so a return value of <i>undef</i> does not necessarily mean the object will not be able to handle the method call. To get around this some module authors use a forward declaration (see perlsub) for methods they will handle via AUTOLOAD. For such 'dummy' subs, &quot;can&quot; will still return a code reference, which, when called, will fall through to the AUTOLOAD. If no suitable AUTOLOAD is provided, calling the coderef will cause an error.</p> <p>You may call &quot;can&quot; as a class (static) method or an object method.</p> <p>Again, the same rule about having a valid invocand applies -- use an &quot;eval&quot; block or &quot;blessed&quot; if you need to be extra paranoid.</p> </dd> 
<dt>&quot;VERSION ( [ REQUIRE ] )&quot;</dt> 
<dd>&quot;VERSION&quot; will return the value of the variable $VERSION in the package the object is blessed into. If &quot;REQUIRE&quot; is given then it will do a comparison and die if the package version is not greater than or equal to &quot;REQUIRE&quot;, or if either $VERSION or &quot;REQUIRE&quot; is not a &quot;lax&quot; version number (as defined by the version module). <p>The return from &quot;VERSION&quot; will actually be the stringified version object using the package $VERSION scalar, which is guaranteed to be equivalent but may not be precisely the contents of the $VERSION scalar. If you want the actual contents of $VERSION, use $CLASS::VERSION instead.</p> <p>&quot;VERSION&quot; can be called as either a class (static) method or an object method.</p> </dd>
</dl> <h2>WARNINGS</h2>
<p><b>NOTE:</b> &quot;can&quot; directly uses Perl's internal code for method lookup, and &quot;isa&quot; uses a very similar method and cache-ing strategy. This may cause strange effects if the Perl code dynamically changes @ISA in any package.</p>
<p>You may add other methods to the UNIVERSAL class via Perl or XS code. You do not need to &quot;use UNIVERSAL&quot; to make these methods available to your program (and you should not do so).</p> <h2>EXPORTS</h2>
<p>None.</p>
<p>Previous versions of this documentation suggested using &quot;isa&quot; as a function to determine the type of a reference:</p>

<pre>  $yes = UNIVERSAL::isa($h, &quot;HASH&quot;);
  $yes = UNIVERSAL::isa(&quot;Foo&quot;, &quot;Bar&quot;);
</pre>
<p>The problem is that this code would <i>never</i> call an overridden &quot;isa&quot; method in any class. Instead, use &quot;reftype&quot; from Scalar::Util for the first case:</p>

<pre>  use Scalar::Util 'reftype';
  $yes = reftype( $h ) eq &quot;HASH&quot;;
</pre>
<p>and the method form of &quot;isa&quot; for the second:</p>

<pre>  $yes = Foo-&gt;isa(&quot;Bar&quot;);
</pre>
