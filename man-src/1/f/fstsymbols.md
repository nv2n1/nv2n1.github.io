---
title: "fstsymbols(1)"
name: "fstsymbols"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fstsymbols/"
description: "fstsymbols – manipulate FST symbol tables"
---

<p>fstsymbols – manipulate FST symbol tables</p> <h2>SYNOPSIS</h2>
<pre><code>fstsymbols [OPTIONS] [in.fst [out.fst]]</code></pre><h2>DESCRIPTION</h2>
<p>Performs operations (set, clear, relabel) on the symbol tables attached to an FST.</p> <h2>OPTIONS</h2>
<p>Boolean options accept either <i>true</i> or <i>false</i> as a value, or the implicit value <i>true</i> if neither value is specified.</p>
<dl> 
<dt><b>--allow_negative_labels</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Allow negative labels (not recommended; may cause conflicts). Default: false.</dd> 
<dt><b>--clear_isymbols</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Clear the input symbol table. Default: false.</dd> 
<dt><b>--clear_osymbols</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Clear the output symbol table. Default: false.</dd> 
<dt><b>--fst_align</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Write FST data aligned where appropriate. Default: false.</dd> 
<dt><b>--fst_compat_symbols</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Require symbol tables to match when appropriate. Default: true.</dd> 
<dt><b>--fst_default_cache_gc</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Enable garbage collection of cache. Default: true.</dd> 
<dt><b>--fst_default_cache_gc_limit</b>=<i>N</i></dt> 
<dd>Set the cache byte size that triggers garbage collection. Default: 1048576.</dd> 
<dt><b>--fst_error_fatal[=</b><i>BOOLEAN</i><b>]</b></dt> 
<dd>If true, FST errors are fatal. Otherwise, returned objects are flagged as bad. For example, FSTs are returned with the <i>kError</i> property set to true, and FST weights set so that <i>Member()</i> returns false. Default: true.</dd> 
<dt><b>--fst_field_separator</b>=<i>STRING</i></dt> 
<dd>Set the characters used as a separator between printed fields. Default: &quot;	 &quot;.</dd> 
<dt><b>--fst_read_mode</b>=<i>STRING</i></dt> 
<dd>Set the default file reading mode for mappable files, either &quot;read&quot; or &quot;map&quot;. Default: &quot;read&quot;.</dd> 
<dt><b>--fst_verify_properties</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Verify fst properties queried by TestProperties. Default: false.</dd> 
<dt><b>--fst_weight_parentheses</b>=<i>STRING</i></dt> 
<dd>Set the characters enclosing the first weight of a printed composite weight (e.g., pair weight, tuple weight, and derived classes) to ensure proper I/O of nested composite weights. Must have size 0 (none) or 2 (open and close parenthesis). Default: no parentheses.</dd> 
<dt><b>--fst_weight_separator</b>=<i>CHARACTER</i></dt> 
<dd>Set the character separator between printed composite weights. Default: comma.</dd> 
<dt><b>--help</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Show usage information. Default: false.</dd> 
<dt><b>--helpshort</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Show brief usage information. Default: false.</dd> 
<dt><b>--isymbols</b>=<i>FILENAME</i></dt> 
<dd>Set the input label symbol table. Default: &quot;&quot;.</dd> 
<dt><b>--osymbols</b>=<i>FILENAME</i></dt> 
<dd>Set the output label symbol table. Default: &quot;&quot;.</dd> 
<dt><b>--relabel_ipairs=</b><i>FILENAME</i><b></b></dt> 
<dd>The input relabel pairs (numeric labels).</dd> 
<dt><b>--relabel_opairs=</b><i>FILENAME</i><b></b></dt> 
<dd>The output relabel pairs (numeric labels).</dd> 
<dt><b>--save_isymbols=</b><i>FILENAME</i><b></b></dt> 
<dd>Save FST file's input symbol table to file. Default: do not save.</dd> 
<dt><b>--save_osymbols=</b><i>FILENAME</i><b></b></dt> 
<dd>Save FST file's output symbol table to file. Default: do not save.</dd> 
<dt><b>--save_relabel_ipairs</b>=<i>FILENAME</i></dt> 
<dd>Save input relabel pairs to file. Default: do not save.</dd> 
<dt><b>--save_relabel_opairs</b>=<i>FILENAME</i></dt> 
<dd>Save output relabel pairs to file. Default: do not save.</dd> 
<dt><b>--tmpdir</b>=<i>PATHNAME</i></dt> 
<dd>Set the temporary directory to use. Default: /tmp.</dd> 
<dt><b>--v</b>[=<i>N</i>]</dt> 
<dd>Set the verbosity level. Default: 0.</dd> 
<dt><b>--verify</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Verify FST properities before saving.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>fstarcsort</i>(1), <i>fstclosure</i>(1), <i>fstcompile</i>(1), <i>fstcompose</i>(1), <i>fstcompress</i>(1), <i>fstconcat</i>(1), <i>fstconnect</i>(1), <i>fstconvert</i>(1), <i>fstdeterminize</i>(1), <i>fstdifference</i>(1), <i>fstdisambiguate</i>(1), <i>fstdraw</i>(1), <i>fstencode</i>(1), <i>fstepsnormalize</i>(1), <i>fstequal</i>(1), <i>fstequivalent</i>(1), <i>fstinfo</i>(1), <i>fstintersect</i>(1), <i>fstinvert</i>(1), <i>fstisomorphic</i>(1), <i>fstlinear</i>(1), <i>fstloglinearapply</i>(1), <i>fstmap</i>(1), <i>fstminimize</i>(1), <i>fstprint</i>(1), <i>fstproject</i>(1), <i>fstprune</i>(1), <i>fstpush</i>(1), <i>fstrandgen</i>(1), <i>fstrelabel</i>(1), <i>fstreplace</i>(1), <i>fstreverse</i>(1), <i>fstreweight</i>(1), <i>fstrmepsilon</i>(1), <i>fstshortestdistance</i>(1), <i>fstshortestpath</i>(1), <i>fstsynchronize</i>(1), <i>fsttopsort</i>(1), <i>fstunion</i>(1)</p>
