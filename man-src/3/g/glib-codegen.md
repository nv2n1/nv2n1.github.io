---
title: "Glib::CodeGen(3)"
name: "glib-codegen"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-codegen/"
description: "Glib::CodeGen – code generation utilities for Glib-based bindings."
---

<p>Glib::CodeGen – code generation utilities for Glib-based bindings.</p> <h2>SYNOPSIS</h2>
<pre><code> # usually in Makefile.PL
 use Glib::CodeGen;
 # most common, use all defaults
 Glib::CodeGen-&gt;parse_maps ('myprefix');
 Glib::CodeGen-&gt;write_boot;
 # more exotic, change everything
 Glib::CodeGen-&gt;parse_maps ('foo',
                            input =&gt; 'foo.maps',
                            header =&gt; 'foo-autogen.h',
                            typemap =&gt; 'foo.typemap',
                            register =&gt; 'register-foo.xsh');
 Glib::CodeGen-&gt;write_boot (filename =&gt; 'bootfoo.xsh',
                            glob =&gt; 'Foo*.xs',
                            ignore =&gt; '^(Foo|Foo::Bar)$');
 # add a custom type handler (rarely necessary)
 Glib::CodeGen-&gt;add_type_handler (FooType =&gt; \&amp;gen_foo_stuff);
 # (see the section EXTENDING TYPE SUPPORT for more info.)</code></pre><h2>DESCRIPTION</h2>
<p>This module packages some of the boilerplate code needed for performing code generation typically used by perl bindings for gobject-based libraries, using the Glib module as a base.</p>
<p>The default output filenames are in the subdirectory 'build', which usually will be present if you are using ExtUtils::Depends (as most Glib-based extensions probably should).</p> <h3>METHODS</h3>
<dl> 
<dt>Glib::CodeGen-&gt;write_boot;</dt> 
 
