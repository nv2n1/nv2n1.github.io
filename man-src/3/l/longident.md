---
title: "Longident(3)"
name: "longident"
section: "3"
letter: "l"
url: "/docs/linux/man/3-longident/"
description: "Longident – Long identifiers, used in parsetree."
---

<p>Longident – Long identifiers, used in parsetree.</p> <h2>Module</h2>
<p>Module Longident</p> <h2>Documentation</h2>
<p>Module <b>Longident</b> <br/> : <b>sig end</b></p>

<p>Long identifiers, used in parsetree.</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>
<p>To print a longident, see <b>Pprintast.longident</b> , using <b>Format.asprintf</b> to convert to a string.</p>

<p><i>type t</i> = <br/> | Lident <b>of</b> <b>string</b> <br/> | Ldot <b>of</b> <b>t Location.loc * string Location.loc</b> <br/> | Lapply <b>of</b> <b>t Location.loc * t Location.loc</b></p>

<p><i>val same</i> : <b>t -&gt; t -&gt; bool</b></p>

<p><b>same t t'</b> compares the longidents <b>t</b> and <b>t'</b> without taking locations into account.</p>

<p><i>val flatten</i> : <b>t -&gt; string list</b></p>

<p><i>val unflatten</i> : <b>string list -&gt; t option</b></p>
<p>For a non-empty list <b>l</b> , <b>unflatten l</b> is <b>Some lid</b> where <b>lid</b> is the long identifier created by concatenating the elements of <b>l</b> with <b>Ldot</b> . <b>unflatten []</b> is <b>None</b> .</p>

<p><i>val last</i> : <b>t -&gt; string</b></p>

<p><i>val parse</i> : <b>string -&gt; t</b></p>
<p><b>Deprecated.</b> this function may misparse its input, use &quot;Parse.longident&quot; or &quot;Longident.unflatten&quot;</p>

<p>This function is broken on identifiers that are not just &quot;Word.Word.word&quot;; for example, it returns incorrect results on infix operators and extended module paths.</p>
<p>If you want to generate long identifiers that are a list of dot-separated identifiers, the function <b>Longident.unflatten</b> is safer and faster. <b>Longident.unflatten</b> is available since OCaml 4.06.0.</p>
<p>If you want to parse any identifier correctly, use the long-identifiers functions from the <b>Parse</b> module, in particular <b>Parse.longident</b> . They are available since OCaml 4.11, and also provide proper input-location support.</p>
