---
title: "Glib::Object::Introspection(3)"
name: "glib-object-introspection"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-object-introspection/"
description: "Glib::Object::Introspection – Dynamically create Perl language bindings"
---

<p>Glib::Object::Introspection – Dynamically create Perl language bindings</p> <h2>SYNOPSIS</h2>
<pre><code>  use Glib::Object::Introspection;
  Glib::Object::Introspection-&gt;setup(
    basename =&gt; 'Gtk',
    version =&gt; '3.0',
    package =&gt; 'Gtk3');
  # now GtkWindow, to mention just one example, is available as
  # Gtk3::Window, and you can call gtk_window_new as Gtk3::Window-&gt;new</code></pre><h2>ABSTRACT</h2>
<p>Glib::Object::Introspection uses the gobject-introspection and libffi projects to dynamically create Perl bindings for a wide variety of libraries. Examples include Gtk, webkit, libsoup and many more.</p> <h2>DESCRIPTION FOR LIBRARY USERS</h2>
<p>To allow Glib::Object::Introspection to create bindings for a library, the library must have installed a typelib file, for example &quot;$prefix/lib/girepository-1.0/Gtk-3.0.typelib&quot;. In your code you then simply call &quot;Glib::Object::Introspection-&gt;setup&quot; with the following key-value pairs to set everything up:</p>
<dl> 
<dt>basename =&gt; $basename</dt> 
<dd>The basename of the library that should be wrapped. If your typelib is called &quot;Gtk-3.0.typelib&quot;, then the basename is 'Gtk'.</dd> 
<dt>version =&gt; $version</dt> 
<dd>The particular version of the library that should be wrapped, in string form. For &quot;Gtk-3.0.typelib&quot;, it is '3.0'.</dd> 
<dt>package =&gt; $package</dt> 
<dd>The name of the Perl package where every class and method of the library should be rooted. If a library with basename 'Gtk' contains an class 'GtkWindow', and you pick as the package 'Gtk3', then that class will be available as 'Gtk3::Window'.</dd>
</dl>
<p>The Perl wrappers created by &quot;Glib::Object::Introspection&quot; follow the conventions of the Glib module and old hand-written bindings like Gtk2. You can use the included tool &quot;perli11ndoc&quot; to view the documentation of all installed libraries organized and displayed in accordance with these conventions. The guiding principles underlying the conventions are described in the following.</p> <h3>Namespaces and Objects</h3>
<p>The namespaces of the C libraries are mapped to Perl packages according to the &quot;package&quot; option specified, for example:</p>

<pre>  gtk_ =&gt; Gtk3
  gdk_ =&gt; Gtk3::Gdk
  gdk_pixbuf_ =&gt; Gtk3::Gdk::Pixbuf
  pango_ =&gt; Pango
</pre>
<p>Classes, interfaces and boxed and fundamental types get their own namespaces, in a way, as the concept of the GType is completely replaced in the Perl bindings by the Perl package name.</p>

<pre>  GtkButton =&gt; Gtk3::Button
  GdkPixbuf =&gt; Gtk3::Gdk::Pixbuf
  GtkScrolledWindow =&gt; Gtk3::ScrolledWindow
  PangoFontDescription =&gt; Pango::FontDescription
</pre>
<p>With this package mapping and Perl's built-in method lookup, the bindings can do object casting for you. This gives us a rather comfortably object-oriented syntax, using normal Perl object semantics:</p>

<pre>  in C:
    GtkWidget * b;
    b = gtk_check_button_new_with_mnemonic (&quot;_Something&quot;);
    gtk_toggle_button_set_active (GTK_TOGGLE_BUTTON (b), TRUE);
    gtk_widget_show (b);
  in Perl:
    my $b = Gtk3::CheckButton-&gt;new_with_mnemonic ('_Something');
    $b-&gt;set_active (1);
    $b-&gt;show;