<dt>Glib::CodeGen-&gt;write_boot (KEY =&gt; VAL, ...)</dt> 
<dd>Many GObject-based libraries to be bound to perl will be too large to put in a single XS file; however, a single PM file typically only bootstraps one XS file's code. &quot;write_boot&quot; generates an XSH file to be included from the BOOT section of that one bootstrapped module, calling the boot code for all the other XS files in the project. <p>Options are passed to the function in a set of key/val pairs, and all options may default.</p>  <pre>  filename     the name of the output file to be created.
               the default is 'build/boot.xsh'.
  glob         a glob pattern that specifies the names of
               the xs files to scan for MODULE lines.
               the default is 'xs/*.xs'.
  xs_files     use this to supply an explicit list of file
               names (as an array reference) to use instead
               of a glob pattern.  the default is to use
               the glob pattern.
  ignore       regular expression matching any and all 
               module names which should be ignored, i.e.
               NOT included in the list of symbols to boot.
               this parameter is extremely important for
               avoiding infinite loops at startup; see the
               discussion for an explanation and rationale.
               the default is '^[^:]+$', or, any name that
               contains no colons, i.e., any toplevel
               package name.
    </pre> <p>This function performs a glob (using perl's builtin glob operator) on the pattern specified by the 'glob' option to retrieve a list of file names. It then scans each file in that list for lines matching the pattern &quot;^MODULE&quot; -- that is, the MODULE directive in an XS file. The module name is pulled out and matched against the regular expression specified by the ignore parameter. If this module is not to be ignored, we next check to see if the name has been seen. If not, the name will be converted to a boot symbol (basically, s/:/_/ and prepend &quot;boot_&quot;) and this symbol will be added to a call to GPERL_CALL_BOOT in the generated file; it is then marked as seen so we don't call it again.</p> <p>What is this all about, you ask? In order to bind an XSub to perl, the C function must be registered with the interpreter. This is the function of the &quot;boot&quot; code, which is typically called in the bootstrapping process. However, when multiple XS files are used with only one PM file, some other mechanism must call the boot code from each XS file before any of the function therein will be available.</p> <p>A typical setup for a multiple-XS, single-PM module will be to call the various bits of boot code from the BOOT: section of the toplevel module's XS file.</p> <p>To use Gtk2 as an example, when you do 'use Gtk2', Gtk2.pm calls bootstrap on Gtk2, which calls the C function boot_Gtk2. This function calls the boot symbols for all the other xs files in the module. The distinction is that the toplevel module, Gtk2, has no colons in its name.</p> <p>&quot;xsubpp&quot; generates the boot function's name by replacing the colons in the MODULE name with underscores and prepending &quot;boot_&quot;. We need to be careful not to include the boot code for the bootstrapped module, (say Toplevel, or Gtk2, or whatever) because the bootstrap code in Toplevel.pm will call boot_Toplevel when loaded, and boot_Toplevel should actually include the file we are creating here.</p> <p>The default value for the ignore parameter ignores any name not containing colons, because it is assumed that this will be a toplevel module, and any other packages/modules it boots will be <i>below</i> this namespace, i.e., they will contain colons. This assumption holds true for Gtk2 and Gnome2, but obviously fails for something like Gnome2::Canvas. To boot that module properly, you must use a regular expression such as &quot;^Gnome2::Canvas$&quot;.</p> <p>Note that you can, of course, match more than just one name, e.g. &quot;^(Foo|Foo::Bar)$&quot;, if you wanted to have Foo::Bar be included in the same dynamically loaded object but only be booted when absolutely necessary. (If you get that to work, more power to you.)</p> <p>Also, since this code scans for ^MODULE, you must comment the MODULE section out with leading # marks if you want to hide it from &quot;write_boot&quot;.</p> </dd> 
<dt>Glib::CodeGen-&gt;parse_maps (PREFIX, [KEY =&gt; VAL, ...])</dt> 
<dd>Convention within Glib/Gtk2 and friends is to use preprocessor macros in the style of SvMyType and newSVMyType to get values in and out of perl, and to use those same macros from both hand-written code as well as the typemaps. However, if you have a lot of types in your library (such as the nearly 200 types in Gtk+ 2.x), then writing those macros becomes incredibly tedious, especially so when you factor in all of the variants and such. <p>So, this function can turn a flat file containing terse descriptions of the types into a header containing all the cast macros, a typemap file using them, and an XSH file containing the proper code to register each of those types (to be included by your module's BOOT code).</p> <p>The <i>PREFIX</i> is mandatory, and is used in some of the resulting filenames, You can also override the defaults by providing key=&gt;val pairs:</p>  <pre>  input    input file name.  default is 'maps'.  if this
           key's value is an array reference, all the
           filenames in the array will be scanned.
  header   name of the header file to create, default is
           build/$prefix-autogen.h
  typemap  name of the typemap file to create, default is
           build/$prefix.typemap
  register name of the xsh file to contain all of the 
           type registrations, default is build/register.xsh
    </pre> <p>the maps file is a table of type descriptions, one per line, with fields separated by whitespace. the fields should be:</p>  <pre>  TYPE macro    e.g., GTK_TYPE_WIDGET 
  class name    e.g. GtkWidget, name of the C type
  base type     one of GObject, GBoxed, GEnum, GFlags.
                To support other base types, see 
                EXTENDING TYPE SUPPORT for info on
                on how to add a custom type handler.
  package       name of the perl package to which this
                class name should be mapped, e.g.
                Gtk2::Widget
    </pre> <p>As a special case, you can also use this same format to register error domains; in this case two of the four columns take on slightly different meanings:</p>  <pre>  domain macro     e.g., GDK_PIXBUF_ERROR
  enum type macro  e.g., GDK_TYPE_PIXBUF_ERROR
  base type        GError
  package          name of the Perl package to which this
                   class name should be mapped, e.g.,
                   Gtk2::Gdk::Pixbuf::Error.
    </pre> </dd>
</dl> <h2>EXTENDING TYPE SUPPORT</h2>
<p>&quot;parse_maps&quot; uses the base type entry in each maps record to decide how to generate output for that type. In the base module, type support is included for the base types provided by Glib. It is easy to add support for your own types, by merely adding a type handler. This type handler will call utility functions to add typemaps, BOOT lines, and header lines.</p>
<dl> 
<dt>Glib::CodeGen-&gt;add_type_handler ($base_type =&gt; $handler)</dt> 

</dl> <dl> 
<dt>$base_type (string) C name of the base type to handle.</dt> 
 
<dt>$handler (subroutine) Callback used to handle this type.</dt> 

</dl> <p>Use <i>$handler</i><i></i> to generate output for records whose base type is <i></i><i>$base_type</i><i></i>. <i></i><i>$base_type</i><i></i> is the C type name as found in the third column of a maps file entry.</p>
<p><i>$handler</i><i></i> will be called with the (possibly preprocessed) contents of the current maps file record, and should call the &quot;add_typemap&quot;, &quot;add_register&quot;, and &quot;add_header&quot; functions to set up the necessary C/XS glue for that type.</p>
<p>For example:</p>

<pre>  Glib::CodeGen-&gt;add_type_handler (CoolThing =&gt; sub {
      my ($typemacro, $classname, $base, $package) = @_;
      
      # $typemacro is the C type macro, like COOL_TYPE_THING.
      # $classname is the actual C type name, like CoolFooThing.
      # $base is the C name of the base type.  If CoolFooThing
      #     isa CoolThing, $base will be CoolThing.  This
      #     parameter is useful when using the same type handler
      #     for multiple base types.
      # $package is the package name that corresponds to
      #     $classname, as specified in the maps file.
      
      ...
  });
</pre> <dl> 
<dt>add_typemap $type, $typemap [, $input, $output]</dt> 
<dd>Add a typemap entry for $type, named $typemap. If <i>$input</i><i></i> and/or <i></i><i>$output</i><i></i> are defined, their text will be used as the &quot;INPUT&quot; and/or &quot;OUTPUT&quot; typemap implementations (respectively) for <i></i><i>$typemap</i><i></i>. Note that in general, you'll use &quot;T_GPERL_GENERIC_WRAPPER&quot; or some other existing typemap for <i></i><i>$typemap</i><i></i>, so <i></i><i>$input</i><i></i> and <i></i><i>$output</i><i></i> are very rarely used. <p>Example:</p>  <pre>  # map $classname pointers and all their variants to the generic
  # wrapper typemap.
  add_typemap &quot;$classname *&quot;, &quot;T_GPERL_GENERIC_WRAPPER&quot;;
  add_typemap &quot;const $classname *&quot;, &quot;T_GPERL_GENERIC_WRAPPER&quot;;
  add_typemap &quot;$classname\_ornull *&quot;, &quot;T_GPERL_GENERIC_WRAPPER&quot;;
  add_typemap &quot;const $classname\_ornull *&quot;, &quot;T_GPERL_GENERIC_WRAPPER&quot;;
  add_typemap &quot;$classname\_own *&quot;, &quot;T_GPERL_GENERIC_WRAPPER&quot;;
  add_typemap &quot;$classname\_copy *&quot;, &quot;T_GPERL_GENERIC_WRAPPER&quot;;
  add_typemap &quot;$classname\_own_ornull *&quot;, &quot;T_GPERL_GENERIC_WRAPPER&quot;;
  # custom code for an int-like enum:
  add_typemap $class =&gt; T_FOO,
              &quot;\$var = foo_unwrap (\$arg);&quot;, # input
              &quot;\$arg = foo_wrap (\$var);&quot;; # output
    </pre> </dd> 
<dt>add_register $text</dt> 
<dd>Add <i>$text</i><i></i> to the generated &quot;register.xsh&quot;. This is usually used for registering types with the bindings, e.g.:  <pre>   add_register &quot;#ifdef $typemacro\n&quot;
          . &quot;gperl_register_object ($typemacro, \&quot;$package\&quot;);\n&quot;
          . &quot;#endif /* $typemacro */&quot;;
    </pre> </dd> 
<dt>add_header $text</dt> 
<dd>Add <i>$text</i><i></i> to the generated C header. You'll put variant typedefs and wrap/unwrap macros in the header, and will usually want to wrap the declarations in &quot;#ifdef $typemacro&quot; for safety.</dd>
</dl> <h2>BUGS</h2>
<p>GInterfaces are mostly just ignored.</p>
<p>The code is ugly.</p> <h2>AUTHOR</h2>
<p>muppet &lt;scott at asofyet dot org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2005, 2013 by the gtk2-perl team (see the file AUTHORS for the full list)</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Library General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU Library General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
