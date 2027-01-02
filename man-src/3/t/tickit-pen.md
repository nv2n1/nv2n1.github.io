---
title: "Tickit::Pen(3)"
name: "tickit-pen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-pen/"
description: "\"Tickit::Pen\" – store a collection of rendering attributes"
---

<p>&quot;Tickit::Pen&quot; – store a collection of rendering attributes</p> <h2>DESCRIPTION</h2>
<p>A pen instance stores a collection of rendering attributes for text to display. It comes in two forms, mutable and immutable. Both types of pen are subclasses of the base &quot;Tickit::Pen&quot; class.</p>
<p>An immutable pen is an instance of &quot;Tickit::Pen::Immutable&quot;. Its attributes are set by the constructor and are fixed thereafter. Methods are provided to query the presence or value of attributes, and to fetch the entire set as a hash.</p>
<p>A mutable pen is an instance of &quot;Tickit::Pen::Mutable&quot;. Its attributes may be set by the constructor, and can be changed at any time. As well as supporting the same query methods as immutable pens, more methods are provided to change or remove them.</p>
<p>While mutable pens may initially seem more useful, they can complicate logic due to their shared referential nature. If the same mutable pen is shared across multiple places, care needs to be taken to redraw anything that depends on it if it is ever changed. If pens need sharing, especially if results are cached for performance, consider using immutable pens to simplify the logic.</p> <h3>Attributes</h3>
<p>The following named pen attributes are supported:</p>
<dl> 
<dt>fg =&gt; COL</dt> 
 
<dt>bg =&gt; COL</dt> 
<dd>Foreground or background colour. &quot;COL&quot; may be an integer or one of the eight colour names. A colour name may optionally be prefixed by &quot;hi-&quot; for the high-intensity version (may not be supported by all terminals). Some terminals may support a palette of 256 colours instead, some 16, and some only 8. The pen object will not check this as it cannot be reliably detected in all cases.</dd> 
<dt>fg:rgb8 =&gt; STRING</dt> 
 
<dt>bg:rgb8 =&gt; STRING</dt> 
<dd>Foreground or background colour secondary RGB8 specification. The value is a string encoding the three 8-bit values in hexadecimal notation, prefixed by a hash (&quot;#&quot;) symbol; for example  <pre>   #13579B
    </pre> <p>On input, either lower- or upper-case is accepted; on output the letters will be upper-case.</p> <p>These attribute can only be set if the corresponding regular index attribute is also set. Changing or clearing the regular index will also clear the RGB8 version.</p> <p>Applications wishing to use this attribute should be aware that the majority of terminal drivers will not be able to support it, and so should make sure to set an appropriate regular colour index as well. Some terminals using the <i>xterm</i> driver may make use of it, however, and therefore ignore the index version.</p> </dd> 
<dt>b =&gt; BOOL</dt> 
 
<dt>u =&gt; BOOL</dt> 
 
<dt>i =&gt; BOOL</dt> 
 
<dt>rv =&gt; BOOL</dt> 
 
<dt>strike =&gt; BOOL</dt> 
 
<dt>blink =&gt; BOOL</dt> 
<dd>Bold, underline, italics, reverse video, strikethrough, blink.</dd> 
<dt>af =&gt; INT</dt> 
<dd>Alternate font.</dd>
</dl>
<p>Note that not all terminals can render the italics, strikethrough, or alternate font attributes.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre>   $pen = Tickit::Pen-&gt;new( %attrs )
</pre>
<p>Returns a new pen, initialised from the given attributes.</p>
<p>Currently this method returns a &quot;Tickit::Pen::Mutable&quot;, though this may change in a future version. It is provided for backward-compatibility for code that expects to be able to construct a &quot;Tickit::Pen&quot; directly.</p>

<pre>   $pen = Tickit::Pen::Immutable-&gt;new( %attrs )
   $pen = Tickit::Pen::Mutable-&gt;new( %attrs )
</pre>
<p>Return a new immutable, or mutable pen, initialised from the given attributes.</p> <h3>new_from_attrs</h3>
<pre>   $pen = Tickit::Pen-&gt;new_from_attrs( $attrs )
</pre>
<p>Returns a new pen, initialised from keys in the given HASH reference. Used keys are deleted from the hash.</p>
<p>Currently this method returns a &quot;Tickit::Pen::Mutable&quot;, though this may change in a future version. It is provided for backward-compatibility for code that expects to be able to construct a &quot;Tickit::Pen&quot; directly.</p>

<pre>   $pen = Tickit::Pen::Immutable-&gt;new_from_attrs( $attrs )
   $pen = Tickit::Pen::Mutable-&gt;new_from_attrs( $attrs )
</pre>
<p>Return a new immutable, or mutable pen, initialised from the given attributes.</p> <h3>as_mutable</h3> <h3>clone</h3>
<pre>   $pen = $orig-&gt;as_mutable
   $pen = $orig-&gt;clone
</pre>
<p>Returns a new mutable pen, initialised by copying the attributes of the original.</p>
<p>&quot;clone&quot; is provided as a legacy alias, but may be removed in a future version.</p> <h3>as_immutable</h3>
<pre>   $pen = $orig-&gt;as_immutable
</pre>
<p>Returns an immutable pen, initialised by copying the attributes of the original. When called on an immutable pen, this method just returns the same pen instance.</p> <h3>mutable</h3>
<pre>   $is_mutable = $pen-&gt;mutable
</pre>
<p>Returns true on mutable pens and false on immutable ones.</p> <h2>METHODS ON ALL PENS</h2>
<p>The following query methods apply to both immutable and mutable pens.</p> <h3>hasattr</h3>
<pre>   $exists = $pen-&gt;hasattr( $attr )
</pre>
<p>Returns true if the given attribute exists on this object</p> <h3>getattr</h3>
<pre>   $value = $pen-&gt;getattr( $attr )
</pre>
<p>Returns the current value of the given attribute</p> <h3>getattrs</h3>
<pre>   %values = $pen-&gt;getattrs
</pre>
<p>Returns a key/value list of all the attributes</p> <h3>equiv_attr</h3>
<pre>   $equiv = $pen-&gt;equiv_attr( $other, $attr )
</pre>
<p>Returns true if the two pens have the equivalent values for the given attribute; that is, either both define it to the same value, or neither defines it.</p> <h3>equiv</h3>
<pre>   $equiv = $pen-&gt;equiv( $other )
</pre>
<p>Returns true if the two pens have equivalent values for all attributes.</p> <h2>METHODS ON MUTABLE PENS</h2>
<p>The following mutation methods exist on mutable pens.</p> <h3>chattr</h3>
<pre>   $pen-&gt;chattr( $attr, $value )
</pre>
<p>Change the value of an attribute. Setting &quot;undef&quot; deletes the attribute entirely. See also &quot;delattr&quot;.</p> <h3>chattrs</h3>
<pre>   $pen-&gt;chattrs( \%attrs )
</pre>
<p>Change the values of all the attributes given in the hash. Recgonised attributes will be deleted from the hash.</p> <h3>delattr</h3>
<pre>   $pen-&gt;delattr( $attr )
</pre>
<p>Delete an attribute from this pen. This attribute will no longer be modified by this pen.</p> <h3>copy_from</h3> <h3>default_from</h3>
<pre>   $pen-&gt;copy_from( $other )
   $pen-&gt;default_from( $other )
</pre>
<p>Copy attributes from the given pen. &quot;copy_from&quot; will override attributes already defined by $pen; &quot;default_from&quot; will only copy attributes that are not yet defined by $pen.</p>
<p>As a convenience both methods return $pen.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
