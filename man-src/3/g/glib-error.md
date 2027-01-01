---
title: "Glib::Error(3)"
name: "glib-error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-error/"
description: "Glib::Error – Exception Objects based on GError"
---

<p>Glib::Error – Exception Objects based on GError</p> <h2>SYNOPSIS</h2>
<pre><code>  eval {
     my $pixbuf = Gtk2::Gdk::Pixbuf-&gt;new_from_file ($filename);
     $image-&gt;set_from_pixbuf ($pixbuf);
  };
  if ($@) {
     print "$@\n";
     if (Glib::Error::matches ($@, 'Gtk2::Gdk::Pixbuf::Error',
                                   'unknown-format')) {
        change_format_and_try_again ();
     } elsif (Glib::Error::matches ($@, 'Glib::File::Error', 'noent')) {
        change_source_dir_and_try_again ();
     } else {
        # don't know how to handle this
        die $@;
     }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Gtk2-Perl translates GLib's GError runtime errors into Perl exceptions, by creating exception objects based on Glib::Error. Glib::Error overloads the stringification operator, so a Glib::Error object will act like a string if used with <b>print()</b> or <b>warn()</b>, so most code using $@ will not even know the difference.</p>
<p>The point of having exception objects, however, is that the error messages in GErrors are often localized with NLS translation. Thus, it's not good for your code to attempt to handle errors by string matching on the the error message. Glib::Error provides a way to get to the deterministic error code.</p>
<p>You will typically deal with objects that inherit from Glib::Error, such as Glib::Convert::Error, Glib::File::Error, Gtk2::Gdk::Pixbuf::Error, etc; these classes are provided by the libraries that define the error domains. However, it is possible to get a base Glib::Error when the bindings encounter an unknown or unbound error domain. The interface used here degrades nicely in such a situation, but in general you should submit a bug report to the binding maintainer if you get such an exception.</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Glib::Error
</pre> <h2>METHODS</h2> <h3>scalar = Glib::Error::new ($class, $code, $message)</h3> <h3>scalar = $class-&gt;<b>new</b> ($code, $message)</h3>
<ul> <li>$code (Glib::Enum) an enumeration value, depends on <i>$class</i><i></i></li> <li>$message (string)</li>
</ul>
<p>Create a new exception object of type <i>$class</i><i></i>, where <i></i><i>$class</i><i></i> is associated with a GError domain. <i></i><i>$code</i><i></i> should be a value from the enumeration type associated with this error domain. <i></i><i>$message</i><i></i> can be anything you like, but should explain what happened from the point of view of a user.</p> <h3>integer = $error-&gt;<b>code</b></h3>
<p>This is the numeric error code. Normally, you'll want to use &quot;value&quot; instead, for readability.</p> <h3>string = $error-&gt;<b>domain</b></h3>
<p>The error domain. You normally do not need this, as the object will be blessed into a corresponding class.</p> <h3>string = $error-&gt;<b>location</b></h3>
<p>The source line and file closest to the emission of the exception, in the same format that you'd get from <b>croak()</b> or <b>die()</b>.</p>
<p>If there's non-ascii characters in the filename Perl leaves them as raw bytes, so you may have to put the string through Glib::filename_display_name for a wide-char form.</p> <h3>boolean = $error-&gt;<b>matches</b> ($domain, $code)</h3>
<ul> <li>$domain (string)</li> <li>$code (scalar)</li>
</ul>
<p>Returns true if the exception in <i>$error</i><i></i> matches the given <i></i><i>$domain</i><i></i> and <i></i><i>$code</i><i></i>. <i></i><i>$domain</i><i></i> may be a class name or domain quark (that is, the real string used in C). <i></i><i>$code</i><i></i> may be an integer value or an enum nickname; the enum type depends on the value of <i></i><i>$domain</i><i></i>.</p> <h3>string = $error-&gt;<b>message</b></h3>
<p>The error message. This may be localized, as it is intended to be shown to a user.</p> <h3>Glib::Error::register ($package, $enum_package)</h3>
<ul> <li>$package (string) class name to register as a Glib::Error.</li> <li>$enum_package (string) class name of the enum type to use for this domain's error codes.</li>
</ul>
<p>Register a new error domain. Glib::Error will be added @<i>package</i>::ISA for you. <i>enum_package</i> must be a valid Glib::Enum type, either from a C library or registered with &quot;Glib::Type::register_enum&quot;. After registering an error domain, you can create or throw exceptions of this type.</p> <h3>scalar = Glib::Error::throw ($class, $code, $message)</h3> <h3>scalar = $class-&gt;<b>throw</b> ($code, $message)</h3>
<ul> <li>$code (Glib::Enum) an enumeration value, depends on <i>$class</i><i></i></li> <li>$message (string)</li>
</ul>
<p>Throw an exception with a Glib::Error exception object. Equivalent to &quot;croak (Glib::Error::new ($class, $code, $message));&quot;.</p> <h3>string = $error-&gt;<b>value</b></h3>
<p>The enumeration value nickname of the integer value in &quot;$error-&gt;code&quot;, according to this error domain. This will not be available if the error object is a base Glib::Error, because the bindings will have no idea how to get to the correct nickname.</p> <h2>SEE ALSO</h2>
<p>Glib, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
