---
title: "murphi2smv(1)"
name: "murphi2smv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-murphi2smv/"
description: "murphi2smv – translate a Murphi model to SMV"
---

<p>murphi2smv – translate a Murphi model to SMV</p> <h2>SYNOPSIS</h2>
<pre><code>murphi2smv [--output FILE | -o FILE] FILE</code></pre><h2>DESCRIPTION</h2>
<p>The utility <b>murphi2smv</b> is bundled with the model checker Rumur and can be used to translate a Murphi model into the input format to the NuSMV model checker. See <b>rumur(1)</b> for more information about Rumur or Murphi.</p> <h2>OPTIONS</h2>
<p><b>--help</b> or <b>-?</b></p>
<p>Display usage information.</p>
<p><b>--numeric-type</b> [<b>integer</b> | <b>word</b>] or <b>-n</b> [<b>integer</b> | <b>word</b>]</p>
<p>Set the SMV type used for ranges, scalarsets and numeric literals. This can be either <i>integer</i> to use native integers or <i>word</i> to use bit-vectors. If this option is omitted, one is chosen automatically based on the content of the input model.</p>
<p><b>--output</b> <i>FILE</i> or <b>-o</b> <i>FILE</i></p>
<p>Set the path to write the output SMV model to. If this argument is omitted, output is written to standard out.</p>
<p><b>--quiet</b> or <b>-q</b></p>
<p>Silence warning diagnostics.</p>
<p><b>--verbose or </b><b>-v</b></p>
<p>Report extra debugging information.</p>
<p><b>--version</b></p>
<p>Display version information and exit.</p> <h2>NOTES</h2>
<p>Translation to SMV is imprecise because the semantics of model execution in SMV are significantly different to Murphi. <b>murphi2smv</b> should not be expected to give you a ready-to-run SMV model. Rather it gives you an initial rough translation that you will need to edit to form a runnable model.</p> <h2>LIMITATIONS</h2>
<p>Murphi type declarations have no exact equivalent in SMV. These are handled by propagating and expanding them inline. This is done purely syntactically, which can lead to unexpected or incorrect results if your input model has symbols that shadow other symbols.</p>
<p>The following Murphi constructs have no equivalent in SMV and are emitted as a placeholder comment:</p> <dl> 
<dt>•</dt> 
<dd><b>alias</b> declarations</dd> 
<dt>•</dt> 
<dd><b>alias</b> rules</dd> 
<dt>•</dt> 
<dd><b>alias</b> statements</dd> 
<dt>•</dt> 
<dd><b>assume</b>, <b>cover</b>, and <b>liveness</b> properties</dd> 
<dt>•</dt> 
<dd><b>clear</b> statements</dd> 
<dt>•</dt> 
<dd><b>error</b> statements</dd> 
<dt>•</dt> 
<dd><b>exists</b> expressions</dd> 
<dt>•</dt> 
<dd><b>for</b> loops</dd> 
<dt>•</dt> 
<dd><b>forall</b> expressions</dd> 
<dt>•</dt> 
<dd><b>function</b>s, <b>procedure</b>s, and calls to these</dd> 
<dt>•</dt> 
<dd><b>if</b> statements</dd> 
<dt>•</dt> 
<dd><b>isundefined</b> statements</dd> 
<dt>•</dt> 
<dd><b>property</b> statements</dd> 
<dt>•</dt> 
<dd>quantifiers</dd> 
<dt>•</dt> 
<dd><b>record</b> definitions</dd> 
<dt>•</dt> 
<dd>simple <b>rule</b>s</dd> 
<dt>•</dt> 
<dd><b>ruleset</b>s</dd> 
<dt>•</dt> 
<dd><b>switch</b> statements</dd> 
<dt>•</dt> 
<dd><b>undefine</b> statements</dd> 
<dt>•</dt> 
<dd><b>while</b> statements</dd>
</dl> <p>You will need to either rephrase your input model to avoid these features or edit the generated SMV after generation.</p>
<p>Rumur supports integers up to 64-bit in width. SMV integers are only 32-bit. There are no checks that the numbers or calculations in the input model fit in 32-bit. This may result in constants or calculations in the generated SMV that overflow.</p>
<p>Murphi rule-local declarations and variables have no equivalent in SMV. These are emitted using SMV syntax but will need to be moved to a valid location within the SMV output.</p> <h2>SEE ALSO</h2>
<p>rumur(1)</p> <h2>AUTHOR</h2>
<p>All comments, questions and complaints should be directed to Matthew Fernandez &lt;matthew.fernandez@gmail.com&gt;.</p> <h2>LICENSE</h2>
<p>This is free and unencumbered software released into the public domain.</p>
<p>Anyone is free to copy, modify, publish, use, compile, sell, or distribute this software, either in source code form or as a compiled binary, for any purpose, commercial or non-commercial, and by any means.</p>
<p>In jurisdictions that recognize copyright laws, the author or authors of this software dedicate any and all copyright interest in the software to the public domain. We make this dedication for the benefit of the public at large and to the detriment of our heirs and successors. We intend this dedication to be an overt act of relinquishment in perpetuity of all present and future rights to this software under copyright law.</p>
<p>THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>For more information, please refer to &lt;http://unlicense.org&gt;</p>
