---
title: "yasm_parsers(7)"
name: "yasm_parsers"
section: "7"
letter: "y"
url: "/docs/linux/man/7-yasm_parsers/"
description: "yasm_parsers – Yasm Supported Parsers (Assembler Syntaxes)"
---

<p>yasm_parsers – Yasm Supported Parsers (Assembler Syntaxes)</p> <h2>SYNOPSIS</h2>
<pre><code>yasm -p parser
    [-r preproc] ...</code></pre><h2>DESCRIPTION</h2>
<p>The standard Yasm distribution includes a number of modules for different parsers (assembler syntaxes).</p>
<p>The parser is selected on the <b><a href="/docs/linux/man/1-yasm/">yasm</a></b>(1) command line by use of the <b>-p </b><b></b><i>parser</i> command line option.</p> <h2>NASM PARSER</h2>
<p>NASM syntax, selected with <b>-p nasm</b>, is the most full-featured syntax supported by Yasm. Yasm is nearly 100% compatible with NASM for 16-bit and 32-bit x86 code. Yasm additionally supports 64-bit AMD64 code with Yasm extensions to the NASM syntax; see <b><a href="/docs/linux/man/7-yasm_arch/">yasm_arch</a></b>(7) for details. NASM syntax is the Yasm default.</p> <h2>GAS PARSER</h2>
<p>The GNU Assembler (GAS) is the de-facto cross-platform assembler for modern Unix systems, and is used as the backend for the GCC compiler. Yasm´s support for GAS syntax is moderately good, although immature: not all directives are supported, and only 32-bit x86 and AMD64 architectures are supported. Nearly all of the GAS preprocessor is also supported. Yasm´s GAS syntax support is good enough to handle essentially all x86 and AMD64 GCC compiler output. The GAS parser can be selected with <b>-p gas</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-yasm/">yasm</a></b>(1), <b><a href="/docs/linux/man/7-yasm_arch/">yasm_arch</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Peter Johnson</b> &lt;peter@tortall.net&gt;</p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Peter Johnson</p>
