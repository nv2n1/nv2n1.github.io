---
title: "Format_doc(3)"
name: "format_doc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-format_doc/"
description: "Format_doc – Composable document for the Format formatting engine."
---

<p>Format_doc – Composable document for the Format formatting engine.</p> <h2>Module</h2>
<p>Module Format_doc</p> <h2>Documentation</h2>
<p>Module <b>Format_doc</b> <br/> : <b>sig end</b></p>

<p>Composable document for the <b>Format</b> formatting engine.</p>

<p>This module introduces a pure and immutable document type which represents a sequence of formatting instructions to be printed by a formatting engine at later point. At the same time, it also provides format string interpreter which produces this document type from format string and their associated printers.</p>
<p>The module is designed to be source compatible with code defining format printers: replacing `Format` by `Format_doc` in your code will convert `Format` printers to `Format_doc` printers.</p>
<p><i>module Doc :</i> <b>sig end</b></p>

<p>Definitions and immutable API for composing documents</p>

 <h3>Compatibility API</h3>
<p>The functions and types below provides source compatibility with format printers and conversion function from <b>Format_doc</b> printers to <b>Format</b> printers. The reverse direction is implemented using an escape hatch in the formatting instruction and should only be used to preserve backward compatibility.</p>
<p><i>type doc</i> = <b>Doc.t</b></p>

<p><i>type t</i> = <b>doc</b></p>

<p><i>type formatter</i></p>

<p><i>type</i> <b>'a</b> <i>printer</i> = <b>formatter -&gt; 'a -&gt; unit</b></p>

<p><i>val formatter</i> : <b>doc ref -&gt; formatter</b></p>

<p><b>formatter rdoc</b> creates a <b>Format_doc.formatter</b> that updates the <b>rdoc</b> reference</p>

<p><i>type</i> <b>'a</b> <i>format_printer</i> = <b>Format.formatter -&gt; 'a -&gt; unit</b></p>

<p>Translate a <b>Format_doc</b> printer to a <b>Format</b> one.</p>

<p><i>val compat</i> : <b>'a printer -&gt; 'a format_printer</b></p>

<p><i>val compat1</i> : <b>('p1 -&gt; 'a printer) -&gt; 'p1 -&gt; 'a format_printer</b></p>

