---
title: "Profile(3)"
name: "profile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-profile/"
description: "Profile – Compiler performance recording"
---

<p>Profile – Compiler performance recording</p> <h2>Module</h2>
<p>Module Profile</p> <h2>Documentation</h2>
<p>Module <b>Profile</b> <br/> : <b>sig end</b></p>

<p>Compiler performance recording</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type file</i> = <b>string</b></p>

<p><i>val reset</i> : <b>unit -&gt; unit</b></p>
<p>erase all recorded profile information</p>

<p><i>val record_call</i> : <b>?accumulate:bool -&gt; string -&gt; (unit -&gt; 'a) -&gt; 'a</b></p>

<p><b>record_call pass f</b> calls <b>f</b> and records its profile information.</p>

<p><i>val record</i> : <b>?accumulate:bool -&gt; string -&gt; ('a -&gt; 'b) -&gt; 'a -&gt; 'b</b></p>

<p><b>record pass f arg</b> records the profile information of <b>f arg</b></p>

<p><i>type column</i> = <b>[ `Abs_top_heap | `Alloc | `Time | `Top_heap ]</b></p>

<p><i>val print</i> : <b>Format.formatter -&gt; column list -&gt; unit</b></p>
<p>Prints the selected recorded profiling information to the formatter.</p>

<p>Command line flags</p>
<p><i>val options_doc</i> : <b>string</b></p>

<p><i>val all_columns</i> : <b>column list</b></p>

<p>A few pass names that are needed in several places, and shared to avoid typos.</p>
<p><i>val generate</i> : <b>string</b></p>

<p><i>val transl</i> : <b>string</b></p>

<p><i>val typing</i> : <b>string</b></p>
