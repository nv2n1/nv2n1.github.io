---
title: "KiokuDB::TypeMap::Entry::Std::Compile(3)"
name: "kiokudb-typemap-entry-std-compile"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-entry-std-compile/"
description: "KiokuDB::TypeMap::Entry::Std::Compile – Provides a compile implementation"
---

<p>KiokuDB::TypeMap::Entry::Std::Compile – Provides a compile implementation</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>TODO</code></pre><h2>DESCRIPTION</h2>
<p>This role provides an implementation for &quot;compile&quot; in KiokuDB::TypeMap::Entry by breaking down its requirements into four separated methods.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>compile_collapse</dt> 
<dd>Must return a code reference or method name. The calling conventions for this method are described in &quot;collapse_method&quot; in KiokuDB::TypeMap::Entry::Compiled.</dd> 
<dt>compile_expand</dt> 
<dd>Must return a code reference or method name. The calling conventions for this method are described in &quot;expand_method&quot; in KiokuDB::TypeMap::Entry::Compiled.</dd> 
<dt>compile_id</dt> 
<dd>Must return a code reference or method name. The calling conventions for this method are described in &quot;id_method&quot; in KiokuDB::TypeMap::Entry::Compiled.</dd> 
<dt>compile_refresh</dt> 
<dd>Must return a code reference or method name. The calling conventions for this method are described in &quot;refresh_method&quot; in KiokuDB::TypeMap::Entry::Compiled.</dd>
</dl> <h2>SEE ALSO</h2>
<p>KiokuDB::TypeMap::Entry::Compiled</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