<p><i>val compat2</i> : <b>('p1 -&gt; 'p2 -&gt; 'a printer) -&gt;</b> <b>'p1 -&gt; 'p2 -&gt; 'a format_printer</b></p>

<p><i>val deprecated_printer</i> : <b>(Format.formatter -&gt; unit) -&gt; formatter -&gt; unit</b></p>
<p>If necessary, embbed a <b>Format</b> printer inside a formatting instruction stream. This breaks every guarantees provided by <b>Format_doc</b> .</p>

<p><i>val deprecated</i> : <b>'a format_printer -&gt; 'a printer</b></p>

<p><i>val deprecated1</i> : <b>('p1 -&gt; 'a format_printer) -&gt; 'p1 -&gt; 'a printer</b></p>

 <h3>Format string interpreters</h3>
<p><i>val fprintf</i> : <b>formatter -&gt; ('a, formatter, unit) format -&gt; 'a</b></p>

<p><i>val kfprintf</i> : <b>(formatter -&gt; 'a) -&gt;</b> <b>formatter -&gt;</b> <b>('b, formatter, unit, 'a) format4 -&gt; 'b</b></p>

<p><i>val asprintf</i> : <b>('a, formatter, unit, string) format4 -&gt; 'a</b></p>

<p><i>val kasprintf</i> : <b>(string -&gt; 'a) -&gt; ('b, formatter, unit, 'a) format4 -&gt; 'b</b></p>

<p><i>val dprintf</i> : <b>('a, formatter, unit, formatter -&gt; unit) format4 -&gt;</b> <b>'a</b></p>

<p><i>val kdprintf</i> : <b>((formatter -&gt; unit) -&gt; 'a) -&gt;</b> <b>('b, formatter, unit, 'a) format4 -&gt; 'b</b></p>

<p><i>val doc_printf</i> : <b>('a, formatter, unit, doc) format4 -&gt; 'a</b></p>

<p><b>Format_doc.doc_printf</b> and <b>Format_doc.kdoc_printf</b> creates a document directly</p>

<p><i>val kdoc_printf</i> : <b>(doc -&gt; 'r) -&gt;</b> <b>('a, formatter, unit, 'r) format4 -&gt; 'a</b></p>

 <h3>Compatibility with Format_doc.Doc</h3>
<p><i>val doc_printer</i> : <b>'a printer -&gt; 'a Doc.printer</b></p>

<p><i>val pp_doc</i> : <b>doc printer</b></p>

 <h3>Source compatibility with Format</h3> <h3>String printers</h3>
<p><i>val pp_print_string</i> : <b>string printer</b></p>

<p><i>val pp_print_substring</i> : <b>pos:int -&gt; len:int -&gt; string printer</b></p>

<p><i>val pp_print_text</i> : <b>string printer</b></p>

<p><i>val pp_print_bytes</i> : <b>bytes printer</b></p>

<p><i>val pp_print_as</i> : <b>formatter -&gt; int -&gt; string -&gt; unit</b></p>

<p><i>val pp_print_substring_as</i> : <b>pos:int -&gt; len:int -&gt; formatter -&gt; int -&gt; string -&gt; unit</b></p>

 <h3>Primitive type printers</h3>
<p><i>val pp_print_char</i> : <b>char printer</b></p>

<p><i>val pp_print_int</i> : <b>int printer</b></p>

<p><i>val pp_print_float</i> : <b>float printer</b></p>

<p><i>val pp_print_bool</i> : <b>bool printer</b></p>

<p><i>val pp_print_nothing</i> : <b>unit printer</b></p>

 <h3>Printer combinators</h3>
<p><i>val pp_print_iter</i> : <b>?pp_sep:unit printer -&gt;</b> <b>(('a -&gt; unit) -&gt; 'b -&gt; unit) -&gt;</b> <b>'a printer -&gt; 'b printer</b></p>

<p><i>val pp_print_list</i> : <b>?pp_sep:unit printer -&gt;</b> <b>'a printer -&gt; 'a list printer</b></p>

<p><i>val pp_print_array</i> : <b>?pp_sep:unit printer -&gt;</b> <b>'a printer -&gt; 'a array printer</b></p>

<p><i>val pp_print_seq</i> : <b>?pp_sep:unit printer -&gt;</b> <b>'a printer -&gt; 'a Seq.t printer</b></p>

<p><i>val pp_print_option</i> : <b>?none:unit printer -&gt;</b> <b>'a printer -&gt; 'a option printer</b></p>

<p><i>val pp_print_result</i> : <b>ok:'a printer -&gt;</b> <b>error:'e printer -&gt; ('a, 'e) result printer</b></p>

<p><i>val pp_print_either</i> : <b>left:'a printer -&gt;</b> <b>right:'b printer -&gt; ('a, 'b) Either.t printer</b></p>

 <h3>Boxes and tags</h3>
<p><i>val pp_open_stag</i> : <b>Format.stag printer</b></p>

<p><i>val pp_close_stag</i> : <b>unit printer</b></p>

<p><i>val pp_open_box</i> : <b>int printer</b></p>

<p><i>val pp_close_box</i> : <b>unit printer</b></p>

 <h3>Break hints</h3>
<p><i>val pp_print_space</i> : <b>unit printer</b></p>

<p><i>val pp_print_cut</i> : <b>unit printer</b></p>

<p><i>val pp_print_break</i> : <b>formatter -&gt; int -&gt; int -&gt; unit</b></p>

<p><i>val pp_print_custom_break</i> : <b>formatter -&gt;</b> <b>fits:string * int * string -&gt; breaks:string * int * string -&gt; unit</b></p>

 <h3>Tabulations</h3>
<p><i>val pp_open_tbox</i> : <b>unit printer</b></p>

<p><i>val pp_close_tbox</i> : <b>unit printer</b></p>

<p><i>val pp_set_tab</i> : <b>unit printer</b></p>

<p><i>val pp_print_tab</i> : <b>unit printer</b></p>

<p><i>val pp_print_tbreak</i> : <b>formatter -&gt; int -&gt; int -&gt; unit</b></p>

 <h3>Newlines and flushing</h3>
<p><i>val pp_print_if_newline</i> : <b>unit printer</b></p>

<p><i>val pp_force_newline</i> : <b>unit printer</b></p>

<p><i>val pp_print_flush</i> : <b>unit printer</b></p>

<p><i>val pp_print_newline</i> : <b>unit printer</b></p>

 <h3>Compiler specific functions</h3> <h3>Separators</h3>
<p><i>val comma</i> : <b>unit printer</b></p>

<p><i>val semicolon</i> : <b>unit printer</b></p>

 <h3>Compiler output</h3>
<p><i>val pp_two_columns</i> : <b>?sep:string -&gt;</b> <b>?max_lines:int -&gt; formatter -&gt; (string * string) list -&gt; unit</b></p>

<p><b>pp_two_columns ?sep ?max_lines ppf l</b> prints the lines in <b>l</b> as two columns separated by <b>sep</b> (&quot;|&quot; by default). <b>max_lines</b> can be used to indicate a maximum number of lines to print -- an ellipsis gets inserted at the middle if the input has too many lines.</p>
<p>Example:</p>
<p>pp_two_columns ~max_lines:3 Format.std_formatter [ &quot;abc&quot;, &quot;hello&quot;; &quot;def&quot;, &quot;zzz&quot;; &quot;a&quot; , &quot;bllbl&quot;; &quot;bb&quot; , &quot;dddddd&quot;; ]</p>
<p>prints</p>
<p>abc | hello ... bb | dddddd</p>
