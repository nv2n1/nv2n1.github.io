---
title: "Glib::ParamSpec(3)"
name: "glib-paramspec"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-paramspec/"
description: "Glib::ParamSpec – encapsulates metadate needed to specify parameters"
---

<p>Glib::ParamSpec – encapsulates metadate needed to specify parameters</p> <h2>DESCRIPTION</h2>
<p>Glib::ParamSpec encapsulates the metadata required to specify parameters. You will see these most often when creating new Glib::Object types; see &quot;Glib::Type-&gt;register&quot; and Glib::Object::Subclass.</p>
<p>Parameter specifications allow you to provide limits for validation as well as nicknames and blurbs to document the parameters. Blurbs show up in reference documentation such as this page or the gtk+ C API reference; i'm not really sure where the nicknames get used. The Perl bindings for the most part ignore the difference between dashes and underscores in the paramspec names, which typically find use as the actual keys for object parameters.</p>
<p>It's worth noting that Glib offers various sizes of integer and floating point values, while Perl really only deals with full integers and double precision floating point values. The size distinction is important for the underlying C libraries.</p> <h2>HIERARCHY</h2>
<pre>  Glib::ParamSpec
</pre> <h2>METHODS</h2> <h3>paramspec = Glib::ParamSpec-&gt;<b>IV</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (integer)</li> <li>$maximum (integer)</li> <li>$default_value (integer)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>UV</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (unsigned)</li> <li>$maximum (unsigned)</li> <li>$default_value (unsigned)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>string = $pspec-&gt;<b>get_blurb</b></h3> <h3>paramspec = Glib::ParamSpec-&gt;<b>boolean</b> ($name, $nick, $blurb, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$default_value (boolean)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>boxed</b> ($name, $nick, $blurb, $package, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$package (string) name of the class, derived from Glib::Boxed, of the objects this property will hold.</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>char</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (integer)</li> <li>$maximum (integer)</li> <li>$default_value (integer)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>scalar = $pspec-&gt;<b>get_default_value</b></h3>
<p>(This is the C level &quot;g_param_value_set_default&quot; function.)</p>
<p>Note that on a &quot;Glib::Param::Unichar&quot; the return is a single-char string. This is the same as the constructor &quot;Glib::ParamSpec-&gt;unichar&quot;, but it's not the same as &quot;Glib::Object&quot; &quot;get_property&quot; / &quot;set_property&quot;, so an ord() conversion is needed if passing the default value to a unichar &quot;set_property&quot;.</p> <h3>paramspec = Glib::ParamSpec-&gt;<b>double</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (double)</li> <li>$maximum (double)</li> <li>$default_value (double)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>enum</b> ($name, $nick, $blurb, $enum_type, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$enum_type (string)</li> <li>$default_value (scalar)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>flags</b> ($name, $nick, $blurb, $flags_type, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$flags_type (string)</li> <li>$default_value (scalar)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramflags = $pspec-&gt;<b>get_flags</b></h3> <h3>paramspec = Glib::ParamSpec-&gt;<b>float</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (double)</li> <li>$maximum (double)</li> <li>$default_value (double)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>gtype</b> ($name, $nick, $blurb, $is_a_type, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$is_a_type (string or undef) The name of a class whose subtypes are allowed as values of the property. Use &quot;undef&quot; to allow any type.</li> <li>$flags (Glib::ParamFlags)</li>
</ul>
<p>Since: glib 2.10</p> <h3>paramspec = Glib::ParamSpec-&gt;<b>int</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (integer)</li> <li>$maximum (integer)</li> <li>$default_value (integer)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>int64</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (64 bit integer)</li> <li>$maximum (64 bit integer)</li> <li>$default_value (64 bit integer)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>long</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (integer)</li> <li>$maximum (integer)</li> <li>$default_value (integer)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>string = $paramspec-&gt;<b>get_name</b></h3>
<p>Dashes in the name are converted to underscores.</p> <h3>string = $pspec-&gt;<b>get_nick</b></h3> <h3>paramspec = Glib::ParamSpec-&gt;<b>object</b> ($name, $nick, $blurb, $package, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$package (string) name of the class, derived from Glib::Object, of the objects this property will hold.</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>override</b> ($name, $overridden)</h3>
<ul> <li>$name (string)</li> <li>$overridden (Glib::ParamSpec)</li>
</ul>
<p>Since: glib 2.4</p> <h3>string = $pspec-&gt;<b>get_owner_type</b></h3> <h3>paramspec = Glib::ParamSpec-&gt;<b>param_spec</b> ($name, $nick, $blurb, $package, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$package (string) name of the class, derived from Glib::ParamSpec, of the objects this property will hold.</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec or undef = $pspec-&gt;<b>get_redirect_target</b></h3>
<p>Since: glib 2.4</p> <h3>paramspec = Glib::ParamSpec-&gt;<b>scalar</b> ($name, $nick, $blurb, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$flags (Glib::ParamFlags)</li>
</ul>
<p>ParamSpec to be used for any generic perl scalar, including references to complex objects.</p>
<p>Currently &quot;Gtk2::Builder&quot; cannot set object properties of this type (there's no hooks for property value parsing, as of Gtk 2.20), so prefer the builtin types if buildable support for an object matters. A &quot;boxed&quot; of &quot;Glib::Strv&quot; can give an array of strings. A signal handler callback can do most of what a coderef might.</p> <h3>paramspec = Glib::ParamSpec-&gt;<b>string</b> ($name, $nick, $blurb, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$default_value (string or undef)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>uchar</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (unsigned)</li> <li>$maximum (unsigned)</li> <li>$default_value (unsigned)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>uint</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (unsigned)</li> <li>$maximum (unsigned)</li> <li>$default_value (unsigned)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>uint64</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (64 bit unsigned)</li> <li>$maximum (64 bit unsigned)</li> <li>$default_value (64 bit unsigned)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>ulong</b> ($name, $nick, $blurb, $minimum, $maximum, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$minimum (unsigned)</li> <li>$maximum (unsigned)</li> <li>$default_value (unsigned)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>paramspec = Glib::ParamSpec-&gt;<b>unichar</b> ($name, $nick, $blurb, $default_value, $flags)</h3>
<ul> <li>$name (string)</li> <li>$nick (string)</li> <li>$blurb (string)</li> <li>$default_value (character)</li> <li>$flags (Glib::ParamFlags)</li>
</ul> <h3>string = $pspec-&gt;<b>get_value_type</b></h3> <h3>bool = $paramspec-&gt;<b>value_validate</b> ($value)</h3> <h3>(bool, newval) = $paramspec-&gt;<b>value_validate</b> ($value)</h3>
<dl> 
<dt>•</dt> 
<dd>$value (scalar)</dd>
</dl>
<p>In scalar context return true if $value must be modified to be valid for $paramspec, or false if it's valid already. In array context return also a new value which is $value made valid.</p>
<p>$value must be the right type for $paramspec (with usual stringizing, numizing, etc). &quot;value_validate&quot; checks the further restrictions such as minimum and maximum for a numeric type or allowed characters in a string. The &quot;made valid&quot; return is then for instance clamped to the min/max, or offending chars replaced by a substitutor.</p> <h3>integer = $pspec-&gt;<b>values_cmp</b> ($value1, $value2)</h3>
<ul> <li>$value1 (scalar)</li> <li>$value2 (scalar)</li>
</ul>
<p>Compares <i>value1</i> with <i>value2</i> according to <i>pspec</i>, and returns -1, 0 or +1, if value1 is found to be less than, equal to or greater than value2, respectively.</p> <h2>ENUMS AND FLAGS</h2> <h3>flags Glib::ParamFlags</h3>
<ul> <li>'readable' / 'G_PARAM_READABLE'</li> <li>'writable' / 'G_PARAM_WRITABLE'</li> <li>'construct' / 'G_PARAM_CONSTRUCT'</li> <li>'construct-only' / 'G_PARAM_CONSTRUCT_ONLY'</li> <li>'lax-validation' / 'G_PARAM_LAX_VALIDATION'</li> <li>'private' / 'G_PARAM_PRIVATE'</li> <li>'static-name' / 'G_PARAM_STATIC_NAME'</li> <li>'static-nick' / 'G_PARAM_STATIC_NICK'</li> <li>'static-blurb' / 'G_PARAM_STATIC_BLURB'</li> <li>'explicit-notify' / 'G_PARAM_EXPLICIT_NOTIFY'</li> <li>'deprecated' / 'G_PARAM_DEPRECATED'</li>
</ul> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
