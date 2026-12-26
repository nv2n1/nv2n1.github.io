---

title: "glib-genmarshal(1)"
name: "glib-genmarshal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glib-genmarshal/"
description: "glib-genmarshal – C code marshaller generation utility for GLib closures"
---

<p>glib-genmarshal - C code marshaller generation utility for GLib closures</p> <h2>SYNOPSIS</h2>
<pre><code>glib-genmarshal [OPTION…] [FILE…]</code></pre><h2>DESCRIPTION</h2>
<p><b>glib-genmarshal</b> is a small utility that generates C code marshallers for callback functions of the GClosure mechanism in the GObject sublibrary of GLib. The marshaller functions have a standard signature, they get passed in the invoking closure, an array of value structures holding the callback function parameters and a value structure for the return value of the callback. The marshaller is then responsible to call the respective C code function of the closure with all the parameters on the stack and to collect its return value.</p>
<p><b>glib-genmarshal</b> takes a list of marshallers to generate as input. The marshaller list is either read from files passed as additional arguments on the command line; or from standard input, by using <b>-</b> as the input file.</p> <h3>MARSHALLER LIST FORMAT</h3>
<p>The marshaller lists are processed line by line, a line can contain a comment in the form of:</p> 
<pre># this is a comment
</pre>
<p>or a marshaller specification of the form:</p> 
<pre>RTYPE:PTYPE
RTYPE:PTYPE,PTYPE
RTYPE:PTYPE,PTYPE,PTYPE
…
</pre>
<p>The <b>RTYPE</b> part specifies the callback’s return type and the <b>PTYPE</b> instances right of the colon specify the callback’s parameter list, except for the first and the last arguments which are always pointers.</p> <h3>PARAMETER TYPES</h3>
<p>Currently, the following types are supported:</p>
<p><b>VOID</b></p> <p>Indicates no return type, or no extra parameters. If <b>VOID</b> is used as the parameter list, no additional parameters may be present.</p><p><b>BOOLEAN</b></p> <p>For boolean types (<b>gboolean</b>).</p><p><b>CHAR</b></p> <p>For signed char types (<b>gchar</b>).</p><p><b>UCHAR</b></p> <p>For unsigned char types (<b>guchar</b>).</p><p><b>INT</b></p> <p>For signed integer types (<b>gint</b>).</p><p><b>UINT</b></p> <p>For unsigned integer types (<b>guint</b>).</p><p><b>LONG</b></p> <p>For signed long integer types (<b>glong</b>).</p><p><b>ULONG</b></p> <p>For unsigned long integer types (<b>gulong</b>).</p><p><b>INT64</b></p> <p>For signed 64-bit integer types (<b>gint64</b>).</p><p><b>UINT64</b></p> <p>For unsigned 64-bit integer types (<b>guint64</b>).</p><p><b>ENUM</b></p> <p>For enumeration types (<b>gint</b>).</p><p><b>FLAGS</b></p> <p>For flag enumeration types (<b>guint</b>).</p><p><b>FLOAT</b></p> <p>For single-precision float types (<b>gfloat</b>).</p><p><b>DOUBLE</b></p> <p>For double-precision float types (<b>gdouble</b>).</p><p><b>STRING</b></p> <p>For string types (<b>gchar*</b>).</p><p><b>BOXED</b></p> <p>For boxed (anonymous but reference counted) types (<b>GBoxed*</b>).</p><p><b>PARAM</b></p> <p>For <b>GParamSpec</b> or derived types (<b>GParamSpec*</b>).</p><p><b>POINTER</b></p> <p>For anonymous pointer types (<b>gpointer</b>).</p><p><b>OBJECT</b></p> <p>For <b>GObject</b> or derived types (<b>GObject*</b>).</p><p><b>VARIANT</b></p> <p>For <b>GVariant</b> types (<b>GVariant*</b>).</p><p><b>NONE</b></p> <p>Deprecated alias for <b>VOID</b>.</p><p><b>BOOL</b></p> <p>Deprecated alias for <b>BOOLEAN</b>.</p><h2>OPTIONS</h2>
<p><b>--header</b></p> <p>Generate header file contents of the marshallers. This option is mutually exclusive with the <b>--body</b> option.</p><p><b>--body</b></p> <p>Generate C code file contents of the marshallers. This option is mutually exclusive with the <b>--header</b> option.</p><p><b>--prefix &lt;PREFIX&gt;</b></p> <p>Specify marshaller prefix. The default prefix is <b>g_cclosure_user_marshal</b>.</p><p><b>--skip-source</b></p> <p>Skip source location remarks in generated comments.</p><p><b>--stdinc</b></p> <p>Use the standard marshallers of the GObject library, and include <b>glib-object.h</b> in generated header files. This option is mutually exclusive with the <b>--nostdinc</b> option.</p><p><b>--nostdinc</b></p> <p>Do not use the standard marshallers of the GObject library, and skip the <b>glib-object.h</b> include directive in generated header files. This option is mutually exclusive with the <b>--stdinc</b> option.</p><p><b>--internal</b></p> <p>Mark generated functions as internal, using <b>G_GNUC_INTERNAL</b>.</p><p><b>-valist-marshallers</b></p> <p>Generate <b>valist</b> marshallers, for use with <b>g_signal_set_va_marshaller()</b>.</p><p><b>-v</b>, <b>--version</b></p> <p>Print version information and exit.</p><p><b>--g-fatal-warnings</b></p> <p>Make warnings fatal. That is, exit immediately once a warning occurs.</p><p><b>-h</b>, <b>--help</b></p> <p>Print brief help and exit.</p><p><b>--output &lt;FILE&gt;</b></p> <p>Write output to <b>FILE</b> instead of the standard output.</p><p><b>--prototypes</b></p> <p>Generate function prototypes before the function definition in the C source file, in order to avoid a <b>missing-prototypes</b> compiler warning. This option is only useful when using the <b>--body</b> option.</p><p><b>--pragma-once</b></p> <p>Use the <b>once</b> pragma instead of an old style header guard when generating the C header file. This option is only useful when using the <b>--header</b> option.</p><p><b>--include-header &lt;HEADER&gt;</b></p> <p>Adds a <b>#include</b> directive for the given file in the C source file. This option is only useful when using the <b>--body</b> option.</p><p><b>-D &lt;SYMBOL&gt;[=&lt;VALUE&gt;]</b></p> <p>Adds a <b>#define</b> C pre-processor directive for <b>SYMBOL</b> and its given <b>VALUE</b>, or <b>&quot;1&quot;</b> if the value is unset. You can use this option multiple times; if you do, all the symbols will be defined in the same order given on the command line, before the symbols undefined using the <b>-U</b> option. This option is only useful when using the <b>--body</b> option.</p><p><b>-U &lt;SYMBOL&gt;</b></p> <p>Adds a <b>#undef</b> C pre-processor directive to undefine the given <b>SYMBOL</b>. You can use this option multiple times; if you do, all the symbols will be undefined in the same order given on the command line, after the symbols defined using the <b>-D</b> option. This option is only useful when using the <b>--body</b> option.</p><p><b>--quiet</b></p> <p>Minimizes the output of <b>glib-genmarshal</b>, by printing only warnings and errors. This option is mutually exclusive with the <b>--verbose</b> option.</p><p><b>--verbose</b></p> <p>Increases the verbosity of <b>glib-genmarshal</b>, by printing debugging information. This option is mutually exclusive with the <b>--quiet</b> option.</p><h2>USING GLIB-GENMARSHAL WITH MESON</h2>
<p>Meson supports generating closure marshallers using <b>glib-genmarshal</b> out of the box in its <b>gnome</b> module.</p>
<p>In your <b>meson.build</b> file you will typically call the <b>gnome.genmarshal()</b> method with the source list of marshallers to generate:</p> 
<pre>gnome = import('gnome')
marshal_files = gnome.genmarshal('marshal',
  sources: 'marshal.list',
  internal: true,
)
</pre>
<p>The <b>marshal_files</b> variable will contain an array of two elements in the following order:</p> <ul> <li>a build target for the source file</li> <li>a build target for the header file</li>
</ul><p>You should use the returned objects to provide a dependency on every other build target that references the source or header file; for instance, if you are using the source to build a library:</p> 
<pre>mainlib = library('project',
  sources: project_sources + marshal_files,
  …
)
</pre>
<p>Additionally, if you are including the generated header file inside a build target that depends on the library you just built, you must ensure that the internal dependency includes the generated header as a required source file:</p> 
<pre>mainlib_dep = declare_dependency(sources: marshal_files[1], link_with: mainlib)
</pre>
<p>You should not include the generated source file as well, otherwise it will be built separately for every target that depends on it, causing build failures. To know more about why all this is required, please refer to the corresponding Meson FAQ entry &lt;https://mesonbuild.com/FAQ.html#how-do-i-tell-meson-that-my-sources-use-generated-headers&gt;.</p>
<p>For more information on how to use the method, see the Meson documentation &lt;https://mesonbuild.com/Gnome-module.html#gnomegenmarshal&gt; for <b>gnome.genmarshal()</b>.</p> <h2>USING GLIB-GENMARSHAL WITH AUTOTOOLS</h2>
<p>In order to use <b>glib-genmarshal</b> in your project when using Autotools as the build system, you will first need to modify your <b>configure.ac</b> file to ensure you find the appropriate command using <b>pkg-config</b>, similarly as to how you discover the compiler and linker flags for GLib:</p> 
<pre>PKG_PROG_PKG_CONFIG([0.28])
PKG_CHECK_VAR([GLIB_GENMARSHAL], [glib-2.0], [glib_genmarshal])
</pre>
<p>In your <b>Makefile.am</b> file you will typically need very simple rules to generate the C files needed for the build:</p> 
<pre>marshal.h: marshal.list
        $(AM_V_GEN)$(GLIB_GENMARSHAL) \
                --header \
                --output=$@ \
                $&lt;
