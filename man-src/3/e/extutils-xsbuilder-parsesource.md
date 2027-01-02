---
title: "ExtUtils::XSBuilder::ParseSource(3)"
name: "extutils-xsbuilder-parsesource"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xsbuilder-parsesource/"
description: "ExtUtils::XSBuilder::ParseSource – parse C source files"
---

<p>ExtUtils::XSBuilder::ParseSource – parse C source files</p> <h3>DESCRIPTION</h3>
<p>For more information, see ExtUtils::XSBuilder</p> <h3>extent_parser (o)</h3>
<p>Allows the user to call the Extent or Replace method of the parser to add new syntax rules. This is mainly useful to include expansions for preprocessor macros.</p> <h3>preprocess (o)</h3>
<p>Allows the user to preprocess the source before it is given to the parser. You may modify the source, which is given as first argument in place.</p> <h3>include_dirs (o)</h3>
<p>Returns a reference to the list of directories that should be searched for include files which contain the functions, structures, etc. to be extracted.</p>
<p>Default: '.'</p> <h3>include_paths (o)</h3>
<p>Returns a reference to a list of directories that are given as include directories to the C compiler. This is mainly used to strip these directories from filenames to convert absolute paths to relative paths.</p>
<p>Default: empty list (&quot;[]&quot;)</p> <h3>unwanted_includes (o)</h3>
<p>Returns a reference to a list of include files that should not be processed.</p>
<p>Default: empty list (&quot;[]&quot;)</p> <h3>sort_includes (o, include_list)</h3>
<p>Passed an array ref of include files, it allows the user to define the sort order, so includes are processed correctly.</p>
<p>Default: return the passed array reference.</p> <h3>find_includes (o)</h3>
<p>Returns a list of include files to be processed.</p>
<p>Default: search directories given by &quot;include_dirs&quot; for all files and build a list of include files. All files starting with a word matched by &quot;unwanted_includes&quot; are not included in the list.</p> <h3>handle_define (o)</h3>
<p>Passed a hash ref with the definition of a define, may modify it. Return false to discard it, return true to keep it.</p>
<p>Default: 1</p> <h3>handle_enum (o)</h3>
<p>Passed a hash ref with the definition of a enum value, may modify it. Return false to discard it, return true to keep it.</p>
<p>Default: 1</p> <h3>handle_struct (o)</h3>
<p>Passed a hash ref with the definition of a struct, may modify it. Return false to discard it, return true to keep it.</p>
<p>Default: 1</p> <h3>handle_function (o)</h3>
<p>Passed a hash ref with the definition of a function, may modify it. Return false to discard it, return true to keep it.</p>
<p>Default: 1</p> <h3>handle_callback (o)</h3>
<p>Passed a hash ref with the definition of a callback, may modify it. Return false to discard it, return true to keep it.</p>
<p>Default: 1</p> <h3>package (o)</h3>
<p>Return package name for tables</p>
<p>Default: 'MY'</p> <h3>targetdir (o)</h3>
<p>Return name of target directory where to write tables</p>
<p>Default: './xsbuilder/tables'</p> <h3>run</h3>
<p>Call this class method to parse your source. Before you can do so you must provide a class that overrides the defaults in ExtUtils::XSBuilder::ParseSource. After that you scan the source files with</p>

<pre>    MyClass -&gt; run ;
</pre>
