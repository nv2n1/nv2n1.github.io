---
title: "Tangence::Compiler::Parser(3)"
name: "tangence-compiler-parser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangence-compiler-parser/"
description: "\"Tangence::Compiler::Parser\" – parse \"Tangence\" interface definition files"
---

<p>&quot;Tangence::Compiler::Parser&quot; – parse &quot;Tangence&quot; interface definition files</p> <h2>DESCRIPTION</h2>
<p>This subclass of Parser::MGC parses a Tangence interface definition and returns a metadata tree.</p> <h2>GRAMMAR</h2>
<p>The top level of an interface definition file contains &quot;include&quot; directives and &quot;class&quot; and &quot;struct&quot; definitions.</p> <h3>include</h3>
<p>An &quot;include&quot; directive imports the definitions from another file, named relative to the current file.</p>

<pre>   include &quot;filename.tan&quot;
</pre> <h3>class</h3>
<p>A &quot;class&quot; definition defines the set of methods, events and properties defined by a named class.</p>

<pre>   class N {
      ...
   }
</pre>
<p>The contents of the class block will be a list of &quot;method&quot;, &quot;event&quot;, &quot;prop&quot; and &quot;isa&quot; declarations.</p> <h3>struct</h3>
<p>A &quot;struct&quot; definition defines the list of fields contained within a named structure type.</p>

<pre>   struct N {
      ...
   }
</pre>
<p>The contents of the struct block will be a list of &quot;field&quot; declarations.</p> <h3>method</h3>
<p>A &quot;method&quot; declaration defines one method in the class, giving its name (N) and types of its arguments and and return (T).</p>

<pre>   method N(T, T, ...) -&gt; T;
</pre> <h3>event</h3>
<p>An &quot;event&quot; declaration defines one event raised by the class, giving its name (N) and types of its arguments (T).</p>

<pre>   event N(T, T, ...);
</pre> <h3>prop</h3>
<p>A &quot;prop&quot; declaration defines one property supported by the class, giving its name (N), dimension (D) and type (T). It may be declared as a &quot;smashed&quot; property.</p>

<pre>   [smashed] prop N = D of T;
</pre>
<p>Scalar properties may omit the &quot;scalar of&quot;, by supplying just the type</p>

<pre>   [smashed] prop N = T;
</pre> <h3>isa</h3>
<p>An &quot;isa&quot; declaration declares a superclass of the class, by its name (C)</p>

<pre>   isa C;
</pre> <h3>Types</h3>
<p>The following basic type names are recognised</p>

<pre>   bool int str obj any
   s8 s16 s32 s64 u8 u16 u32 u64
</pre>
<p>Aggregate types may be formed of any type (T) by</p>

<pre>   list(T) dict(T)
</pre> <h2>SUBCLASS METHODS</h2>
<p>If this class is subclassed, the following methods may be overridden to customise the behaviour. They allow the subclass to return different objects in the syntax tree.</p> <h3>make_class</h3>
<pre>   $class = $parser-&gt;make_class( name =&gt; $name )
</pre>
<p>Return a new instance of Tangence::Meta::Class to go in a package. The parser will call &quot;define&quot; on it.</p> <h3>make_struct</h3>
<pre>   $struct = $parser-&gt;make_struct( name =&gt; $name )
</pre>
<p>Return a new instance of Tangence::Meta::Struct to go in a package. The parser will call &quot;define&quot; on it.</p> <h3>make_method</h3>
<pre>   $method = $parser-&gt;make_method( %args )
</pre> <h3>make_event</h3>
<pre>   $event = $parser-&gt;make_event( %args )
</pre> <h3>make_property</h3>
<pre>   $property = $parser-&gt;make_property( %args )
</pre>
<p>Return a new instance of Tangence::Meta::Method, Tangence::Meta::Event or Tangence::Meta::Property to go in a class.</p> <h3>make_argument</h3>
<pre>   $argument = $parser-&gt;make_argument( %args )
</pre>
<p>Return a new instance of Tangence::Meta::Argument to use for a method or event argument.</p> <h3>make_field</h3>
<pre>   $field = $parser-&gt;make_field( %args )
</pre>
<p>Return a new instance of Tangence::Meta::Field to use for a structure type.</p> <h3>make_type</h3>
<pre>   $type = $parser-&gt;make_type( $primitive_name )
   $type = $parser-&gt;make_type( $aggregate_name =&gt; $member_type )
</pre>
<p>Return an instance of Tangence::Meta::Type representing the given primitive or aggregate type name. An implementation is allowed to use singleton objects and return identical objects for the same primitive name or aggregate and member type.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
