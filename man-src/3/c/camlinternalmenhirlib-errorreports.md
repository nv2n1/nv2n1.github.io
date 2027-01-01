---
title: "CamlinternalMenhirLib.ErrorReports(3)"
name: "camlinternalmenhirlib-errorreports"
section: "3"
letter: "c"
url: "/docs/linux/man/3-camlinternalmenhirlib-errorreports/"
description: "CamlinternalMenhirLib.ErrorReports – no description"
---

<p>CamlinternalMenhirLib.ErrorReports – no description</p> <h2>Module</h2>
<p>Module CamlinternalMenhirLib.ErrorReports</p> <h2>Documentation</h2>
<p>Module <b>ErrorReports</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>'a</b> <i>buffer</i></p>

<p><i>val wrap</i> : <b>(Lexing.lexbuf -&gt; 'token) -&gt;</b> <b>(Lexing.position * Lexing.position)</b> <b>buffer * (Lexing.lexbuf -&gt; 'token)</b></p>

<p><i>val wrap_supplier</i> : <b>(unit -&gt; 'token * Lexing.position * Lexing.position) -&gt;</b> <b>(Lexing.position * Lexing.position)</b> <b>buffer *</b> <b>(unit -&gt; 'token * Lexing.position * Lexing.position)</b></p>

<p><i>val show</i> : <b>('a -&gt; string) -&gt; 'a buffer -&gt; string</b></p>

<p><i>val last</i> : <b>'a buffer -&gt; 'a</b></p>

<p><i>val extract</i> : <b>string -&gt; Lexing.position * Lexing.position -&gt; string</b></p>

<p><i>val sanitize</i> : <b>string -&gt; string</b></p>

<p><i>val compress</i> : <b>string -&gt; string</b></p>

<p><i>val shorten</i> : <b>int -&gt; string -&gt; string</b></p>

<p><i>val expand</i> : <b>(int -&gt; string) -&gt; string -&gt; string</b></p>
