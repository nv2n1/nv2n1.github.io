---
title: "Glib::VariantType(3)"
name: "glib-varianttype"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-varianttype/"
description: "Glib::VariantType – Utilities for dealing with the GVariant type system"
---

<p>Glib::VariantType – Utilities for dealing with the GVariant type system</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Glib::VariantType
</pre> <h2>METHODS</h2> <h3>varianttype = Glib::VariantType-&gt;<b>new</b> ($type_string)</h3>
<dl> 
<dt>•</dt> 
<dd>$type_string (string)</dd>
</dl> <h3>varianttype = Glib::VariantType-&gt;<b>new_array</b> ($element)</h3>
<dl> 
<dt>•</dt> 
<dd>$element (Glib::VariantType)</dd>
</dl> <h3>varianttype = Glib::VariantType-&gt;<b>new_dict_entry</b> ($key, $value)</h3>
<ul> <li>$key (Glib::VariantType)</li> <li>$value (Glib::VariantType)</li>
</ul> <h3>varianttype = Glib::VariantType-&gt;<b>new_maybe</b> ($element)</h3>
<dl> 
<dt>•</dt> 
<dd>$element (Glib::VariantType)</dd>
</dl> <h3>varianttype = Glib::VariantType-&gt;<b>new_tuple</b> ($items)</h3>
<dl> 
<dt>•</dt> 
<dd>$items (scalar)</dd>
</dl> <h3>varianttype = $type-&gt;<b>element</b></h3> <h3>boolean = $type1-&gt;<b>equal</b> ($type2)</h3>
<dl> 
<dt>•</dt> 
<dd>$type2 (Glib::VariantType)</dd>
</dl> <h3>varianttype = $type-&gt;<b>first</b></h3> <h3>integer = $type-&gt;<b>hash</b></h3> <h3>boolean = $type-&gt;<b>is_array</b></h3> <h3>boolean = $type-&gt;<b>is_basic</b></h3> <h3>boolean = $type-&gt;<b>is_container</b></h3> <h3>boolean = $type-&gt;<b>is_definite</b></h3> <h3>boolean = $type-&gt;<b>is_dict_entry</b></h3> <h3>boolean = $type-&gt;<b>is_maybe</b></h3> <h3>boolean = $type-&gt;<b>is_subtype_of</b> ($supertype)</h3>
<dl> 
<dt>•</dt> 
<dd>$supertype (Glib::VariantType)</dd>
</dl> <h3>boolean = $type-&gt;<b>is_tuple</b></h3> <h3>boolean = $type-&gt;<b>is_variant</b></h3> <h3>varianttype = $type-&gt;<b>key</b></h3> <h3>unsigned = $type-&gt;<b>n_items</b></h3> <h3>varianttype = $type-&gt;<b>next</b></h3> <h3>scalar = $type-&gt;<b>get_string</b></h3> <h3>boolean = Glib::VariantType::string_is_valid ($type_string)</h3>
<dl> 
<dt>•</dt> 
<dd>$type_string (string)</dd>
</dl> <h3>(type_string, rest) = Glib::VariantType::string_scan ($string)</h3>
<p>Scans the start of $string for a complete type string and extracts it. If no type string can be found, an exception is thrown.</p> <h3>varianttype = $type-&gt;<b>value</b></h3> <h2>SEE ALSO</h2>
<p>Glib, Glib::Boxed, Glib::Variant</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
