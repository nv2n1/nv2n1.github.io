---
title: "include-what-you-use(1)"
name: "include-what-you-use"
section: "1"
letter: "i"
url: "/docs/linux/man/1-include-what-you-use/"
description: "include-what-you-use – Analyze #includes in C and C++ source files"
---

<p>include-what-you-use – Analyze #includes in C and C++ source files</p> <h2>DESCRIPTION</h2>
<p>USAGE: include-what-you-use [-Xiwyu <b>--iwyu_opt]</b>... &lt;clang opts&gt; &lt;source file&gt; Here are the &lt;iwyu_opts&gt; you can specify (e.g. <b>-Xiwyu</b> <b>--verbose</b>=<i>3</i>):</p>
<p><b>--check_also=</b>&lt;glob&gt;: tells iwyu to print iwyu-violation info</p>
<dl> 
 
<dd>for all files matching the given glob pattern (in addition to the default of reporting for the input .cc file and its associated .h files). This flag may be specified multiple times to specify multiple glob patterns.</dd>
</dl>
<p><b>--keep=</b>&lt;glob&gt;: tells iwyu to always keep these includes.</p>
<dl> 
 
<dd>This flag may be specified multiple times to specify multiple glob patterns.</dd>
</dl>
<p><b>--mapping_file=</b>&lt;filename&gt;: gives iwyu a mapping file.</p>
<p><b>--no_default_mappings</b>: do not add iwyu's default mappings.</p>
<p><b>--pch_in_code</b>: mark the first include in a translation unit as a</p>
<dl> 
<dt>precompiled header.</dt> 
<dd>Use <b>--pch_in_code</b> to prevent IWYU from</dd> 
<dt>removing necessary PCH includes.</dt> 
<dd>Though Clang forces PCHs</dd>
<dd>to be listed as prefix headers, the PCH-in-code pattern can be used with GCC and is standard practice on MSVC (e.g. stdafx.h).</dd></dl>
<p><b>--prefix_header_includes=</b>&lt;value&gt;: tells iwyu what to do with</p>
<dl> 
 
<dd>in-source includes and forward declarations involving prefix headers. Prefix header is a file included via command-line option <b>-include</b>. If prefix header makes include or forward declaration obsolete, presence of such include can be controlled with the following values</dd>
</dl>
<dl> 
<dt>add:</dt> 
<dd>new lines are added</dd> 
<dt>keep:</dt> 
<dd>new lines aren't added, existing are kept intact</dd>
<dd>remove: new lines aren't added, existing are removed</dd> 
 
<dd>Default value is 'add'.</dd></dl>
<p><b>--transitive_includes_only</b>: do not suggest that a file add</p>
<dl> 
 
<dd>foo.h unless foo.h is already visible in the file's transitive includes.</dd>
</dl>
<p><b>--max_line_length</b>: maximum line length for includes.</p>
<dl> 
 
<dd>Note that this only affects comments and alignment thereof, the maximum line length can still be exceeded with long file names (default: 80).</dd>
</dl>
<p><b>--comment_style=</b>&lt;level&gt; set verbosity of 'why' comments to one</p>
<dl> 
 
<dd>of the following values:</dd>
</dl>
<dl> 
<dt>none:</dt> 
<dd>do not add 'why' comments</dd>
<dd>short: 'why' comments do not include namespaces long: 'why' comments include namespaces</dd> 
 
<dd>Default value is 'short'.</dd></dl>
<p><b>--no_comments</b>: do not add 'why' comments.</p>
<p><b>--update_comments</b>: update and insert 'why' comments, even if no</p>
<dl> 
 
<dd>#include lines need to be added or removed.</dd>
</dl>
<p><b>--no_fwd_decls</b>: do not use forward declarations.</p>
<p><b>--verbose=</b>&lt;level&gt;: the higher the level, the more output.</p>
<p><b>--quoted_includes_first</b>: when sorting includes, place quoted</p>
<dl> 
 
<dd>ones first.</dd>
</dl>
<p><b>--cxx17ns</b>: suggests the more concise syntax introduced in C++17</p>
<p><b>--error</b>[=<i>N</i>]: exit with N (default: 1) for iwyu violations</p>
<p><b>--error_always</b>[=<i>N</i>]: always exit with N (default: 1) (for use</p>
<dl> 
 
<dd>with 'make <b>-k</b>')</dd>
</dl>
<p><b>--debug</b>=<i>flag[</i>,flag...]: debug flags (undocumented)</p>
<p><b>--regex=</b>&lt;dialect&gt;: use specified regex dialect in IWYU:</p>
<dl> 
<dt>llvm:</dt> 
<dd>fast and simple (default)</dd>
<dd>ecmascript: slower, but more feature-complete</dd></dl>
<p><b>--experimental</b>=<i>flag[</i>,flag...]: enable experimental features</p>
<dl> 
<dt>clang_mappings: use Clang canonical standard library</dt> 
<dd>mappings instead of built-in mappings</dd>
</dl>
<p>In addition to IWYU-specific options you can specify the following options without <b>-Xiwyu</b> prefix:</p>
<p><b>--help</b>: prints this help and exits.</p>
<p><b>--version</b>: prints version and exits.</p>
