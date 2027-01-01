---
title: "CamlinternalFormat(3)"
name: "camlinternalformat"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalformat/"
description: "CamlinternalFormat – no description"
---

<p>CamlinternalFormat – no description</p> <h2>Module</h2>
<p>Module CamlinternalFormat</p> <h2>Documentation</h2>
<p>Module <b>CamlinternalFormat</b> <br/> : <b>sig end</b></p>

<p><i>val is_in_char_set</i> : <b>CamlinternalFormatBasics.char_set -&gt; char -&gt; bool</b></p>

<p><i>val rev_char_set</i> : <b>CamlinternalFormatBasics.char_set -&gt; CamlinternalFormatBasics.char_set</b></p>

<p><i>type mutable_char_set</i> = <b>bytes</b></p>

<p><i>val create_char_set</i> : <b>unit -&gt; mutable_char_set</b></p>

<p><i>val add_in_char_set</i> : <b>mutable_char_set -&gt; char -&gt; unit</b></p>

<p><i>val freeze_char_set</i> : <b>mutable_char_set -&gt; CamlinternalFormatBasics.char_set</b></p>

<p><i>type</i> <b>('a, 'b, 'c, 'd, 'e, 'f)</b> <i>param_format_ebb</i> = <br/> | Param_format_EBB <b>:</b> <b>('x -&gt; 'a0, 'b0, 'c0, 'd0, 'e0, 'f0) CamlinternalFormatBasics.fmt</b> <b>-&gt;</b> <b>('a0, 'b0, 'c0, 'd0, 'e0, 'f0) param_format_ebb</b></p>

<p><i>val param_format_of_ignored_format</i> : <b>('a, 'b, 'c, 'd, 'y, 'x) CamlinternalFormatBasics.ignored -&gt;</b> <b>('x, 'b, 'c, 'y, 'e, 'f) CamlinternalFormatBasics.fmt -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) param_format_ebb</b></p>

<p><i>type</i> <b>('b, 'c)</b> <i>acc_formatting_gen</i> = <br/> | Acc_open_tag <b>of</b> <b>('b, 'c) acc</b> <br/> | Acc_open_box <b>of</b> <b>('b, 'c) acc</b></p>

<p><i>type</i> <b>('b, 'c)</b> <i>acc</i> = <br/> | Acc_formatting_lit <b>of</b> <b>('b, 'c) acc * CamlinternalFormatBasics.formatting_lit</b> <br/> | Acc_formatting_gen <b>of</b> <b>('b, 'c) acc</b> <b>* ('b, 'c) acc_formatting_gen</b> <br/> | Acc_string_literal <b>of</b> <b>('b, 'c) acc * string</b> <br/> | Acc_char_literal <b>of</b> <b>('b, 'c) acc * char</b> <br/> | Acc_data_string <b>of</b> <b>('b, 'c) acc * string</b> <br/> | Acc_data_char <b>of</b> <b>('b, 'c) acc * char</b> <br/> | Acc_delay <b>of</b> <b>('b, 'c) acc * ('b -&gt; 'c)</b> <br/> | Acc_flush <b>of</b> <b>('b, 'c) acc</b> <br/> | Acc_invalid_arg <b>of</b> <b>('b, 'c) acc * string</b> <br/> | End_of_acc</p>

<p><i>type</i> <b>('a, 'b)</b> <i>heter_list</i> = <br/> | Cons <b>:</b> <b>'c * ('a0, 'b0) heter_list</b> <b>-&gt;</b> <b>('c -&gt; 'a0, 'b0) heter_list</b> <br/> | Nil <b>:</b> <b>('b1, 'b1) heter_list</b></p>

<p><i>type</i> <b>('b, 'c, 'e, 'f)</b> <i>fmt_ebb</i> = <br/> | Fmt_EBB <b>:</b> <b>('a, 'b0, 'c0, 'd, 'e0, 'f0) CamlinternalFormatBasics.fmt</b> <b>-&gt;</b> <b>('b0, 'c0, 'e0, 'f0) fmt_ebb</b></p>

