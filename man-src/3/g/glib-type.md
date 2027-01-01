---
title: "Glib::Type(3)"
name: "glib-type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-type/"
description: "Glib::Type – Utilities for dealing with the GLib Type system"
---

<p>Glib::Type – Utilities for dealing with the GLib Type system</p> <h2>DESCRIPTION</h2>
<p>This package defines several utilities for dealing with the GLib type system from Perl. Because of some fundamental differences in how the GLib and Perl type systems work, a fair amount of the binding magic leaks out, and you can find most of that in the &quot;Glib::Type::register*&quot; functions, which register new types with the GLib type system.</p>
<p>Most of the rest of the functions provide introspection functionality, such as listing properties and values and other cool stuff that is used mainly by Glib's reference documentation generator (see Glib::GenPod).</p> <h2>METHODS</h2> <h3>list = Glib::Type-&gt;<b>list_ancestors</b> ($package)</h3>
<dl> 
<dt>•</dt> 
<dd>$package (string)</dd>
</dl>
<p>List the ancestry of <i>package</i>, as seen by the GLib type system. The important difference is that GLib's type system implements only single inheritance, whereas Perl's @ISA allows multiple inheritance.</p>
<p>This returns the package names of the ancestral types in reverse order, with the root of the tree at the end of the list.</p>
<p>See also list_interfaces ().</p> <h3>list = Glib::Type-&gt;<b>list_interfaces</b> ($package)</h3>
<dl> 
<dt>•</dt> 
<dd>$package (string)</dd>
</dl>
<p>List the GInterfaces implemented by the type associated with <i>package</i>. The interfaces are returned as package names.</p> <h3>list = Glib::Type-&gt;<b>list_signals</b> ($package)</h3>
<dl> 
<dt>•</dt> 
<dd>$package (string)</dd>
</dl>
<p>List the signals associated with <i>package</i>. This lists only the signals for <i>package</i>, not any of its parents. The signals are returned as a list of anonymous hashes which mirror the GSignalQuery structure defined in the C API reference.</p>
<dl> 
<dt>- signal_id</dt> 
<dd>Numeric id of a signal. It's rare that you'll need this in Gtk2-Perl.</dd> 
<dt>- signal_name</dt> 
<dd>Name of the signal, such as what you'd pass to &quot;signal_connect&quot;.</dd> 
<dt>- itype</dt> 
<dd>The <i>i</i>nstance <i>type</i> for which this signal is defined.</dd> 
<dt>- signal_flags</dt> 
<dd>GSignalFlags describing this signal.</dd> 
<dt>- return_type</dt> 
<dd>The return type expected from handlers for this signal. If undef or not present, then no return is expected. The type name is mapped to the corresponding Perl package name if it is known, otherwise you get the raw C name straight from GLib.</dd> 
<dt>- param_types</dt> 
<dd>The types of the parameters passed to any callbacks connected to the emission of this signal. The list does not include the instance, which is always first, and the user data from &quot;signal_connect&quot;, which is always last (unless the signal was connected with &quot;swap&quot;, which swaps the instance and the data, but you get the point).</dd>
</dl> <h3>list = Glib::Type-&gt;<b>list_values</b> ($package)</h3>
<dl> 
<dt>•</dt> 
<dd>$package (string)</dd>
</dl>
<p>List the legal values for the GEnum or GFlags type <i>$package</i><i></i>. If <i></i><i>$package</i><i></i> is not a package name registered with the bindings, this name is passed on to <b>g_type_from_name()</b> to see if it's a registered flags or enum type that just hasn't been registered with the bindings by gperl_register_fundamental() (see Glib::xsapi). If <i></i><i>$package</i><i></i> is not the name of an enum or flags type, this function will croak.</p>
<p>Returns the values as a list of hashes, one hash for each value, containing the value, name and nickname, eg. for Glib::SignalFlags</p>

<pre>    { value =&gt; 8,
      name  =&gt; 'G_SIGNAL_NO_RECURSE',
      nick  =&gt; 'no-recurse'
    }