</pre>
<p>You see from this that cast macros are not necessary and that you don't need to type namespace prefixes quite so often, so your code is a lot shorter.</p> <h3>Flags and Enums</h3>
<p>Flags and enum values are handled as strings, because it's much more readable than numbers, and because it's automagical thanks to the GType system. Values are referred to by their nicknames; basically, strip the common prefix, lower-case it, and optionally convert '_' to '-':</p>

<pre>  GTK_WINDOW_TOPLEVEL =&gt; 'toplevel'
  GTK_BUTTONS_OK_CANCEL =&gt; 'ok-cancel' (or 'ok_cancel')
</pre>
<p>Flags are a special case. You can't (sensibly) bitwise-or these string-constants, so you provide a reference to an array of them instead. Anonymous arrays are useful here, and an empty anonymous array is a simple way to say 'no flags'.</p>

<pre>  FOO_BAR_BAZ | FOO_BAR_QUU | FOO_BAR_QUUX =&gt; [qw/baz quu qux/]
  0 =&gt; []
</pre>
<p>In some cases you need to see if a bit is set in a bitfield; methods returning flags therefore return an overloaded object. See Glib for more details on which operations are allowed on these flag objects, but here is a quick example:</p>

<pre>  in C:
    /* event-&gt;state is a bitfield */
    if (event-&gt;state &amp; GDK_CONTROL_MASK) g_printerr (&quot;control was down\n&quot;);
  in Perl:
    # $event-&gt;state is a special object
    warn &quot;control was down\n&quot; if $event-&gt;state &amp; &quot;control-mask&quot;;
</pre>
<p>But this also works:</p>

<pre>  warn &quot;control was down\n&quot; if $event-&gt;state * &quot;control-mask&quot;;
  warn &quot;control was down\n&quot; if $event-&gt;state &gt;= &quot;control-mask&quot;;
  warn &quot;control and shift were down\n&quot;
                            if $event-&gt;state &gt;= [&quot;control-mask&quot;, &quot;shift-mask&quot;];
</pre> <h3>Memory Handling</h3>
<p>The functions for ref'ing and unref'ing objects and free'ing boxed structures are not even mapped to Perl, because it's all handled automagically by the bindings. Objects will be kept alive so long as you have a Perl scalar pointing to it or the object is referenced in another way, e.g. from a container.</p>
<p>The only thing you have to be careful about is the lifespan of non reference counted structures, which means most things derived from &quot;Glib::Boxed&quot;. If it comes from a signal callback it might be good only until you return, or if it's the insides of another object then it might be good only while that object lives. If in doubt you can &quot;copy&quot;. Structs from &quot;copy&quot; or &quot;new&quot; are yours and live as long as referred to from Perl.</p> <h3>Callbacks</h3>
<p>Use normal Perl callback/closure tricks with callbacks. The most common use you'll have for callbacks is with the Glib &quot;signal_connect&quot; method:</p>

<pre>  $widget-&gt;signal_connect (event =&gt; \&amp;event_handler, $user_data);
  $button-&gt;signal_connect (clicked =&gt; sub { warn &quot;hi!\n&quot; });
</pre>
<p>$user_data is optional, and with Perl closures you don't often need it (see &quot;Persistent variables with closures&quot; in perlsub).</p>
<p>The userdata is held in a scalar, initialized from what you give in &quot;signal_connect&quot; etc. It's passed to the callback in usual Perl &quot;call by reference&quot; style which means the callback can modify its last argument, ie. $_[-1], to modify the held userdata. This is a little subtle, but you can use it for some &quot;state&quot; associated with the connection.</p>

<pre>  $widget-&gt;signal_connect (activate =&gt; \&amp;my_func, 1);
  sub my_func {
    print &quot;activation count: $_[-1]\n&quot;;
    $_[-1] ++;
  }
