---
title: "llvm-rtdyld(1)"
name: "llvm-rtdyld"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-rtdyld/"
description: "llvm-rtdyld – manual page for llvm-rtdyld 22"
---

<p>llvm-rtdyld – manual page for llvm-rtdyld 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: llvm MC-JIT tool</p>
<p>USAGE: llvm-rtdyld [options] &lt;input files&gt; <b>--args</b> &lt;program arguments&gt;...</p>
<p>OPTIONS:</p>
<p>Color Options:</p>
<p><b>--color</b> - Use colors in output (default=autodetect)</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>RTDyld Options:</p>
<p><b>--args</b> &lt;string&gt;... - &lt;program arguments&gt;...</p>
<p><b>--check=</b>&lt;string&gt; - File containing RuntimeDyld verifier checks.</p>
<p><b>--dylib=</b>&lt;string&gt; - Add library.</p>
<p><b>--entry=</b>&lt;string&gt; - Function to call as entry point.</p>
<p><b>--mcpu=</b>&lt;cpu-name&gt; - Target a specific cpu type (<b>-mcpu</b>=<i>help</i> for details)</p>
<p><b>--preallocate=</b>&lt;ulong&gt; - Allocate memory upfront rather than on-demand</p>
<p><b>--show-times</b> - Show times for llvm-rtdyld phases</p>
<p><b>--triple=</b>&lt;string&gt; - Target triple for disassembler</p>
<dl> 
 
<dd>Action to perform:</dd>
</dl>
<p><b>--execute</b> - Load, link, and execute the inputs.</p>
<p><b>--printline</b> - Load, link, and print line information for each function.</p>
<p><b>--printdebugline</b> - Load, link, and print line information for each function using the debug object</p>
<p><b>--printobjline</b> - Like <b>-printlineinfo</b> but does not load the object first</p>
<p><b>--verify</b> - Load, link and verify the resulting memory image.</p>
