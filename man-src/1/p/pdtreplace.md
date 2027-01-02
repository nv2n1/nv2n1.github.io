---
title: "pdtreplace(1)"
name: "pdtreplace"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdtreplace/"
description: "pdtreplace – convert an RTN into a PDT"
---

<p>pdtreplace – convert an RTN into a PDT</p> <h2>SYNOPSIS</h2>
<pre><code>pdtreplace [OPTIONS] root.fst rootlabel [rule.fst label...] [out.fst]</code></pre><h2>DESCRIPTION</h2>
<p>Convert an RTN represented by FSTs and non-terminal labels into a PDT.</p> <h2>OPTIONS</h2>
<p>Boolean options accept either <i>true</i> or <i>false</i> as a value, or the implicit value <i>true</i> if neither value is specified.</p>
<dl> 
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
<dt><b>--left_paren_prefix</b>=<i>STRING</i></dt> 
<dd>Prefix to attach to SymbolTable labels for inserted left parentheses. Default: &quot;(_&quot;.</dd> 
<dt><b>--pdt_parser_type</b>=<i>STRING</i></dt> 
<dd>Construction method, either &quot;left&quot; or &quot;left_sr&quot;. Default: &quot;left&quot;.</dd> 
<dt><b>--pdt_parentheses</b>=<i>STRING</i></dt> 
<dd>Set the PDT parenthesis label pairs.</dd> 
<dt><b>--right_paren_prefix</b>=<i>STRING</i></dt> 
<dd>Prefix to attach to SymbolTable labels for inserted right parentheses. Default: &quot;)_&quot;.</dd> 
<dt><b>--save_relabel_ipairs</b>=<i>FILENAME</i></dt> 
<dd>Save input relabel pairs to file. Default: do not save.</dd> 
<dt><b>--save_relabel_opairs</b>=<i>FILENAME</i></dt> 
<dd>Save output relabel pairs to file. Default: do not save.</dd> 
<dt><b>--start_paren_labels</b>=<i>INTEGER</i></dt> 
<dd>Index to use for the first inserted parentheses; if not specified, the next available label beyond the highest output label is used.</dd> 
<dt><b>--tmpdir</b>=<i>PATHNAME</i></dt> 
<dd>Set the temporary directory to use. Default: /tmp.</dd> 
<dt><b>--v</b>[=<i>N</i>]</dt> 
<dd>Set the verbosity level. Default: 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>fstreplace</i>(1), <i>pdtcompose</i>(1), <i>pdtexpand</i>(1), <i>pdtinfo</i>(1), <i>pdtreverse</i>(1), <i>pdtshortestpath</i>(1)</p>
