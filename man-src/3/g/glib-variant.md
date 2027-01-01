---
title: "Glib::Variant(3)"
name: "glib-variant"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-variant/"
description: "Glib::Variant – strongly typed value datatype"
---

<p>Glib::Variant – strongly typed value datatype</p> <h2>SYNOPSIS</h2>
<pre><code>  my $v = Glib::Variant-&gt;new ('as', ['GTK+', 'Perl']);
  my $aref = $v-&gt;get ('as');</code></pre><h2>DESCRIPTION</h2>
<p>There are two sets of APIs for creating and dealing with &quot;Glib::Variant&quot;s: the low-level API described below under &quot;METHODS&quot;, and the convenience API described in this section.</p> <h3>CONVENIENCE API</h3>
<dl> 
<dt>variant = Glib::Variant-&gt;new ($format_string, $value)</dt> 
 
<dt>(variant1, ...) = Glib::Variant-&gt;new ($format_string, $value1, ...)</dt> 
<dd>Constructs a variant from $format_string and $value. Also supports constructing multiple variants when the format string is a concatenation of multiple types.</dd> 
<dt>value = $variant-&gt;get ($format_string)</dt> 
<dd>Deconstructs $variant according to $format_string.</dd>
</dl>
<p>The following symbols are currently supported in format strings:</p>

<pre>  +------------------------------+---------------------------------+
  |            Symbol            |             Meaning             |
  +------------------------------+---------------------------------+
  | b, y, n, q, i, u, x, t, h, d | Boolean, byte and numeric types |
  | s, o, g                      | String types                    |
  | v                            | Variant types                   |
  | a                            | Arrays                          |
  | m                            | Maybe types                     |
  | ()                           | Tuples                          |
  | {}                           | Dictionary entries              |
  +------------------------------+---------------------------------+
</pre>
<p>Note that if a format string specifies an array, a tuple or a dictionary entry (&quot;a&quot;, &quot;()&quot; or &quot;{}&quot;), then array references are expected by &quot;new&quot; and produced by &quot;get&quot;. For arrays of dictionary entries (&quot;a{}&quot;), hash references are also supported by &quot;new&quot; and handled as you would expect.</p>
<p>For a complete specification, see the documentation at</p>
<dl> 
<dt>&lt;https://developer.gnome.org/glib/stable/glib-GVariantType.html&gt;</dt> 
 
<dt>&lt;https://developer.gnome.org/glib/stable/glib-GVariant.html&gt;</dt> 
 
<dt>&lt;https://developer.gnome.org/glib/stable/gvariant-format-strings.html&gt;</dt> 
 
<dt>&lt;https://developer.gnome.org/glib/stable/gvariant-text.html&gt;</dt> 

