---
title: "fstlinear(1)"
name: "fstlinear"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fstlinear/"
description: "fstlinear – compile to a linear FST"
---

<p>fstlinear – compile to a linear FST</p> <h2>SYNOPSIS</h2>
<pre><code>fstlinear [OPTIONS] [in.fst [out.fst]]</code></pre><h2>DESCRIPTION</h2>
<p>Compile to a linear FST.</p> <h2>OPTIONS</h2>
<p>Boolean options accept either <i>true</i> or <i>false</i> as a value, or the implicit value <i>true</i> if neither value is specified.</p>
<dl> 
<dt><b>--arc_type</b>=<i>TYPE</i></dt> 
<dd>Set the output arc type. Default: standard.</dd> 
<dt><b>--classifier</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Treat the input model as a classifier instead of a tagger. Default: false.</dd> 
<dt><b>--delimiter</b>=<i>CHARACTER</i></dt> 
<dd>Single non-whitespace character delimiter inside sequences of feature symbols and output symbols. Default: |.</dd> 
<dt><b>--empty_symbol</b>=<i>STRING</i></dt> 
<dd>Set the special symbol that designates an empty sequence. Default: &quot;&lt;empty&gt;&quot;.</dd> 
<dt><b>--end_symbol</b>=<i>STRING</i></dt> 
<dd>Set the end of sentence symbol. Default: &quot;&lt;/s&gt;&quot;.</dd> 
<dt><b>--epsilon_symbol</b>=<i>STRING</i></dt> 
<dd>Set the epsilon symbol. Default: &quot;&lt;eps&gt;&quot;.</dd> 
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
<dt><b>--out</b>=<i>PATHNAME</i></dt> 
<dd>Set the path to the output binary. Default: no path.</dd> 
<dt><b>--save_fsymbols</b>=<i>FILENAME</i></dt> 
<dd>Save the feature symbol table to a file. Default: do not write a table.</dd> 
<dt><b>--save_isymbols</b>=<i>FILENAME</i></dt> 
<dd>Save the input symbol table to a file. Default: do not write a table.</dd> 
<dt><b>--save_osymbols</b>=<i>FILENAME</i></dt> 
<dd>Save the output symbol table to a file. Default: do not write a table.</dd> 
<dt><b>--save_relabel_ipairs</b>=<i>FILENAME</i></dt> 
<dd>Save input relabel pairs to file. Default: do not save.</dd> 
<dt><b>--save_relabel_opairs</b>=<i>FILENAME</i></dt> 
<dd>Save output relabel pairs to file. Default: do not save.</dd> 
<dt><b>--start_symbol</b>=<i>STRING</i></dt> 
<dd>Set the end of sentence symbol. Default: &quot;&lt;s&gt;&quot;.</dd> 
<dt><b>--tmpdir</b>=<i>PATHNAME</i></dt> 
<dd>Set the temporary directory to use. Default: /tmp.</dd> 
<dt><b>--unknown_symbol</b>=<i>STRING</i></dt> 
<dd>Set the unknown symbol. Default: &quot;&lt;unk&gt;&quot;.</dd> 
<dt><b>--v</b>[=<i>N</i>]</dt> 
<dd>Set the verbosity level. Default: 0.</dd> 
<dt><b>--vocab</b>=<i>PATHNAME</i></dt> 
<dd>Set the path to the vocabulary file. Default: no path.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>fstarcsort</i>(1), <i>fstclosure</i>(1), <i>fstcompile</i>(1), <i>fstcompose</i>(1), <i>fstcompress</i>(1), <i>fstconcat</i>(1), <i>fstconnect</i>(1), <i>fstconvert</i>(1), <i>fstdeterminize</i>(1), <i>fstdifference</i>(1), <i>fstdisambiguate</i>(1), <i>fstdraw</i>(1), <i>fstencode</i>(1), <i>fstepsnormalize</i>(1), <i>fstequal</i>(1), <i>fstequivalent</i>(1), <i>fstinfo</i>(1), <i>fstintersect</i>(1), <i>fstinvert</i>(1), <i>fstisomorphic</i>(1), <i>fstloglinearapply</i>(1), <i>fstmap</i>(1), <i>fstminimize</i>(1), <i>fstprint</i>(1), <i>fstproject</i>(1), <i>fstprune</i>(1), <i>fstpush</i>(1), <i>fstrandgen</i>(1), <i>fstrelabel</i>(1), <i>fstreplace</i>(1), <i>fstreverse</i>(1), <i>fstreweight</i>(1), <i>fstrmepsilon</i>(1), <i>fstshortestdistance</i>(1), <i>fstshortestpath</i>(1), <i>fstsymbols</i>(1), <i>fstsynchronize</i>(1), <i>fsttopsort</i>(1), <i>fstunion</i>(1)</p>
