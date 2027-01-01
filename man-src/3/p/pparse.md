---
title: "Pparse(3)"
name: "pparse"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pparse/"
description: "Pparse – Driver for the parser and external preprocessors."
---

<p>Pparse – Driver for the parser and external preprocessors.</p> <h2>Module</h2>
<p>Module Pparse</p> <h2>Documentation</h2>
<p>Module <b>Pparse</b> <br/> : <b>sig end</b></p>

<p>Driver for the parser and external preprocessors.</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type error</i> = <br/> | CannotRun <b>of</b> <b>string</b> <br/> | WrongMagic <b>of</b> <b>string</b></p>

<p><i>exception Error</i> <b>of</b> <b>error</b></p>

<p><i>val preprocess</i> : <b>string -&gt; string</b></p>

<p><i>val remove_preprocessed</i> : <b>string -&gt; unit</b></p>

<p><i>type</i> <b>'a</b> <i>ast_kind</i> = <br/> | Structure <b>:</b> <b>Parsetree.structure ast_kind</b> <br/> | Signature <b>:</b> <b>Parsetree.signature ast_kind</b></p>

<p><i>val read_ast</i> : <b>'a ast_kind -&gt; string -&gt; 'a</b></p>

<p><i>val write_ast</i> : <b>'a ast_kind -&gt; string -&gt; 'a -&gt; unit</b></p>

<p><i>val file</i> : <b>tool_name:string -&gt;</b> <b>string -&gt; (Lexing.lexbuf -&gt; 'a) -&gt; 'a ast_kind -&gt; 'a</b></p>

<p><i>val apply_rewriters</i> : <b>?restore:bool -&gt; tool_name:string -&gt; 'a ast_kind -&gt; 'a -&gt; 'a</b></p>
<p>If <b>restore = true</b> (the default), cookies set by external rewriters will be kept for later calls.</p>

<p><i>val apply_rewriters_str</i> : <b>?restore:bool -&gt;</b> <b>tool_name:string -&gt; Parsetree.structure -&gt; Parsetree.structure</b></p>

<p><i>val apply_rewriters_sig</i> : <b>?restore:bool -&gt;</b> <b>tool_name:string -&gt; Parsetree.signature -&gt; Parsetree.signature</b></p>

<p><i>val report_error</i> : <b>error Format_doc.format_printer</b></p>

<p><i>val report_error_doc</i> : <b>error Format_doc.printer</b></p>

<p><i>val parse_implementation</i> : <b>tool_name:string -&gt; string -&gt; Parsetree.structure</b></p>

<p><i>val parse_interface</i> : <b>tool_name:string -&gt; string -&gt; Parsetree.signature</b></p>

<p><i>val call_external_preprocessor</i> : <b>string -&gt; string -&gt; string</b></p>

<p><i>val open_and_check_magic</i> : <b>string -&gt; string -&gt; in_channel * bool</b></p>
