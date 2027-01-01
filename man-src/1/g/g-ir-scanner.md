---

title: "g-ir-scanner(1)"
name: "g-ir-scanner"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-ir-scanner/"
description: "g-ir-scanner – Extracting C metadata from sources and headers"
---

<p>g-ir-scanner – Extracting C metadata from sources and headers</p> <h2>SYNOPSIS</h2>
<pre><code>g-ir-scanner [OPTION...] FILES...</code></pre><h2>DESCRIPTION</h2>
<p>g-ir-scanner is a tool which generates GIR XML files by parsing headers and introspecting GObject based libraries. It is usually invoked during the normal build step for a project and the information is saved to disk and later installed, so that language bindings and other applications can use it. Header files and source files are passed in as arguments on the command line. The suffix determines whether a file be treated as a source file (.c) or a header file (.h). Currently only C based libraries are supported by the scanner.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--quiet</b></dt> 
<dd>If passed, do not print details of normal operation.</dd> 
<dt><b>--warn-all</b></dt> 
<dd>Display warnings for public API which is not introspectable.</dd> 
<dt><b>--warn-error</b></dt> 
<dd>Make warnings be fatal errors.</dd> 
<dt><b>--strict</b></dt> 
<dd>Display warnings for strict introspectable API.</dd> 
<dt><b>--format<b>=</b></b><i><b>FORMAT</b></i></dt> 
<dd>This parameters decides which the resulting format will be used. The default value is gir.</dd> 
<dt><b>--include<b>=</b></b><i><b>NAME</b></i></dt> 
<dd>Add the specified introspection dependency to the scanned namespace. NAME is of the form NAMESPACE-VERSION, like Gtk-3.0.</dd> 
<dt><b>--include-uninstalled<b>=</b></b><i><b>PATH</b></i></dt> 
<dd>Add the specified introspection dependency to the scanned namespace. This differs from <b>--include</b> in that it takes a file path, and does not process the pkg-config dependencies (since they may not be installed yet).</dd> 
<dt><b>--add-include-path<b>=</b></b><i><b>PATH</b></i></dt> 
<dd>Add a directory to the path which the scanner uses to find GIR files. Can be used multiple times to specify multiple directories</dd> 
<dt><b>-i<b>,</b><b></b></b><i><b>--library</b><b>=</b></i><b><b>LIBRARY</b></b></dt> 
<dd>Specifies a library that will be introspected. This means that the *_get_type() functions in it will be called for GObject data types. The name of the library should not contain the leading lib prefix nor the ending shared library suffix.</dd> 
<dt><b>-L<b>,</b><b></b></b><i><b>--library-path</b><b>=</b></i><b><b>PATH</b></b></dt> 
<dd>Include this directory when searching for a library. This option can be specified multiple times to include more than one directory to look for libraries in.</dd> 
<dt><b>-I<b></b></b><i><b>directory</b></i></dt> 
<dd>Include this directory in the list of directories to be searched for header files. You need to pass to the scanner all the directories you'd normally pass to the compiler when using the specified source files.</dd> 
<dt><b>--c-include<b>=</b></b><i><b>C_INCLUDES</b></i></dt> 
<dd>Headers which should be included in C programs. This option can be specified multiple times to include more than one header.</dd> 
<dt><b>-n<b>,</b><b></b></b><i><b>--namespace</b><b>=</b></i><b><b>NAME</b></b></dt> 
<dd>The namespace name. This name should be capitalized, eg the first letter should be upper case. Examples: Gtk, Clutter, WebKit.</dd> 
<dt><b>--no-libtool</b></dt> 
<dd>Disable usage of libtool for compiling stub introspection binary. Use this if your build system does not require libtool.</dd> 
<dt><b>--libtool</b></dt> 
<dd>Full path to libtool executable. Typically used for Automake systems.</dd> 
<dt><b>--nsversion<b>=</b></b><i><b>VERSION</b></i></dt> 
<dd>The namespace version. For instance 1.0. This is usually the platform version, eg 2.0 for Gtk+, not 2.12.7.</dd> 
<dt><b>-p<b>,</b><b></b></b><i><b>--program</b><b>=</b></i><b><b>PROGRAM</b></b></dt> 
<dd>Specifies a binary that will be introspected. This means that the *_get_type() functions in it will be called for GObject data types. The binary must be modified to take a <b>--introspect-dump=</b> option, and to pass the argument to this function to g_irepository_dump.</dd> 
<dt><b>--program-arg<b>=</b></b><i><b>ARG</b></i></dt> 
<dd>Additional argument to pass to program for introspection.</dd> 
<dt><b>--identifier-prefix<b>=</b></b><i><b>PREFIX</b></i></dt> 
<dd>This option may be specified multiple times. Each one gives a prefix that will be stripped from all C identifiers. If none specified, the namespace will be used. Eg, an identifier prefix of Foo will export the identifier typdef struct _FooBar FooBar; as Foo.Bar.</dd> 
<dt><b>--symbol-prefix<b>=</b></b><i><b>PREFIX</b></i></dt> 
<dd>This option may be specified multiple times. Each one gives a prefix that will be stripped from all C symbols. Eg, an symbol prefix of foo will export the symbol foo_bar_do_something as Foo.Bar.do_something.</dd> 
<dt><b>--accept-unprefixed</b></dt> 
<dd>If specified, the scanner will accept identifiers and symbols which do not match the namespace prefix. Try to avoid using this if possible.</dd> 
<dt><b>--output<b>=</b></b><i><b>FILENAME</b></i></dt> 
<dd>Name of the file to output. Normally namespace + format extension. Eg, GLib-2.0.gir.</dd> 
<dt><b>--pkg<b>=</b></b><i><b>PACKAGE</b></i></dt> 
<dd>List of pkg-config packages to get compiler and linker flags from. This option can be specified multiple times to include flags from several pkg-config packages.</dd> 
<dt><b>--pkg-export<b>=</b></b><i><b>PACKAGE</b></i></dt> 
<dd>List of pkg-config packages that are provided by the generated gir. This option can be specified multiple times if the gir provides more packages. If not specified, the packages specified with <b>--pkg=</b> will be used.</dd> 
<dt><b>--compiler<b>=</b></b><i><b>COMPILER</b></i></dt> 
<dd>The C compiler to be used internally by g-ir-scanner when introspecting the run time type information, like properties, signals, ancestors, and implemented interfaces. It has the same semantics as the <b>CC</b> environment variable.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Be verbose, include some debugging information.</dd>
</dl><h2>ENVIRONMENT VARIABLES</h2>
<p>The g-ir-scanner uses the <b>XDG_DATA_DIRS</b> variable to check for dirs, the girs are located in <b>XDG_DATA_DIRS/gir-1.0</b>. It is normally set on a distribution so you shouldn't need to set it yourself.</p>
<p>The variable <b>GI_SCANNER_DISABLE_CACHE</b> ensures that the scanner will not write cache data to <b>$HOME</b>.</p>
<p>The variable <b>GI_SCANNER_DEBUG</b> can be used to debug issues in the build-system that involve g-ir-scanner. When it is set to <b>save-temps</b>, then g-ir-scanner will not remove temporary files and directories after it terminates.</p>
<p>The variable <b>GI_HOST_OS</b> can be used to control the OS name on the host that runs the scanner. It has the same semantics as the Python <b>os.name</b> property.</p>
<p>The variable <b>GI_CROSS_LAUNCHER</b> can be used to wrap the GType introspection binary generated by g-ir-scanner before executing it. It is useful when generating introspection data in a cross-compilation environment.</p> <h2>BUGS</h2>
<p>Report bugs at <i>https://gitlab.gnome.org/GNOME/gobject-introspection/issues</i></p> <h2>HOMEPAGE AND CONTACT</h2>
<p><i>https://gi.readthedocs.io/</i></p> <h2>AUTHORS</h2>
<p>Johan Dahlin</p>