</pre> <h3>string = Glib::Type-&gt;<b>package_from_cname</b> ($cname)</h3>
<dl> 
<dt>•</dt> 
<dd>$cname (string)</dd>
</dl>
<p>Convert a C type name to the corresponding Perl package name. If no package is registered to that type, returns <i>$cname</i><i></i>.</p> <h3>Glib::Type-&gt;<b>register</b> ($parent_class, $new_class, ...)</h3>
<ul> <li>$parent_class (package) type from which to derive</li> <li>$new_class (package) name of new type</li> <li>... (list) arguments for creation</li>
</ul>
<p>Register a new type with the GLib type system.</p>
<p>This is a traffic-cop function. If <i>$parent_type</i><i></i> derives from Glib::Object, this passes the arguments through to &quot;register_object&quot;. If <i></i><i>$parent_type</i><i></i> is Glib::Flags or Glib::Enum, this strips <i></i><i>$parent_type</i><i></i> and passes the remaining args on to &quot;register_enum&quot; or &quot;register_flags&quot;. See those functions' documentation for more information.</p> <h3>Glib::Type-&gt;<b>register_enum</b> ($name, ...)</h3>
<ul> <li>$name (string) package name for new enum type</li> <li>... (list) new enum's values; see description.</li>
</ul>
<p>Register and initialize a new Glib::Enum type with the provided &quot;values&quot;. This creates a type properly registered GLib so that it can be used for property and signal parameter or return types created with &quot;Glib::Type-&gt;register&quot; or &quot;Glib::Object::Subclass&quot;.</p>
<p>The list of values is used to create the &quot;nicknames&quot; that are used in general Perl code; the actual numeric values used at the C level are automatically assigned, starting with 1. If you need to specify a particular numeric value for a nick, use an array reference containing the nickname and the numeric value, instead. You may mix and match the two styles.</p>

<pre>  Glib::Type-&gt;register_enum ('MyFoo::Bar',
          'value-one',            # assigned 1
          'value-two',            # assigned 2
          ['value-three' =&gt; 15 ], # explicit 15
          ['value-four' =&gt; 35 ],  # explicit 35
          'value-five',           # assigned 5
  );
</pre>
<p>If you use the array-ref form, beware: the code performs no validation for unique values.</p> <h3>Glib::Type-&gt;<b>register_flags</b> ($name, ...)</h3>
<ul> <li>$name (string) package name of new flags type</li> <li>... (list) flag values, see discussion.</li>
</ul>
<p>Register and initialize a new Glib::Flags type with the provided &quot;values&quot;. This creates a type properly registered GLib so that it can be used for property and signal parameter or return types created with &quot;Glib::Type-&gt;register&quot; or &quot;Glib::Object::Subclass&quot;.</p>
<p>The list of values is used to create the &quot;nicknames&quot; that are used in general Perl code; the actual numeric values used at the C level are automatically assigned, of the form 1&lt;&lt;i, starting with i = 0. If you need to specify a particular numeric value for a nick, use an array reference containing the nickname and the numeric value, instead. You may mix and match the two styles.</p>

<pre>  Glib::Type-&gt;register_flags ('MyFoo::Baz',
           'value-one',               # assigned 1&lt;&lt;0
           'value-two',               # assigned 1&lt;&lt;1
           ['value-three' =&gt; 1&lt;&lt;10 ], # explicit 1&lt;&lt;10
           ['value-four' =&gt; 0x0f ],   # explicit 0x0f
           'value-five',              # assigned 1&lt;&lt;4
  );
