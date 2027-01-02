---
title: "macro8x(1)"
name: "macro8x"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macro8x/"
description: "macro8x – PDP8 macro assembler"
---

<p>macro8x – PDP8 macro assembler</p> <h2>SYNOPSIS</h2>
<pre><code>macro8x [ -d -m -p -r -x ] inputfile inputfile...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>macro8x</b> command. This is a cross-assembler to for PDP/8 assembly language programs. It will produce an output file in bin format, rim format, and using the appropriate pseudo-ops, a combination of rim and bin formats. A listing file is always produced and with an optional symbol table and/or a symbol cross-reference (concordance). The permanent symbol table can be output in a form that may be read back in so a customized permanent symbol table can be produced. Any detected errors are output to a separate file giving the filename in which they were detected along with the line number, column number and error message as well as marking the error in the listing file. <br/> The following file name extensions are used: <br/> .pal source code (input) <br/> .lst assembly listing (output) <br/> .bin assembly output in DEC's bin format (output) <br/> .rim assembly output in DEC's rim format (output) <br/> .err assembly errors detected (if any) (output) <br/> .prm permanent symbol table in form suitable for reading after the EXPUNGE pseudo-op.</p> <h2>OPTIONS</h2><p> -d Dump the symbol table at end of assembly <br/> -m Print macro expansions. <br/> -p Generate a file with the permanent symbols in it. <br/> (To get the current symbol table, assemble a file than has only <br/> a $ in it.) <br/> -r Produce output in rim format (default is bin format) <br/> -x Generate a cross-reference (concordance) of user symbols.</p> <h2>DIAGNOSTICS</h2>
<p>Assembler error diagnostics are output to an error file and inserted in the listing file. Each line in the error file has the form</p>
<p> <br/> &lt;filename&gt;(&lt;line&gt;:&lt;col&gt;) : error: &lt;message&gt; at Loc = &lt;loc&gt;</p>
<p>An example error message is:</p>
<p> <br/> bintst.pal(17:9) : error: undefined symbol &quot;UNDEF&quot; at Loc = 07616</p>
<p>The error diagnostics put in the listing start with a two character error code (if appropriate) and a short message. A carat '^' is placed under the item in error if appropriate.</p>
<p>An example error message is:</p>
<p> <br/> 17 07616 3000 DCA UNDEF <br/> UD undefined ^ <br/> 18 07617 1777 TAD I DUMMY</p>
<p>When an indirect is generated, an at character '@' is placed after the the instruction value in the listing as an indicator as follows:</p>
<p> <br/> 14 03716 1777@ TAD OFFPAG</p>
<p>Undefined symbols are marked in the symbol table listing by prepending a '?' to the symbol. Redefined symbols are marked in the symbol table listing by prepending a '#' to the symbol. Examples are:</p>
<p> <br/> #REDEF 04567 <br/> SWITCH 07612 <br/> ?UNDEF 00000</p>
<p>Refer to the (source) code for the diagnostic messages generated.</p> <h2>BUGS</h2>
<p>Only a minimal effort has been made to keep the listing format anything like the PAL-8 listing format. The operation of the conditional assembly pseudo-ops may not function exactly as the DEC versions. I did not have any examples of these so the implementation is my interpretation of how they should work.</p>
<p>The RIMPUNch and BINPUNch pseudo-ops do not change the binary output file type that was specified on startup. This was intentional and allows rim formatted data to be output prior to the actual binary formatted data. On UN*X style systems, the same effect can be achieved by using the &quot;cat&quot; command, but on DOS/Windows systems, doing this was a major chore.</p>
<p>The floating point input does not generate values exactly as the DEC compiler does. I worked out several examples by hand and believe that this implementation is slightly more accurate. If I am mistaken, let me know and, if possible, a better method of generating the values.</p> <h2>HISTORICAL NOTE</h2>
<p>This assembler was written to support the fleet of PDP-8 systems used by the Bay Area Rapid Transit System. As of early 1997, this includes about 40 PDP-8/E systems driving the train destination signs in passenger stations.</p> <h2>AUTHOR</h2><p> Gary A. Messenbrink &lt;gary@netcom.com&gt; <br/> MACRO8X modifications: Bob Supnik &lt;bob.supnik@ljo.dec.com</p>
<p>This manual page was written by Vince Mulhollon &lt;vlm@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
