---
title: "ctags-universal-lang-asm(7)"
name: "ctags-universal-lang-asm"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-asm/"
description: "ctags-lang-asm – Random notes about tagging Assembly language source code with Universal Ctags"
---

<p>ctags-lang-asm - Random notes about tagging Assembly language source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+Asm ...
ctags ... --language-force=Asm ...
ctags ... --map-Asm=+.asm ...
ctags ... --map-Asm=+.ASM ...
ctags ... --map-Asm=+.s ...
ctags ... --map-Asm=+.S ...</code></pre><h2>DESCRIPTION</h2>
<p>This man page gathers random notes about tagging assembly language source code.</p>
<p>The parser of Universal Ctags has been extended to support the source code to be processed with <i>GNU assembler</i> (<i>Gas</i>).</p> <h2>PARAMETERS</h2>
<p>The Asm parser has some parameters for adapting it to different assembler implementations.</p>
<p>Writing a parser for assembly language source code is not easy because the syntax for the language differ depending on the implementations of assemblers and target CPU architectures. For example, in <i>NASM</i>, <i>;</i> is a starter of a line comment. On the other hand, in Gas for i386, <i>;</i> is a line separator. The parameters explained this man page are for mitigating the gaps of syntax.</p>
<p>Use <b>--param-Asm.{parameter}={value}</b> option for adjusting the value for a parameter. For example:</p> 
<pre>$ ctags ... --param-Asm.runCPreProcessor=false ...
</pre>
<p>This command line sets <b>false</b> to <b>runCPreProcessor</b> parameter.</p>
<p><b>--list-params=Asm</b> lists available parameters available in the Asm parser.</p> <h3><b>runCPreProcessor</b>: running C preprocessor</h3>
<p>By default, the CPreProcessor parser processes the assembly language source code before the Asm parser does.</p>
<p>The main effects of running the CPreProcessor parser;</p> <ul> <li>lines started from <i>//</i> are stripped as comments,</li> <li>areas surrounded by the pair of <i>/*</i> and <i>*/</i> are stripped as comments, and</li> <li>macros defined with <i>#define</i> are extracted as tags.</li>
</ul><p>Set <b>runCPreProcessor</b> to <b>false</b> for disabling the CPreProcessor parser running before the Asm parser.</p> <h3><b>commentCharsAtBOL</b>: adjusting line comment starter at the beginning of line</h3>
<p>By default, the Asm parser ignores lines starting from <i>;</i>, <i>*</i>, or <i>@</i> as comments. <i>//</i> is also ignored if <i>runCPreProcessor</i> is <i>true</i>.</p>
<p><b>commentCharsAtBOL</b> is for changing the characters for line comments. <i>BOL</i> is acronym standing for &quot;the beginning of line.&quot; The characters act as comment starters only if they are at the beginning of lines.</p>
<p>The next example if for assembler input using <i>!</i> and <i>&gt;</i> as the comment starter:</p> 
<pre>$ ctags ... --param-Asm.commentCharsAtBOL='!&gt;' ...
</pre>
<h3><b>commentCharsInMOL</b>: adjusting line comment starter in the middle of line</h3>
<p>Some dialects of assemblers support comments starting from the middle of line. A <i>;</i> character starts a comment anywhere on the line in Gas for CRIS for example.</p>
<p><b>commentCharsInMOL</b> is for specifying the character for line comments. <i>MOL</i> is acronym standing for &quot;the middle of line.&quot; Unlike characters specified with <b>commentCharsAtBOL</b>, the characters specified with <b>commentCharsInMOL</b> act as comment starts even if they are in the middle of lines.</p>
<p>By default, the Asm parser has no <b>commentCharsInMOL</b> characters.</p> <h3><b>extraLinesepChars</b>: adding line separators</h3>
<p>The Asm parser processes its input line-oriented way. By default, the parser recognizes <i>n</i> as a line separator. <b>extraLinesepChars</b> is for adding more line separators.</p>
<p>In Gas for AArch64, the <i>;</i> character can be used as line separators. The next example for adjusting the Asm parser to the extra line separator:</p> 
<pre>$ ctags ... --param-Asm.extraLinesepChars=';' ...
</pre>
<h2>EXPANDING C PREPROCESSOR MACROS</h2>
<p>The Asm parser has the ability to expand <b>C preprocessor macros</b> before parsing.</p>
<p><b>Note:</b></p> <p>Don't confuse C preprocessor macros and assembler implementation specific macros. The Asm parser expands only C preprocessor macros.</p><p>Specifying following options are must for expansion:</p> 
<pre>--param-Asm.runCPreProcessor=true
--fields=+{signature}
--fields-CPreProcessor=+{macrodef}
</pre>
<p>With the above options, the parser expands macros defined in command line with <b>-D</b> option. See <a href="/docs/linux/man/1-ctags/">ctags</a>(1) about the way to define a macro with the <b>-D</b> option.</p>
<p>With <b>--param-CPreProcessor._expand=1</b> option, the parser expands macros defined in the current input file in addition to macros defined with the <b>-D</b> option.</p>
<p>Though the parser expands macros, the parser doesn't extract language objects like labels as you expect. You must adjust the parser specific parameters to utilize the macro expansion feature effectively. See</p> <h3>An example of macro expansion</h3>
<p>&quot;input.S&quot;</p> 
<pre>#define ENTRY(LABEL) .global LABEL      ;\
LABEL
ENTRY(main):
        nop
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --param-Asm.useCPreProcessor=1 --param-CPreProcessor._expand=1 --fields=+{signature} --fields-CPreProcessor=+{macrodef} --param-Asm.extraLinesepChars=; --fields-CPreProcessor=+{macrodef} input.S&quot;</p> 
<pre>ENTRY   input.S /^#define ENTRY(/;&quot;     d       file:   signature:(LABEL)       macrodef:.global LABEL ;LABEL
main    input.S /^ENTRY(main):$/;&quot;      l
main    input.S /^ENTRY(main):$/;&quot;      s
</pre>
<p>The definition of <i>ENTRY</i> assumes <i>;</i> is a line separator in the host assembly language. <b>--param-Asm.extraLinesepChars=;</b> is for satisfying the assumption in ctags side.</p> <h3>Known limitations</h3>
<p>The parser has no ability to expand the macros defined outside of the current input file. The parser doesn't consider <i>#undef</i> when expanding.</p> <h2>VERSIONS</h2> <h3>Change since &quot;0.0&quot;</h3> <dl> 
<dt>•</dt> 
<dd>The kind <b>section</b> is deleted. The section specified with <i>.section</i> directive as tagged as <b>placement</b> role of <b>section</b> kind of <b>Asm</b> language. These kind and role are deleted. <p>Instead, it is tagged as <b>destination</b> role of <b>inputSection</b> kind of <b>LdScript</b> language.</p> </dd>
</dl><h2>SEE ALSO</h2>
<p>ctags(1), ctags-lang-asm(7), Info entries for GNU assembler</p>
