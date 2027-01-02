---
title: "picotool-otp-list(1)"
name: "picotool-otp-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-otp-list/"
description: "picotool-otp-list – List matching known registers/fields"
---

<p>picotool-otp-list – List matching known registers/fields</p> <h2>SYNOPSIS</h2>
<pre><code>picotool otp list [-p] [-n] [-f] [-i &lt;filename&gt;] [&lt;selector&gt;..]</code></pre><h2>OPTIONS</h2>
<p>Row/Field Selection</p>
<dl> 
<dt><b>-p</b>, <b>--pages</b></dt> 
<dd>Show page number/page row number</dd> 
<dt><b>-n</b>, <b>--no-descriptions</b></dt> 
<dd>Don’t show descriptions</dd> 
<dt><b>-f</b>, <b>--field-descriptions</b></dt> 
<dd>Show all field descriptions</dd> 
<dt><b>-i</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Include extra otp definition</dd> 
<dt>&lt;<i>selector</i>&gt;</dt> 
<dd>The row/field selector, each of which can select a whole row:</dd>
</dl>
<p>ROW_NAME to select a whole row by name. ROW_NUMBER to select a whole row by number. PAGE:PAGE_ROW_NUMBER to select a whole row by page and number within page.</p>
<p>... or can select a single field/subset of a row (where ROW_SEL is one of the above row selectors):</p>
<p>ROW_SEL.FIELD_NAME to select a field within a row by name. ROW_SEL.n-m to select a range of bits within a row. ROW_SEL.n to select a single bit within a row. .FIELD_NAME to select any row’s field by name.</p>
<p>.. or can select multiple rows by using blank or `*' for PAGE or PAGE_ROW_NUMBER</p>