<p><i>val make_printf</i> : <b>(('b, 'c) acc -&gt; 'd) -&gt;</b> <b>('b, 'c) acc -&gt;</b> <b>('a, 'b, 'c, 'c, 'c, 'd) CamlinternalFormatBasics.fmt -&gt; 'a</b></p>

<p><i>val make_iprintf</i> : <b>('s -&gt; 'f) -&gt;</b> <b>'s -&gt; ('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.fmt -&gt; 'a</b></p>

<p><i>val output_acc</i> : <b>out_channel -&gt;</b> <b>(out_channel, unit) acc -&gt; unit</b></p>

<p><i>val bufput_acc</i> : <b>Buffer.t -&gt; (Buffer.t, unit) acc -&gt; unit</b></p>

<p><i>val strput_acc</i> : <b>Buffer.t -&gt; (unit, string) acc -&gt; unit</b></p>

<p><i>val type_format</i> : <b>('x, 'b, 'c, 't, 'u, 'v) CamlinternalFormatBasics.fmt -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.fmtty -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.fmt</b></p>

<p><i>val fmt_ebb_of_string</i> : <b>?legacy_behavior:bool -&gt;</b> <b>string -&gt; ('b, 'c, 'e, 'f) fmt_ebb</b></p>

<p><i>val format_of_string_fmtty</i> : <b>string -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.fmtty -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.format6</b></p>

<p><i>val format_of_string_format</i> : <b>string -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.format6 -&gt;</b> <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.format6</b></p>

<p><i>val char_of_iconv</i> : <b>CamlinternalFormatBasics.int_conv -&gt; char</b></p>

<p><i>val string_of_formatting_lit</i> : <b>CamlinternalFormatBasics.formatting_lit -&gt; string</b></p>

<p><i>val string_of_fmtty</i> : <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.fmtty -&gt; string</b></p>

<p><i>val string_of_fmt</i> : <b>('a, 'b, 'c, 'd, 'e, 'f) CamlinternalFormatBasics.fmt -&gt; string</b></p>

<p><i>val open_box_of_string</i> : <b>string -&gt; int * CamlinternalFormatBasics.block_type</b></p>

<p><i>val symm</i> : <b>('a1, 'b1, 'c1, 'd1, 'e1, 'f1, 'a2, 'b2, 'c2, 'd2, 'e2, 'f2)</b> <b>CamlinternalFormatBasics.fmtty_rel -&gt;</b> <b>('a2, 'b2, 'c2, 'd2, 'e2, 'f2, 'a1, 'b1, 'c1, 'd1, 'e1, 'f1)</b> <b>CamlinternalFormatBasics.fmtty_rel</b></p>

<p><i>val trans</i> : <b>('a1, 'b1, 'c1, 'd1, 'e1, 'f1, 'a2, 'b2, 'c2, 'd2, 'e2, 'f2)</b> <b>CamlinternalFormatBasics.fmtty_rel -&gt;</b> <b>('a2, 'b2, 'c2, 'd2, 'e2, 'f2, 'a3, 'b3, 'c3, 'd3, 'e3, 'f3)</b> <b>CamlinternalFormatBasics.fmtty_rel -&gt;</b> <b>('a1, 'b1, 'c1, 'd1, 'e1, 'f1, 'a3, 'b3, 'c3, 'd3, 'e3, 'f3)</b> <b>CamlinternalFormatBasics.fmtty_rel</b></p>

<p><i>val recast</i> : <b>('a1, 'b1, 'c1, 'd1, 'e1, 'f1) CamlinternalFormatBasics.fmt -&gt;</b> <b>('a1, 'b1, 'c1, 'd1, 'e1, 'f1, 'a2, 'b2, 'c2, 'd2, 'e2, 'f2)</b> <b>CamlinternalFormatBasics.fmtty_rel -&gt;</b> <b>('a2, 'b2, 'c2, 'd2, 'e2, 'f2) CamlinternalFormatBasics.fmt</b></p>
