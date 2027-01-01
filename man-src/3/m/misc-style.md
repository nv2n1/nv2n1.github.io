---
title: "Misc.Style(3)"
name: "misc-style"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misc-style/"
description: "Misc.Style – no description"
---

<p>Misc.Style – no description</p> <h2>Module</h2>
<p>Module Misc.Style</p> <h2>Documentation</h2>
<p>Module <b>Style</b> <br/> : <b>sig end</b></p>

<p><i>type color</i> = <br/> | Black <br/> | Red <br/> | Green <br/> | Yellow <br/> | Blue <br/> | Magenta <br/> | Cyan <br/> | White</p>

<p><i>type style</i> = <br/> | FG <b>of</b> <b>color</b> <br/> | BG <b>of</b> <b>color</b> <br/> | Bold <br/> | Reset</p>

<p><i>type Format.stag</i> += <br/> | Style <b>of</b> <b>style list</b></p>

<p><i>val ansi_of_style_l</i> : <b>style list -&gt; string</b></p>

<p><i>type tag_style</i> = { <br/> ansi : <b>style list</b> ; <br/> text_open : <b>string</b> ; <br/> text_close : <b>string</b> ; <br/> }</p>

<p><i>type styles</i> = { <br/> error : <b>tag_style</b> ; <br/> warning : <b>tag_style</b> ; <br/> loc : <b>tag_style</b> ; <br/> hint : <b>tag_style</b> ; <br/> inline_code : <b>tag_style</b> ; <br/> }</p>

<p><i>val hint</i> : <b>Format_doc.formatter -&gt; unit</b></p>

<p><i>val as_inline_code</i> : <b>'a Format_doc.printer -&gt; 'a Format_doc.printer</b></p>

<p><i>val inline_code</i> : <b>string Format_doc.printer</b></p>

<p><i>val default_styles</i> : <b>styles</b></p>

<p><i>val get_styles</i> : <b>unit -&gt; styles</b></p>

<p><i>val set_styles</i> : <b>styles -&gt; unit</b></p>

<p><i>val setup</i> : <b>Misc.Color.setting option -&gt; unit</b></p>

<p><i>val set_tag_handling</i> : <b>Format.formatter -&gt; unit</b></p>