</pre>
<p>If you use the array-ref form, beware: the code performs no validation for unique values.</p> <h3>Glib::Type-&gt;<b>register_object</b> ($parent_package, $new_package, ...)</h3>
<ul> <li>$parent_package (string) name of the parent package, which must be a derivative of Glib::Object.</li> <li>$new_package (string) usually __PACKAGE__.</li> <li>... (list) key/value pairs controlling how the class is created.</li>
</ul>
<p>Register <i>new_package</i> as an officially GLib-sanctioned derivative of the (GObject derivative) <i>parent_package</i>. This automatically sets up an @ISA entry for you, and creates a new GObjectClass under the hood.</p>
<p>The <i>...</i> parameters are key/value pairs, currently supporting:</p>
<dl> 
<dt>signals =&gt; HASHREF</dt> 
<dd>The &quot;signals&quot; key contains a hash, keyed by signal names, which describes how to set up the signals for <i>new_package</i>. <p>If the value is a code reference, the named signal must exist somewhere in <i>parent_package</i> or its ancestry; the code reference will be used to override the class closure for that signal. This is the officially sanctioned way to override virtual methods on Glib::Objects. The value may be a string rather than a code reference, in which case the sub with that name in <i>new_package</i> will be used. (The function should not be inherited.)</p> <p>If the value is a hash reference, the key will be the name of a new signal created with the properties defined in the hash. All of the properties are optional, with defaults provided:</p> </dd>
</dl> <dl> 
<dt>class_closure =&gt; subroutine or undef</dt> 
<dd>Use this code reference (or sub name) as the class closure (that is, the default handler for the signal). If not specified, &quot;do_<i>signal_name</i>&quot;, in the current package, is used.</dd> 
<dt>return_type =&gt; package name or undef</dt> 
<dd>Return type for the signal. If not specified, then the signal has void return.</dd> 
<dt>param_types =&gt; ARRAYREF</dt> 
<dd>Reference to a list of parameter types (package names), <i>omitting the instance</i> <i>and user data</i>. Callbacks connected to this signal will receive the instance object as the first argument, followed by arguments with the types listed here, and finally by any user data that was supplied when the callback was connected. Not specifying this key is equivalent to supplying an empty list, which actually means instance and maybe data.</dd> 
<dt>flags =&gt; Glib::SignalFlags</dt> 
<dd>Flags describing this signal's properties. See the GObject C API reference' description of GSignalFlags for a complete description.</dd> 
<dt>accumulator =&gt; subroutine or undef</dt> 
<dd>The signal accumulator is a special callback that can be used to collect return values of the various callbacks that are called during a signal emission. Generally, you can omit this parameter; custom accumulators are used to do things like stopping signal propagation by return value or creating a list of returns, etc. See &quot;SIGNALS&quot; in Glib::Object::Subclass for details.</dd>
</dl> 
<dl> 
<dt>properties =&gt; ARRAYREF</dt> 
<dd>Array of Glib::ParamSpec objects, each describing an object property to add to the new type. These properties are available for use by all code that can access the object, regardless of implementation language. See Glib::ParamSpec. This list may be empty; if it is not, the functions &quot;GET_PROPERTY&quot; and &quot;SET_PROPERTY&quot; in <i>$new_package</i><i></i> will be called to get and set the values. Note that an object property is just a mechanism for getting and setting a value -- it implies no storage. As a convenience, however, Glib::Object provides fallbacks for GET_PROPERTY and SET_PROPERTY which use the property nicknames as hash keys in the object variable for storage. <p>Additionally, you may specify ParamSpecs as a describing hash instead of as an object; this form allows you to supply explicit getter and setter methods which override GET_PROPERY and SET_PROPERTY. The getter and setter are both optional in the hash form. For example:</p>  <pre>   Glib::Type-&gt;register_object ('Glib::Object', 'Foo',
      properties =&gt; [
         # specified normally
         Glib::ParamSpec-&gt;string (...),
         # specified explicitly
         {
            pspec =&gt; Glib::ParamSpec-&gt;int (...),
            set =&gt; sub {
               my ($object, $newval) = @_;
               ...
            },
            get =&gt; sub {
               my ($object) = @_;
               ...
               return $val;
            },
         },
      ]
   );
    </pre> <p>You can mix the two declaration styles as you like. If you have individual &quot;get_foo&quot; / &quot;set_foo&quot; methods with the operative code for a property then the &quot;get&quot;/&quot;set&quot; form is a handy way to go straight to that.</p> </dd> 
<dt>interfaces =&gt; ARRAYREF</dt> 
<dd>Array of interface package names that the new object implements. Interfaces are the GObject way of doing multiple inheritance, thus, in Perl, the package names will be prepended to @ISA and certain inheritable and overrideable ALLCAPS methods will automatically be called whenever needed. Which methods exactly depends on the interface -- Gtk2::CellEditable for example uses START_EDITING, EDITING_DONE, and REMOVE_WIDGET.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
