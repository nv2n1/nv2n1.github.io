---
title: "KiokuDB::Backend::Serialize::JSPON::Converter(3)"
name: "kiokudb-backend-serialize-jspon-converter"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-serialize-jspon-converter/"
description: "KiokuDB::Backend::Serialize::JSPON::Converter – Common functionality for JSPON expansion/collapsing"
---

<p>KiokuDB::Backend::Serialize::JSPON::Converter – Common functionality for JSPON expansion/collapsing</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # internal</code></pre><h2>DESCRIPTION</h2>
<p>These attributes are shared by both KiokuDB::Backend::Serialize::JSPON::Converter and KiokuDB::Backend::Serialize::JSPON::Expander.</p>
<p>These attributes are also available in KiokuDB::Backend::Serialize::JSPON and passed to the constructors of the expander and the collapser.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>id_field</dt> 
 
<dt>class_field</dt> 
 
<dt>class_meta_field</dt> 
 
<dt>root_field</dt> 
 
<dt>deleted_field</dt> 
 
<dt>tied_field</dt> 
 
<dt>data_field</dt> 
 
<dt>ref_field</dt> 
<dd>The various field name mappings for the KiokuDB::Entry attributes. <p>Everything defaults to the attribute name, except &quot;class&quot; and &quot;class_meta&quot; which default to &quot;__CLASS__&quot; and &quot;__META__&quot; for compatibility with MooseX::Storage when &quot;inline_data&quot; is set, and &quot;ref_field&quot; which is set to $ref according to the JSPON spec.</p> </dd> 
<dt>inline_data</dt> 
<dd>Determines whether or not the entry data keys are escaped and the data is stored in the same top level mapping, or inside the &quot;data_field&quot; key.</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