</pre>
<p>Because the held userdata is a new scalar there's no change to the variable (etc.) you originally passed to &quot;signal_connect&quot;.</p>
<p>If you have a parent object in the userdata (or closure) you have to be careful about circular references preventing parent and child being destroyed. See &quot;Two-Phased Garbage Collection&quot; in perlobj about this generally. Toplevel widgets like &quot;Gtk3::Window&quot; always need an explicit &quot;$widget-&gt;destroy&quot; so their &quot;destroy&quot; signal is a good place to break circular references. But for other widgets it's usually friendliest to avoid circularities in the first place, either by using weak references in the userdata, or possibly locating a parent dynamically with &quot;$widget-&gt;get_ancestor&quot;.</p> <h3>Exception handling</h3>
<p>Anything that uses GError in C will &quot;croak&quot; on failure, setting $@ to a magical exception object, which is overloaded to print as the returned error message. The ideology here is that GError is to be used for runtime exceptions, and &quot;croak&quot; is how you do that in Perl. You can catch a croak very easily by wrapping the function in an eval:</p>

<pre>  eval {
    my $pixbuf = Gtk3::Gdk::Pixbuf-&gt;new_from_file ($filename);
    $image-&gt;set_from_pixbuf ($pixbuf);
  };
  if ($@) {
    print &quot;$@\n&quot;; # prints the possibly-localized error message
    if (Glib::Error::matches ($@, 'Gtk3::Gdk::Pixbuf::Error',
                                  'unknown-format')) {
      change_format_and_try_again ();
    } elsif (Glib::Error::matches ($@, 'Glib::File::Error', 'noent')) {
      change_source_dir_and_try_again ();
    } else {
      # don't know how to handle this
      die $@;
    }
  }
</pre>
<p>This has the added advantage of letting you bunch things together as you would with a try/throw/catch block in C++ -- you get cleaner code. By using Glib::Error exception objects, you don't have to rely on string matching on a possibly localized error message; you can match errors by explicit and predictable conditions. See Glib::Error for more information.</p> <h3>Output arguments, lists, hashes</h3>
<p>In C you can only return one value from a function, and it is a common practice to modify pointers passed in to simulate returning multiple values. In Perl, you can return lists; any functions which modify arguments are changed to return them instead.</p>
<p>Arguments and return values that have the types GList or GSList or which are C arrays of values will be converted to and from references to normal Perl arrays. The same holds for GHashTable and references to normal Perl hashes.</p> <h3>Object class functions</h3>
<p>Object class functions like &quot;Gtk3::WidgetClass::find_style_propery&quot; can be called either with a package name or with an instance of the package. For example:</p>

<pre>  Gtk3::WidgetClass::find_style_property ('Gtk3::Button', 'image-spacing')
  my $button = Gtk3::Button-&gt;new;
  Gtk3::WidgetClass::find_style_property ($button, 'image-spacing')
</pre> <h3>Overriding virtual functions</h3>
<p>When subclassing a gtk+ class or when implementing a gtk+ interface with Glib::Object::Subclass, you can override any virtual functions that the class has by simply defining sub routines with names obtained by capitalizing the original names of the virtual functions. So, for example, if you implement a custom subclass of &quot;Gtk3::CellRenderer&quot; and want to override its virtual function &quot;render&quot;, you provide a sub routine with the name &quot;RENDER&quot; in your package.</p>

<pre>  sub RENDER {
    my ($cell, $cr, $widget, $background_area, $cell_area, $flags) = @_;
    # do something
  }
