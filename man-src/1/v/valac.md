---
title: "valac(1)"
name: "valac"
section: "1"
letter: "v"
url: "/docs/linux/man/1-valac/"
description: "valac – compiler that translates Vala source code into C source and header files"
---

<p>valac – compiler that translates Vala source code into C source and header files</p> <h2>SYNOPSIS</h2>
<pre><code>valac [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Vala is a programming language that aims to bring modern programming language features to GNOME developers without imposing any additional runtime requirements and without using a different ABI compared to applications and libraries written in C.</p>
<dl> 
<dt>valac, the Vala compiler, is a self-hosting compiler that translates</dt> 
<dd>Vala source code into C source and header files. It uses the GObject type system to create classes and interfaces declared in the Vala source code.</dd>
</dl> <h3>Usage:</h3>
<dl> 
 
<dd>valac [OPTION???] FILE... - Vala Compiler</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show help options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>--vapidir</b>=<i>DIRECTORY</i>...</dt> 
<dd>Look for package bindings in DIRECTORY</dd> 
<dt><b>--girdir</b>=<i>DIRECTORY</i>...</dt> 
<dd>Look for .gir files in DIRECTORY</dd> 
<dt><b>--metadatadir</b>=<i>DIRECTORY</i>...</dt> 
<dd>Look for GIR .metadata files in DIRECTORY</dd> 
<dt><b>--pkg</b>=<i>PACKAGE</i>...</dt> 
<dd>Include binding for PACKAGE</dd> 
<dt><b>--vapi</b>=<i>FILE</i></dt> 
<dd>Output VAPI file name</dd> 
<dt><b>--library</b>=<i>NAME</i></dt> 
<dd>Library name</dd> 
<dt><b>--shared-library</b>=<i>NAME</i></dt> 
<dd>Shared library name used in generated gir</dd> 
<dt><b>--gir</b>=<i>NAME-VERSION</i>.gir</dt> 
<dd>GObject-Introspection repository file name</dd> 
<dt><b>-b</b>, <b>--basedir</b>=<i>DIRECTORY</i></dt> 
<dd>Base source directory</dd> 
<dt><b>-d</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>Change output directory from current working directory</dd> 
<dt><b>--version</b></dt> 
<dd>Display version number</dd> 
<dt><b>--api-version</b></dt> 
<dd>Display API version number</dd> 
<dt><b>-C</b>, <b>--ccode</b></dt> 
<dd>Output C code</dd> 
<dt><b>-H</b>, <b>--header</b>=<i>FILE</i></dt> 
<dd>Output C header file</dd> 
<dt><b>--use-header</b></dt> 
<dd>Use C header file (DEPRECATED AND IGNORED)</dd> 
<dt><b>--includedir</b>=<i>DIRECTORY</i></dt> 
<dd>Directory used to include the C header file</dd> 
<dt><b>-h</b>, <b>--internal-header</b>=<i>FILE</i></dt> 
<dd>Output internal C header file</dd> 
<dt><b>--internal-vapi</b>=<i>FILE</i></dt> 
<dd>Output vapi with internal api</dd> 
<dt><b>--fast-vapi</b></dt> 
<dd>Output vapi without performing symbol resolution</dd> 
<dt><b>--use-fast-vapi</b></dt> 
<dd>Use <b>--fast-vapi</b> output during this compile</dd> 
<dt><b>--vapi-comments</b></dt> 
<dd>Include comments in generated vapi</dd> 
<dt><b>--deps</b></dt> 
<dd>Write make-style dependency information to this file</dd> 
<dt><b>--depfile</b></dt> 
<dd>Write make-style external dependency information for build systems to this file</dd> 
<dt><b>--list-sources</b></dt> 
<dd>Output a list of all source and binding files which are used</dd> 
<dt><b>--symbols</b>=<i>FILE</i></dt> 
<dd>Output symbols file</dd> 
<dt><b>-c</b>, <b>--compile</b></dt> 
<dd>Compile but do not link</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>Place output in file FILE</dd> 
<dt><b>-g</b>, <b>--debug</b></dt> 
<dd>Produce debug information</dd> 
<dt><b>--thread</b></dt> 
<dd>Enable multithreading support (DEPRECATED AND IGNORED)</dd> 
<dt><b>--enable-mem-profiler</b></dt> 
<dd>Enable GLib memory profiler</dd> 
<dt><b>-D</b>, <b>--define</b>=<i>SYMBOL</i>...</dt> 
<dd>Define SYMBOL</dd> 
<dt><b>--main</b>=<i>SYMBOL</i>...</dt> 
<dd>Use SYMBOL as entry point</dd> 
<dt><b>--nostdpkg</b></dt> 
<dd>Do not include standard packages</dd> 
<dt><b>--disable-assert</b></dt> 
<dd>Disable assertions</dd> 
<dt><b>--enable-checking</b></dt> 
<dd>Enable additional run-time checks</dd> 
<dt><b>--enable-deprecated</b></dt> 
<dd>Enable deprecated features</dd> 
<dt><b>--hide-internal</b></dt> 
<dd>Hide symbols marked as internal</dd> 
<dt><b>--enable-experimental</b></dt> 
<dd>Enable experimental features</dd> 
<dt><b>--disable-warnings</b></dt> 
<dd>Disable warnings</dd> 
<dt><b>--fatal-warnings</b></dt> 
<dd>Treat warnings as fatal</dd> 
<dt><b>--disable-since-check</b></dt> 
<dd>Do not check whether used symbols exist in local packages</dd> 
<dt><b>-k</b>, <b>--keep-going</b></dt> 
<dd>Continue as much as possible after an error</dd> 
<dt><b>--enable-experimental-non-null</b></dt> 
<dd>Enable experimental enhancements for non-null types</dd> 
<dt><b>--enable-gobject-tracing</b></dt> 
<dd>Enable GObject creation tracing</dd> 
<dt><b>--cc</b>=<i>COMMAND</i></dt> 
<dd>Use COMMAND as C compiler command</dd> 
<dt><b>-X</b>, <b>--Xcc</b>=<i>OPTION</i>...</dt> 
<dd>Pass OPTION to the C compiler</dd> 
<dt><b>--pkg-config</b>=<i>COMMAND</i></dt> 
<dd>Use COMMAND as pkg-config command</dd> 
<dt><b>--dump-tree</b>=<i>FILE</i></dt> 
<dd>Write code tree to FILE</dd> 
<dt><b>--save-temps</b></dt> 
<dd>Keep temporary files</dd> 
<dt><b>--profile</b>=<i>PROFILE</i></dt> 
<dd>Minimum runtime dependency: 'gobject' (default) or 'posix' (minimal libc)</dd>
</dl>
<p><i>gobject</i> enables GLib's GType runtime type system. The runtime environment will usually require libgobject and its small number of dependencies. <i>posix</i> removes the dependency on GLib and disables the runtime type system. The profile either generates alternative code or errors at compile time if a Vala language feature is used that requires the runtime type system. This is useful for writing code, for example, that targets microcontrollers or for extremely small system utilities or container images. The runtime environment will usually require a small subset of the ISO C standard library.</p>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print messages to the console</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print additional messages to the console</dd> 
<dt><b>--no-color</b></dt> 
<dd>Disable colored output, alias for <b>--color</b>=<i>never</i></dd> 
<dt><b>--color</b>=<i>WHEN</i></dt> 
<dd>Enable color output, options are 'always', 'never', or 'auto'</dd>
</dl>
<p>When no value is given <i>always</i> is implied. When neither <b>--color</b> or <b>--no-color</b> are declared then <b>--color</b>=<i>auto</i> is used where output is colored when stderr is a terminal.</p>
<dl> 
<dt><b>--target-glib=</b>'MAJOR.MINOR', or 'auto'</dt> 
<dd>Target version of glib for code generation</dd> 
<dt><b>--gresources</b>=<i>FILE</i>...</dt> 
<dd>XML of gresources</dd> 
<dt><b>--gresourcesdir</b>=<i>DIRECTORY</i>...</dt> 
<dd>Look for resources in DIRECTORY</dd> 
<dt><b>--enable-version-header</b></dt> 
<dd>Write vala build version in generated files</dd> 
<dt><b>--disable-version-header</b></dt> 
<dd>Do not write vala build version in generated files</dd> 
<dt><b>--run-args</b></dt> 
<dd>Arguments passed to directly compiled executable</dd> 
<dt><b>--abi-stability</b></dt> 
<dd>Enable support for ABI stability</dd>
</dl>
<p>This changes the current behaviour to output public members of classes and interfaces the same order as they appear in Vala source. For libraries is recommended to use <b>--abi-stability</b> to ensure the maintainability of the resulting Application Binary Interface (ABI). This option is disabled by default for backward compatibility because it can break ABI of existing projects.</p> <h2>BUGS</h2>
<p>https://gitlab.gnome.org/GNOME/vala/issues</p> <h2>HOMEPAGE OR CONTACT</h2>
<p>https://vala.dev</p> <h2>FEATURES</h2>
<p>Interfaces, properties, signals, foreach, lambda expressions, type inference for local variables, generics, non-null types, assisted memory management, exception handling</p> <h2>AUTHORS</h2>
<p>J??rg Billeter, Raffaele Sandrini, Rico Tzschichholz.</p>
