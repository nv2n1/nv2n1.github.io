---
title: "valac-0-26(1)"
name: "valac-0-26"
section: "1"
letter: "v"
url: "/docs/linux/man/1-valac-0-26/"
description: "valac – compiler that translates Vala source code into C source and header files"
---

<p>valac &#8211; compiler that translates Vala source code into C source and header files</p>
<h2>Synopsis</h2>
<p><code>valac</code> [<i>OPTION</i>]&#8230; [<i>FILE</i>]&#8230;</p>
<h2>Description</h2>
<p>Vala is a new programming language that aims to bring modern programming language features to GNOME developers without imposing any additional runtime requirements and without using a different ABI compared to applications and libraries written in C. </p>
<p> valac, the Vala compiler, is a self-hosting compiler that translates Vala source code into C source and header files. It uses the GObject type system to create classes and interfaces declared in the Vala source code.</p>
<h2>Options</h2>
<dl COMPACT>
<dt><code>--help</code></dt>
<dt><code>--vapidir=</code><i>DIRECTORY</i>&#8230;</dt>
<dd>Look for package bindings in <i>DIRECTORY</i></dd>
<dt><code>--girdir=</code><i>DIRECTORY</i>&#8230;</dt>
<dd>Look for .gir files in <i>DIRECTORY</i></dd>
<dt><code>--metadatadir=</code><i>DIRECTORY</i>&#8230;</dt>
<dd>Look for GIR .metadata files in <i>DIRECTORY</i></dd>
<dt><code>--pkg=</code><i>PACKAGE</i>&#8230;</dt>
<dd>Include binding for <i>PACKAGE</i></dd>
<dt><code>--vapi=</code><i>FILE</i></dt>
<dd>Output VAPI file name</dd>
<dt><code>--library=</code><i>NAME</i></dt>
<dd>Library name</dd>
<dt><code>--gir=</code><i>NAME</i>&#8211;<i>VERSION</i>.gir</dt>
<dd>GObject-Introspection repository file name</dd>
<dt><code>--gresources=</code><i>FILE</i>&#8230;</dt>
<dd>GResources XML file name</dd>
<dt><code>-b, --basedir=</code><i>DIRECTORY</i></dt>
<dd>Base source directory</dd>
<dt><code>-d, --directory=</code><i>DIRECTORY</i></dt>
<dd>Output directory</dd>
<dt><code>--version</code></dt>
<dd>Display version number</dd>
<dt><code>--api-version</code></dt>
<dd>Display API version number</dd>
<dt><code>-C, --ccode</code></dt>
<dd>Output C code</dd>
<dt><code>-H, --header=</code><i>FILE</i></dt>
<dd>Output C header file</dd>
<dt><code>--use-header</code></dt>
<dd>Use C header file</dd>
<dt><code>--includedir=</code><i>DIRECTORY</i></dt>
<dd>Directory used to include the C header file</dd>
<dt><code>-h, --internal-header=</code><i>FILE</i></dt>
<dd>Output internal C header file</dd>
<dt><code>--internal-vapi=</code><i>FILE</i></dt>
<dd>Output vapi with internal api</dd>
<dt><code>--symbols=</code><i>FILE</i></dt>
<dd>Output symbols file</dd>
<dt><code>-c, --compile</code></dt>
<dd>Compile but do not link</dd>
<dt><code>-o, --output=</code><i>FILE</i></dt>
<dd>Place output in file <i>FILE</i></dd>
<dt><code>-g, --debug</code></dt>
<dd>Produce debug information</dd>
<dt><code>--thread</code></dt>
<dd>Enable multithreading support</dd>
<dt><code>--enable-mem-profiler</code></dt>
<dd>Enable GLib memory profiler</dd>
<dt><code>-D, --define=SYMBOL&#8230;</code></dt>
<dd>Define SYMBOL</dd>
<dt><code>--main=SYMBOL&#8230;</code></dt>
<dd>Use SYMBOL as entry point</dd>
<dt><code>--nostdpkg</code></dt>
<dd>Do not include standard packages</dd>
<dt><code>--disable-assert</code></dt>
<dd>Disable assertions</dd>
<dt><code>--enable-checking</code></dt>
<dd>Enable additional run-time checks</dd>
<dt><code>--enable-deprecated</code></dt>
<dd>Enable deprecated features</dd>
<dt><code>--enable-experimental</code></dt>
<dd>Enable experimental features</dd>
<dt><code>--disable-warnings</code></dt>
<dd>Disable warnings</dd>
<dt><code>--fatal-warnings</code></dt>
<dd>Treat warnings as fatal</dd>
<dt><code>--enable-experimental-non-null</code></dt>
<dd>Enable experimental enhancements for non-null types</dd>
<dt><code>--cc=</code><i>COMMAND</i></dt>
<dd>Use <i>COMMAND</i> as C compiler command</dd>
<dt><code>-X, --Xcc=</code><i>OPTION</i>&#8230;</dt>
<dd>Pass <i>OPTION</i>. to the C compiler</dd>
<dt><code>--dump-tree=</code><i>FILE</i></dt>
<dd>Write code tree to <i>FILE</i></dd>
<dt><code>--save-temps</code></dt>
<dd>Keep temporary files</dd>
<dt><code>--profile=</code><i>PROFILE</i></dt>
<dd>Use the given profile instead of the default</dd>
<dt><code>-q, --quiet</code></dt>
<dd>Do not print messages to the console</dd>
<dt><code>-v, --verbose</code></dt>
<dd>Print additional messages to the console</dd>
<dt><code>--target-glib=</code><i>MAJOR</i>.<i>MINOR</i></dt>
<dd>Target version of glib for code generation</dd>
<dt><code>--enable-version-header</code></dt>
<dd>Write vala build version in generated files</dd>
<dt><code>--disable-version-header</code></dt>
<dd>Do not write vala build version in generated files</dd></dl>
<h2>Features</h2>
<p>Interfaces, properties, signals, foreach, lambda expressions, type inference for local variables, generics, non-null types, assisted memory management, exception handling</p>
<h2>Homepage And Bug Report</h2>
<p><a rel="nofollow" href="http://www.vala-project.org/">http://www.vala-project.org/</a></p>
<h2>Authors</h2>
<p>Jürg Billeter, Raffaele Sandrini. </p>
<p> Man page written to conform with Debian by Marc-Andre Lureau.</p>
