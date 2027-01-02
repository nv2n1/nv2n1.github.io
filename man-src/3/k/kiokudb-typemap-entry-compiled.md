---
title: "KiokuDB::TypeMap::Entry::Compiled(3)"
name: "kiokudb-typemap-entry-compiled"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-compiled/"
description: "KiokuDB::TypeMap::Entry::Compiled – Object for storing collapse/expand methods"
---

<p>KiokuDB::TypeMap::Entry::Compiled – Object for storing collapse/expand methods</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>TODO</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class should be returned by &quot;compile&quot; in KiokuDB::TypeMap::Entry. You probably shouldn't be using this directly; you may just want to consume KiokuDB::TypeMap::Entry::Std or something.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>expand_method</dt> 
<dd>Contains a subroutine reference (or a string, denoting a method name). It is called as method on the KiokuDB::Linker. Takes a KiokuDB::Entry as an argument, and should return the expanded object.</dd> 
<dt>collapse_method</dt> 
<dd>Contains a subroutine reference (or a string, denoting a method name). It is called as method on the KiokuDB::Collapser. Takes the object to be collapsed as an argument, and should return a KiokuDB::Reference.</dd> 
<dt>id_method</dt> 
<dd>Contains a subroutine reference (or a string, denoting a method name). It is called as method on the KiokuDB::Collapser. Takes the object to be collapsed as an argument, and should return an ID for it .</dd> 
<dt>refresh_method</dt> 
<dd>Contains a subroutine reference (or a string, denoting a method name). It is called as method on the KiokuDB::Linker. Takes the object to be refreshed and its corresponding KiokuDB::Entry as arguments.</dd> 
<dt>class</dt> 
<dd>The class for which the methods are being compiled.</dd> 
<dt>entry</dt> 
<dd>The KiokuDB::TypeMap::Entry that created this object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
