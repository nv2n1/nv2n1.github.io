---
title: "Format_doc.Doc(3)"
name: "format_doc-doc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-format_doc-doc/"
description: "Format_doc.Doc – Definitions and immutable API for composing documents"
---

<p>Format_doc.Doc – Definitions and immutable API for composing documents</p> <h2>Module</h2>
<p>Module Format_doc.Doc</p> <h2>Documentation</h2>
<p>Module <b>Doc</b> <br/> : <b>sig end</b></p>

<p>Definitions and immutable API for composing documents</p>

 <h3>Type definitions and core functions</h3>
<p><i>type box_type</i> = <br/> | H <br/> | V <br/> | HV <br/> | HoV <br/> | B</p>

<p>Format box types</p>

<p><i>type stag</i> = <b>Format.stag</b></p>

<p><i>type element</i> = <br/> | Text <b>of</b> <b>string</b> <br/> | With_size <b>of</b> <b>int</b> <br/> | Open_box <b>of {</b> <br/> kind : <b>box_type</b> ; <br/> indent : <b>int</b> ; <br/> } <br/> | Close_box <br/> | Open_tag <b>of</b> <b>Format.stag</b> <br/> | Close_tag <br/> | Open_tbox <br/> | Tab_break <b>of {</b> <br/> width : <b>int</b> ; <br/> offset : <b>int</b> ; <br/> } <br/> | Set_tab <br/> | Close_tbox <br/> | Simple_break <b>of {</b> <br/> spaces : <b>int</b> ; <br/> indent : <b>int</b> ; <br/> } <br/> | Break <b>of {</b> <br/> fits : <b>string * int * string</b> ; <br/> breaks : <b>string * int * string</b> ; <br/> } <br/> | Flush <b>of {</b> <br/> newline : <b>bool</b> ; <br/> } <br/> | Newline <br/> | If_newline <br/> | Deprecated <b>of</b> <b>(Format.formatter -&gt; unit)</b> <i> </i> <br/> (* Escape hatch: a <b>Format</b> printer used to provide backward-compatibility for user-defined printer (from the <b>#install_printer</b> toplevel directive for instance). <br/> *)</p>

<p>Base formatting instruction recognized by <b>Format</b></p>

<p><i>type t</i></p>

<p>Immutable document type</p>

<p><i>type</i> <b>('a, 'b)</b> <i>fmt</i> = <b>('a, t, t, 'b) format4</b></p>

<p><i>type printer0</i> = <b>t -&gt; t</b></p>

<p><i>type</i> <b>'a</b> <i>printer</i> = <b>'a -&gt; printer0</b></p>

<p><i>val empty</i> : <b>t</b></p>
<p>Empty document</p>

<p><i>val format</i> : <b>Format.formatter -&gt; t -&gt; unit</b></p>

<p><b>format ppf doc</b> sends the format instruction of <b>doc</b> to the Format's formatter <b>doc</b> .</p>

<p><i>val fold</i> : <b>('acc -&gt; element -&gt; 'acc) -&gt; 'acc -&gt; t -&gt; 'acc</b></p>
<p>Fold over a document as a sequence of instructions</p>

<p><i>val msg</i> : <b>('a, t) fmt -&gt; 'a</b></p>

<p><b>Format_doc.Doc.msg</b> and <b>Format_doc.Doc.kmsg</b> produce a document from a format string and its argument</p>

<p><i>val kmsg</i> : <b>(t -&gt; 'b) -&gt; ('a, 'b) fmt -&gt; 'a</b></p>

<p><i>val printf</i> : <b>('a, printer0) fmt -&gt; 'a</b></p>

<p><b>Format_doc.Doc.printf</b> and <b>Format_doc.Doc.kprintf</b> produce a printer from a format string and its argument</p>

<p><i>val kprintf</i> : <b>(t -&gt; 'b) -&gt;</b> <b>('a, t -&gt; 'b) fmt -&gt; 'a</b></p>

<p><i>val open_box</i> : <b>box_type -&gt; int -&gt; printer0</b></p>
<p>The functions below mirror <b>Format</b> printers, without the <b>pp_print_</b> prefix naming convention</p>

<p><i>val close_box</i> : <b>printer0</b></p>

<p><i>val text</i> : <b>string printer</b></p>

<p><i>val string</i> : <b>string printer</b></p>

<p><i>val bytes</i> : <b>bytes printer</b></p>

<p><i>val with_size</i> : <b>int printer</b></p>

<p><i>val int</i> : <b>int printer</b></p>

<p><i>val float</i> : <b>float printer</b></p>

<p><i>val char</i> : <b>char printer</b></p>

<p><i>val bool</i> : <b>bool printer</b></p>

<p><i>val space</i> : <b>printer0</b></p>

<p><i>val cut</i> : <b>printer0</b></p>

<p><i>val break</i> : <b>spaces:int -&gt; indent:int -&gt; printer0</b></p>

<p><i>val custom_break</i> : <b>fits:string * int * string -&gt;</b> <b>breaks:string * int * string -&gt; printer0</b></p>

<p><i>val force_newline</i> : <b>printer0</b></p>

<p><i>val if_newline</i> : <b>printer0</b></p>

<p><i>val flush</i> : <b>printer0</b></p>

<p><i>val force_stop</i> : <b>printer0</b></p>

<p><i>val open_tbox</i> : <b>printer0</b></p>

<p><i>val set_tab</i> : <b>printer0</b></p>

<p><i>val tab</i> : <b>printer0</b></p>

<p><i>val tab_break</i> : <b>width:int -&gt; offset:int -&gt; printer0</b></p>

<p><i>val close_tbox</i> : <b>printer0</b></p>

<p><i>val open_tag</i> : <b>stag printer</b></p>

<p><i>val close_tag</i> : <b>printer0</b></p>

<p><i>val list</i> : <b>?sep:printer0 -&gt;</b> <b>'a printer -&gt; 'a list printer</b></p>

<p><i>val iter</i> : <b>?sep:printer0 -&gt;</b> <b>iter:(('a -&gt; unit) -&gt; 'b -&gt; unit) -&gt;</b> <b>'a printer -&gt; 'b printer</b></p>

<p><i>val array</i> : <b>?sep:printer0 -&gt;</b> <b>'a printer -&gt; 'a array printer</b></p>

<p><i>val seq</i> : <b>?sep:printer0 -&gt;</b> <b>'a printer -&gt; 'a Seq.t printer</b></p>

<p><i>val option</i> : <b>?none:printer0 -&gt;</b> <b>'a printer -&gt; 'a option printer</b></p>

<p><i>val result</i> : <b>ok:'a printer -&gt;</b> <b>error:'e printer -&gt;</b> <b>('a, 'e) result printer</b></p>

<p><i>val either</i> : <b>left:'a printer -&gt;</b> <b>right:'b printer -&gt;</b> <b>('a, 'b) Either.t printer</b></p>

 <h3>Alignment functions</h3>
<p><i>val align_prefix</i> : <b>(t * int) list -&gt; t list</b></p>
<p>Align the right side of one <b>&quot;@{&lt;ralign&gt;...@}&quot;</b> tag box by inserting spaces at the beginning of boxes. Those function do nothing if the tag box appears after a break hint.</p>

<p><i>val align_prefix2</i> : <b>t * int -&gt;</b> <b>t * int -&gt; t * t</b></p>