</pre> <h2>DESCRIPTION FOR LIBRARY BINDING AUTHORS</h2> <h3>&quot;Glib::Object::Introspection-&gt;setup&quot;</h3>
<p>&quot;Glib::Object::Introspection-&gt;setup&quot; takes a few optional arguments that augment the generated API:</p>
<dl> 
<dt>search_path =&gt; $search_path</dt> 
<dd>A path that should be used when looking for typelibs. If you use typelibs from system directories, or if your environment contains a properly set &quot;GI_TYPELIB_PATH&quot; variable, then this should not be necessary.</dd> 
<dt>name_corrections =&gt; { auto_name =&gt; new_name, ... }</dt> 
<dd>A hash ref that is used to rename functions and methods. Use this if you don't like the automatically generated mapping for a function or method. For example, if &quot;g_file_hash&quot; is automatically represented as &quot;Glib::IO::file_hash&quot; but you want &quot;Glib::IO::File::hash&quot; then pass  <pre>  name_corrections =&gt; {
    'Glib::IO::file_hash' =&gt; 'Glib::IO::File::hash'
  }
    </pre> </dd> 
<dt>class_static_methods =&gt; [ function1, ... ]</dt> 
<dd>An array ref of function names that you want to be treated as class-static methods. That is, if you want be able to call &quot;Gtk3::Window::list_toplevels&quot; as &quot;Gtk3::Window-&gt;list_toplevels&quot;, then pass  <pre>  class_static_methods =&gt; [
    'Gtk3::Window::list_toplevels'
  ]
    </pre> <p>The function names refer to those after name corrections.</p> </dd> 
<dt>flatten_array_ref_return_for =&gt; [ function1, ... ]</dt> 
<dd>An array ref of function names that return an array ref that you want to be flattened so that they return plain lists. For example  <pre>  flatten_array_ref_return_for =&gt; [
    'Gtk3::Window::list_toplevels'
  ]
    </pre> <p>The function names refer to those after name corrections. Functions occurring in &quot;flatten_array_ref_return_for&quot; may also occur in &quot;class_static_methods&quot;.</p> </dd> 
<dt>handle_sentinel_boolean_for =&gt; [ function1, ... ]</dt> 
<dd>An array ref of function names that return multiple values, the first of which is to be interpreted as indicating whether the rest of the returned values are valid. This frequently occurs with functions that have out arguments; the boolean then indicates whether the out arguments have been written. With &quot;handle_sentinel_boolean_for&quot;, the first return value is taken to be the sentinel boolean. If it is true, the rest of the original return values will be returned, and otherwise an empty list will be returned.  <pre>  handle_sentinel_boolean_for =&gt; [
    'Gtk3::TreeSelection::get_selected'
  ]
    </pre> <p>The function names refer to those after name corrections. Functions occurring in &quot;handle_sentinel_boolean_for&quot; may also occur in &quot;class_static_methods&quot;.</p> </dd> 
<dt>use_generic_signal_marshaller_for =&gt; [ [package1, signal1, [arg_converter1]], ... ]</dt> 
<dd>Use an introspection-based generic signal marshaller for the signal &quot;signal1&quot; of type &quot;package1&quot;. If given, use the code reference &quot;arg_converter1&quot; to convert the arguments that are passed to the signal handler. In contrast to Glib's normal signal marshaller, the generic signal marshaller supports, among other things, pointer arrays and out arguments.</dd> 
<dt>reblessers =&gt; { package =&gt; \&amp;reblesser, ... }</dt> 
<dd>Tells G:O:I to invoke <i>reblesser</i> whenever a Perl object is created for an object of type <i>package</i>. Currently, this only applies to boxed unions. The reblesser gets passed the pre-created Perl object and needs to return the modified Perl object. For example:  <pre>  sub Gtk3::Gdk::Event::_rebless {
    my ($event) = @_;
    return bless $event, lookup_real_package_for ($event);
  }
    </pre> </dd>
</dl> <h3>&quot;Glib::Object::Introspection-&gt;invoke&quot;</h3>
<p>To invoke specific functions manually, you can use the low-level &quot;Glib::Object::Introspection-&gt;invoke&quot;.</p>

<pre>  Glib::Object::Introspection-&gt;invoke(
    $basename, $namespace, $function, @args)
