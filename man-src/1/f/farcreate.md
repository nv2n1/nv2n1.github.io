---
title: "farcreate(1)"
name: "farcreate"
section: "1"
letter: "f"
url: "/docs/linux/man/1-farcreate/"
description: "farcreate – create a finite-state archive from input FSTs"
---

<p>farcreate – create a finite-state archive from input FSTs</p> <h2>SYNOPSIS</h2>
<pre><code>farcreate [OPTIONS] [in1.fst [[in2.fst ...] out.far]]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a finite-state archive from input FSTs.</p> <h2>OPTIONS</h2>
<p>Boolean options accept either <i>true</i> or <i>false</i> as a value, or the implicit value <i>true</i> if neither value is specified.</p>
<dl> 
<dt><b>--far_type</b>=<i>TYPE</i></dt> 
<dd>Set the FAR file format, one of <i>default</i>, <i>stlist</i>, or <i>sttable</i>. Default: default.</dd> 
<dt><b>--file_list_input</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Each input file contains a list of files to be processed. Default: false.</dd> 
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
<dt><b>--generate_keys</b>=<i>N</i></dt> 
<dd>Generate N digit numeric keys. Default: use file basenames.</dd> 
<dt><b>--help</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Show usage information. Default: false.</dd> 
<dt><b>--helpshort</b>[=<i>BOOLEAN</i>]</dt> 
<dd>Show brief usage information. Default: false.</dd> 
<dt><b>--key_prefix</b>=<i>STRING</i></dt> 
<dd>Set the prefix to prepend to keys. Default: no prefix.</dd> 
<dt><b>--key_suffix</b>=<i>STRING</i></dt> 
<dd>Set the suffix to append to keys. Default: no suffix.</dd> 
<dt><b>--save_relabel_ipairs</b>=<i>FILENAME</i></dt> 
<dd>Save input relabel pairs to file. Default: do not save.</dd> 
<dt><b>--save_relabel_opairs</b>=<i>FILENAME</i></dt> 
<dd>Save output relabel pairs to file. Default: do not save.</dd> 
<dt><b>--tmpdir</b>=<i>PATHNAME</i></dt> 
<dd>Set the temporary directory to use. Default: /tmp.</dd> 
<dt><b>--v</b>[=<i>N</i>]</dt> 
<dd>Set the verbosity level. Default: 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>farcompilestrings</i>(1), <i>farequal</i>(1), <i>farextract</i>(1), <i>farinfo</i>(1), <i>farisomorphic</i>(1), <i>farprintstrings</i>(1)</p>
