---
title: "murphi2uclid(1)"
name: "murphi2uclid"
section: "1"
letter: "m"
url: "/docs/linux/man/1-murphi2uclid/"
description: "murphi2uclid – translate a Murphi model to Uclid5"
---

<p>murphi2uclid – translate a Murphi model to Uclid5</p> <h2>SYNOPSIS</h2>
<pre><code>murphi2uclid [--output FILE | -o FILE] FILE</code></pre><h2>DESCRIPTION</h2>
<p>The utility <b>murphi2uclid</b> is bundled with the model checker Rumur and can be used to translate a Murphi model into a Uclid5 model. See <b>rumur(1)</b> for more information about Rumur or Murphi.</p> <h2>OPTIONS</h2>
<p><b>--help</b> or <b>-?</b></p>
<p>Display usage information.</p>
<p><b>--module</b> <i>NAME</i> or <b>-m</b> <i>NAME</i></p>
<p>Set the name to use for the generated Uclid5 module. If you do not supply this, it defaults to <b>main</b>.</p>
<p><b>--numeric-type</b> <i>TYPE</i>R or <b>-n</b> <i>TYPE</i></p>
<p>Set the Uclid5 type used for ranges, scalarsets and numeric literals. This can be either <i>integer</i> or a bit-vector type, for example, <i>bv8</i>. If this option is omitted, either <i>integer</i> or <i>bv64</i> is chosen automatically based on the content of the input model.</p>
<p><b>--output</b> <i>FILE</i> or <b>-o</b> <i>FILE</i></p>
<p>Set the path to write the output Uclid5 model to. If this argument is omitted, output is written to standard out.</p>
<p><b>--quiet</b> or <b>-q</b></p>
<p>Silence warning diagnostics.</p>
<p><b>--verbose or </b><b>-v</b></p>
<p>Report extra debugging information.</p>
<p><b>--version</b></p>
<p>Display version information and exit.</p> <h2>NOTES</h2>
<p>Translation to Uclid5 is imprecise in the case where there is no direct Uclid5 equivalent for a Murphi concept. For example, an <b>undefine</b> statement in Murphi has no equivalent in Uclid5. This is translated to a <b>havoc</b> statement. Obviously this is not exactly equivalent. However the hope is that in real world models this achieves a similar effect. Namely, any read of an undefined variable results in the verifier exploring unintended behavior. To get reasonable utility out of translation of a model using <b>undefine</b>, you will likely need an assertion-heavy model. Or, put another way, defensive programming is advised.</p> <h2>LIMITATIONS</h2>
<p>The following Murphi concepts have no translation to Uclid5 and are rejected by murphi2uclid:</p> <dl> 
<dt>•</dt> 
<dd>Aliases, in the form of declarations statements or rules</dd> 
<dt>•</dt> 
<dd>The <b>isundefined</b> operator</dd> 
<dt>•</dt> 
<dd>The modulo operator, <b>%</b></dd> 
<dt>•</dt> 
<dd>The left and shift shift operators, <b>&lt;&lt;</b> and <b>&gt;&gt;</b></dd> 
<dt>•</dt> 
<dd>Early return statements, with or without an expression</dd> 
<dt>•</dt> 
<dd>Cover properties</dd> 
<dt>•</dt> 
<dd>Liveness properties inside rulesets</dd> 
<dt>•</dt> 
<dd>Cover and liveness statements</dd> 
<dt>•</dt> 
<dd>A <b>clear</b> statement with a value of complex type as its argument</dd> 
<dt>•</dt> 
<dd>Step sizes other than 1 in <b>exists</b> or <b>forall</b> expressions</dd>
</dl> <p>Function calls within expressions are translated as if they were calls to uninterpreted functions. Uclid5 does not support calling interpreted functions (procedures, in Uclid5 terminology) this way. The desirable mapping (uninterpreted function vs rephrasing the call site) cannot be determined automatically. So it is left to the user to tweak or post-process the output, as it will not be accepted by Uclid5 as-is.</p> <h2>SEE ALSO</h2>
<p>rumur(1)</p> <h2>AUTHOR</h2>
<p>All comments, questions and complaints should be directed to Matthew Fernandez &lt;matthew.fernandez@gmail.com&gt;.</p> <h2>LICENSE</h2>
<p>This is free and unencumbered software released into the public domain.</p>
<p>Anyone is free to copy, modify, publish, use, compile, sell, or distribute this software, either in source code form or as a compiled binary, for any purpose, commercial or non-commercial, and by any means.</p>
<p>In jurisdictions that recognize copyright laws, the author or authors of this software dedicate any and all copyright interest in the software to the public domain. We make this dedication for the benefit of the public at large and to the detriment of our heirs and successors. We intend this dedication to be an overt act of relinquishment in perpetuity of all present and future rights to this software under copyright law.</p>
<p>THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>For more information, please refer to &lt;http://unlicense.org&gt;</p>