marshal.c: marshal.list marshal.h
        $(AM_V_GEN)$(GLIB_GENMARSHAL) \
                --include-header=marshal.h \
                --body \
                --output=$@ \
                $&lt;
BUILT_SOURCES += marshal.h marshal.c
CLEANFILES += marshal.h marshal.c
EXTRA_DIST += marshal.list
</pre>
<p>In the example above, the first rule generates the header file and depends on a <b>marshal.list</b> file in order to regenerate the result in case the marshallers list is updated. The second rule generates the source file for the same <b>marshal.list</b>, and includes the file generated by the header rule.</p> <h2>EXAMPLE</h2>
<p>To generate marshallers for the following callback functions:</p> 
<pre>void   foo (gpointer data1,
            gpointer data2);
void   bar (gpointer data1,
            gint     param1,
            gpointer data2);
gfloat baz (gpointer data1,
            gboolean param1,
            guchar   param2,
            gpointer data2);
</pre>
<p>The <b>marshaller.list</b> file has to look like this:</p> 
<pre>VOID:VOID
VOID:INT
FLOAT:BOOLEAN,UCHAR
</pre>
<p>and you call <b>glib-genmarshal</b> like this:</p> 
<pre>glib-genmarshal --header marshaller.list &gt; marshaller.h
glib-genmarshal --body marshaller.list &gt; marshaller.c
</pre>
<p>The generated marshallers have the arguments encoded in their function name. For this particular list, they are:</p> 
<pre>g_cclosure_user_marshal_VOID__VOID(...),
g_cclosure_user_marshal_VOID__INT(...),
g_cclosure_user_marshal_FLOAT__BOOLEAN_UCHAR(...).
</pre>
<p>They can be used directly for GClosures or be passed in as the <b>GSignalCMarshaller c_marshaller</b> argument upon creation of signals:</p> 
<pre>GClosure *cc_foo, *cc_bar, *cc_baz;
cc_foo = g_cclosure_new (NULL, foo, NULL);
g_closure_set_marshal (cc_foo, g_cclosure_user_marshal_VOID__VOID);
cc_bar = g_cclosure_new (NULL, bar, NULL);
g_closure_set_marshal (cc_bar, g_cclosure_user_marshal_VOID__INT);
cc_baz = g_cclosure_new (NULL, baz, NULL);
g_closure_set_marshal (cc_baz, g_cclosure_user_marshal_FLOAT__BOOLEAN_UCHAR);
</pre>
<h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-glib-mkenums/">glib-mkenums</a>(1) &lt;man:<a href="/docs/linux/man/1-glib-mkenums/">glib-mkenums</a>(1)&gt;</p>