</dl> <h2>HIERARCHY</h2>
<pre>  Glib::Variant
</pre> <h2>METHODS</h2> <h3>variant = Glib::Variant-&gt;<b>new_array</b> ($child_type, $children)</h3>
<ul> <li>$child_type (Glib::VariantType)</li> <li>$children (scalar)</li>
</ul> <h3>variant = Glib::Variant-&gt;<b>new_boolean</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (boolean)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_byte</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (Glib::UChar)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_bytestring</b> ($string)</h3>
<dl> 
<dt>•</dt> 
<dd>$string (byte string)</dd>
</dl>
<p>Since: glib 2.26</p> <h3>variant = Glib::Variant-&gt;<b>new_dict_entry</b> ($key, $value)</h3>
<ul> <li>$key (Glib::Variant)</li> <li>$value (Glib::Variant)</li>
</ul> <h3>variant = Glib::Variant-&gt;<b>new_double</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (double)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_handle</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (integer)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_int16</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (integer)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_int32</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (integer)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_int64</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (64 bit integer)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_maybe</b> ($child_type, $child)</h3>
<ul> <li>$child_type (Glib::VariantType)</li> <li>$child (Glib::Variant)</li>
</ul> <h3>variant = Glib::Variant-&gt;<b>new_object_path</b> ($object_path)</h3>
<dl> 
<dt>•</dt> 
<dd>$object_path (string)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_signature</b> ($signature)</h3>
<dl> 
<dt>•</dt> 
<dd>$signature (string)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_string</b> ($string)</h3>
<dl> 
<dt>•</dt> 
<dd>$string (string)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_tuple</b> ($children)</h3>
<dl> 
<dt>•</dt> 
<dd>$children (scalar)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_uint16</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (unsigned)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_uint32</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (unsigned)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_uint64</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (64 bit unsigned)</dd>
</dl> <h3>variant = Glib::Variant-&gt;<b>new_variant</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (Glib::Variant)</dd>
</dl> <h3>boolean = $value-&gt;<b>get_boolean</b></h3> <h3>uchar = $value-&gt;<b>get_byte</b></h3> <h3>string = $value-&gt;<b>get_bytestring</b></h3>
<p>Since: glib 2.26</p> <h3>variant = $value-&gt;<b>byteswap</b></h3> <h3>variant = $value-&gt;<b>get_child_value</b> ($index_)</h3>
<dl> 
<dt>•</dt> 
<dd>$index_ (unsigned)</dd>
</dl> <h3>string = $value-&gt;<b>classify</b></h3> <h3>integer = $one-&gt;<b>compare</b> ($two)</h3>
<dl> 
<dt>•</dt> 
<dd>$two (Glib::Variant)</dd>
</dl>
<p>Since: glib 2.26</p> <h3>double = $value-&gt;<b>get_double</b></h3> <h3>boolean = $one-&gt;<b>equal</b> ($two)</h3>
<dl> 
<dt>•</dt> 
<dd>$two (Glib::Variant)</dd>
</dl> <h3>integer = $value-&gt;<b>get_handle</b></h3> <h3>integer = $value-&gt;<b>hash</b></h3> <h3>integer = $value-&gt;<b>get_int16</b></h3> <h3>integer = $value-&gt;<b>get_int32</b></h3> <h3>64 bit integer = $value-&gt;<b>get_int64</b></h3> <h3>boolean = $value-&gt;<b>is_container</b></h3> <h3>boolean = $value-&gt;<b>is_normal_form</b></h3> <h3>boolean = $string-&gt;<b>is_object_path</b></h3> <h3>boolean = $value-&gt;<b>is_of_type</b> ($type)</h3>
<dl> 
<dt>•</dt> 
<dd>$type (Glib::VariantType)</dd>
</dl> <h3>boolean = $string-&gt;<b>is_signature</b></h3> <h3>variant = $dictionary-&gt;<b>lookup_value</b> ($key, $expected_type)</h3>
<ul> <li>$key (string)</li> <li>$expected_type (Glib::VariantType)</li>
</ul>
<p>Since: glib 2.28</p> <h3>variant = $value-&gt;<b>get_maybe</b></h3> <h3>unsigned = $value-&gt;<b>n_children</b></h3> <h3>variant = $value-&gt;<b>get_normal_form</b></h3> <h3>variant = Glib::Variant::parse ($type, $text)</h3>
<ul> <li>$type (Glib::VariantType)</li> <li>$text (string)</li>
</ul>
<p>May croak with a Glib::Error in $@ on failure.</p> <h3>string = $value-&gt;<b>print</b> ($type_annotate)</h3>
<dl> 
<dt>•</dt> 
<dd>$type_annotate (boolean)</dd>
</dl> <h3>unsigned = $value-&gt;<b>get_size</b></h3> <h3>string = $value-&gt;<b>get_string</b></h3> <h3>varianttype = $value-&gt;<b>get_type</b></h3> <h3>string = $value-&gt;<b>get_type_string</b></h3> <h3>unsigned = $value-&gt;<b>get_uint16</b></h3> <h3>unsigned = $value-&gt;<b>get_uint32</b></h3> <h3>64 bit unsigned = $value-&gt;<b>get_uint64</b></h3> <h3>variant = $value-&gt;<b>get_variant</b></h3> <h2>SEE ALSO</h2>
<p>Glib, Glib::VariantType, Glib::VariantDict</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