</pre>
<ul> <li>$basename is the basename of a library, like 'Gtk'.</li> <li>$namespace refers to a namespace inside that library, like 'Window'. Use undef here if you want to call a library-global function.</li> <li>$function is the name of the function you want to invoke. It can also refer to the name of a constant.</li> <li>@args are the arguments that should be passed to the function. For a method, this should include the invocant. For a constructor, this should include the package name.</li>
</ul>
<p>&quot;Glib::Object::Introspection-&gt;invoke&quot; returns whatever the function being invoked returns.</p> <h3>Overrides</h3>
<p>To override the behavior of a specific function or method, create an appropriately named sub in the correct package and have it call &quot;Glib::Object::Introspection-&gt;invoke&quot;. Say you want to override &quot;Gtk3::Window::list_toplevels&quot;, then do this:</p>

<pre>  sub Gtk3::Window::list_toplevels {
    # ...do something...
    my $ref = Glib::Object::Introspection-&gt;invoke (
                'Gtk', 'Window', 'list_toplevels',
                @_);
    # ...do something...
    return wantarray ? @$ref : $ref-&gt;[$#$ref];
  }
</pre>
<p>The sub's name and package must be those after name corrections.</p> <h3>Converting a Perl variable to a GValue</h3>
<p>If you need to marshal into a GValue, then Glib::Object::Introspection cannot do this automatically because the type information is missing. If you do have this information in your module, however, you can use Glib::Object::Introspection::GValueWrapper to do the conversion. In the wrapper for a function that expects a GValue, do this:</p>

<pre>  ...
  my $type = ...; # somehow get the package name that
                  # corresponds to the correct GType
  my $wrapper =
    Glib::Object::Introspection::GValueWrapper-&gt;new ($type, $value);
  # now use Glib::Object::Introspection-&gt;invoke and
  # substitute $wrapper where you'd use $value
  ...
</pre>
<p>If you need to call a function that expects an already set-up GValue and modifies it, use &quot;get_value&quot; on the wrapper afterwards to obtain the value. For example:</p>

<pre>  my $wrapper =
    Glib::Object::Introspection::GValueWrapper-&gt;new ('Glib::Boolean', 0);
  $box-&gt;child_get_property ($label, 'expand', $gvalue);
  my $value = $gvalue-&gt;get_value
</pre> <h3>Handling raw enumerations and flags</h3>
<p>If you need to handle raw enumerations/flags or extendable enumerations for which more than the pre-defined values might be valid, then use &quot;Glib::Object::Introspection-&gt;convert_enum_to_sv&quot;, &quot;Glib::Object::Introspection-&gt;convert_sv_to_enum&quot;, &quot;Glib::Object::Introspection-&gt;convert_flags_to_sv&quot; and &quot;Glib::Object::Introspection-&gt;convert_sv_to_flags&quot;. They will raise an exception on unknown values; catching it then allows you to implement fallback behavior.</p>

<pre>  Glib::Object::Introspection-&gt;convert_enum_to_sv (package, enum_value)
  Glib::Object::Introspection-&gt;convert_sv_to_enum (package, sv)
  Glib::Object::Introspection-&gt;convert_flags_to_sv (package, flags_value)
  Glib::Object::Introspection-&gt;convert_sv_to_flags (package, sv)
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>perl-Glib: Glib</dt> 
 
<dt>gobject-introspection: &lt;https://gi.readthedocs.io/en/latest/&gt;</dt> 
 
<dt>libffi: &lt;http://sourceware.org/libffi/&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Emmanuele Bassi &lt;ebassi at gnome org&gt;</dt> 
 
<dt>muppet &lt;scott asofyet org&gt;</dt> 
 
<dt>Torsten Schönfeld &lt;kaffeetisch at gmx de&gt;</dt> 

</dl> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the Lesser General Public License (LGPL). For more information, see http://www.fsf.org/licenses/lgpl.txt</p>
