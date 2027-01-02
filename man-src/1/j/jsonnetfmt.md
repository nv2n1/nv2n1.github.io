---
title: "jsonnetfmt(1)"
name: "jsonnetfmt"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jsonnetfmt/"
description: "Jsonnet – Jsonnet data templating language auto-formatter"
---

<p>Jsonnet – Jsonnet data templating language auto-formatter</p> <h2>DESCRIPTION</h2>
<p>Jsonnet reformatter v0.22.0</p>
<p>jsonnetfmt {&lt;option&gt;} { &lt;filename&gt; }</p> <h3>Available options:</h3>
<dl> 
<dt><b>-h</b> / <b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-e</b> / <b>--exec</b></dt> 
<dd>Treat filename as code</dd>
</dl>
<p><b>-o</b> / <b>--output-file</b> &lt;file&gt; Write to the output file rather than stdout</p>
<dl> 
<dt><b>-i</b> / <b>--in-place</b></dt> 
<dd>Update the Jsonnet file(s) in place.</dd> 
<dt><b>--test</b></dt> 
<dd>Exit with failure if reformatting changed the file(s).</dd> 
<dt><b>-n</b> / <b>--indent</b> &lt;n&gt;</dt> 
<dd>Number of spaces to indent by (default 2, 0 means no change)</dd> 
<dt><b>--max-blank-lines</b> &lt;n&gt;</dt> 
<dd>Max vertical spacing, 0 means no change (default 2)</dd> 
<dt><b>--string-style</b> &lt;d|s|l&gt;</dt> 
<dd>Enforce double, single (default) quotes or 'leave'</dd>
</dl>
<p><b>--comment-style</b> &lt;h|s|l&gt; # (h), // (s)(default), or 'leave'; never changes she-bang</p>
<p><b>--[no-]pretty-field-names</b> Use syntax sugar for fields and indexing (on by default)</p>
<dl> 
<dt><b>--[no-]pad-arrays</b></dt> 
<dd>[ 1, 2, 3 ] instead of [1, 2, 3]</dd> 
<dt><b>--[no-]pad-objects</b></dt> 
<dd>{ x: 1, y: 2 } instead of {x: 1, y: 2} (on by default)</dd> 
<dt><b>--[no-]sort-imports</b></dt> 
<dd>Sorting of imports (on by default)</dd> 
<dt><b>--debug-desugaring</b></dt> 
<dd>Unparse the desugared AST without executing it</dd> 
<dt><b>--version</b></dt> 
<dd>Print version</dd>
</dl>
<p>In all cases: &lt;filename&gt; can be - (stdin) Multichar options are expanded e.g. <b>-abc</b> becomes <b>-a</b> <b>-b</b> <b>-c</b>. The <b>--</b> option suppresses option processing for subsequent arguments. Note that since filenames and jsonnet programs can begin with -, it is advised to use <b>--</b> if the argument is unknown, e.g. jsonnet <b>--</b> &quot;$FILENAME&quot;.</p>
