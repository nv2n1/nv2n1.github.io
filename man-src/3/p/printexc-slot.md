---
title: "Printexc.Slot(3)"
name: "printexc-slot"
section: "3"
letter: "p"
url: "/docs/linux/man/3-printexc-slot/"
description: "Printexc.Slot – no description"
---

<p>Printexc.Slot – no description</p> <h2>Module</h2>
<p>Module Printexc.Slot</p> <h2>Documentation</h2>
<p>Module <b>Slot</b> <br/> : <b>sig end</b></p>

<p><b>Since</b> 4.02</p>

<p><i>type t</i> = <b>Printexc.backtrace_slot</b></p>

<p><i>val is_raise</i> : <b>t -&gt; bool</b></p>

<p><b>is_raise slot</b> is <b>true</b> when <b>slot</b> refers to a raising point in the code, and <b>false</b> when it comes from a simple function call.</p>

<p><b>Since</b> 4.02</p>

<p><i>val is_inline</i> : <b>t -&gt; bool</b></p>

<p><b>is_inline slot</b> is <b>true</b> when <b>slot</b> refers to a call that got inlined by the compiler, and <b>false</b> when it comes from any other context.</p>

<p><b>Since</b> 4.04</p>

<p><i>val location</i> : <b>t -&gt; Printexc.location option</b></p>

<p><b>location slot</b> returns the location information of the slot, if available, and <b>None</b> otherwise.</p>
<p>Some possible reasons for failing to return a location are as follow:</p>
<p>-the slot corresponds to a compiler-inserted raise</p>
<p>-the slot corresponds to a part of the program that has not been compiled with debug information ( <b>-g</b> )</p>

<p><b>Since</b> 4.02</p>

<p><i>val name</i> : <b>t -&gt; string option</b></p>

<p><b>name slot</b> returns the name of the function or definition enclosing the location referred to by the slot.</p>

<p><b>name slot</b> returns None if the name is unavailable, which may happen for the same reasons as <b>location</b> returning None.</p>

<p><b>Since</b> 4.11</p>

<p><i>val format</i> : <b>int -&gt; t -&gt; string option</b></p>

<p><b>format pos slot</b> returns the string representation of <b>slot</b> as <b>raw_backtrace_to_string</b> would format it, assuming it is the <b>pos</b> -th element of the backtrace: the <b>0</b> -th element is pretty-printed differently than the others.</p>
<p>Whole-backtrace printing functions also skip some uninformative slots; in that case, <b>format pos slot</b> returns <b>None</b> .</p>

<p><b>Since</b> 4.02</p>
