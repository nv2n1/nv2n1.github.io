---
title: "ea_conditioning(1)"
name: "ea_conditioning"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ea_conditioning/"
description: "ea_conditioning – Compute the entropy of a conditioning function"
---

<p>ea_conditioning – Compute the entropy of a conditioning function</p> <h2>SYNOPSIS</h2>
<pre><code>ea_conditioning -v [-q] &lt;n_in&gt; &lt;n_out&gt; &lt;nw&gt; &lt;h_in&gt; [-o filename.json] ea_conditioning -n &lt;n_in&gt; &lt;n_out&gt; &lt;nw&gt; &lt;h_in&gt; [h' | -i filename] [-o filename.json]</code></pre><h2>DESCRIPTION</h2>
<p>Compute the entropy of a conditioning function.</p>
<p>&lt;n_in&gt;: input number of bits to conditioning function.</p>
<p>&lt;n_out&gt;: output number of bits from conditioning function.</p>
<p>&lt;nw&gt;: narrowest internal width of conditioning function.</p>
<p>&lt;h_in&gt;: input entropy to conditioning function.</p>
<p>&lt;<b>-v</b>|<b>-n</b>&gt;: '-v' for vetted conditioning function, '-n' for non-vetted conditioning function. Vetted conditioning is the default. &lt;h'&gt;: entropy estimate per bit of conditioned sequential dataset (only for '-n' option).</p>
<p><b>-q</b>: Quiet mode, less output to screen.</p>
<p><b>-i</b>: Input file name, to run an entropy assessment on a non-vetted conditioned data file and use that value as h'.</p>
<dl> 
 
<dd>This program computes the entropy of the output of a conditioning function 'h_out' (Section 3.1.5). If the conditioning function is vetted, then</dd> 
 
<dd>h_out = Output_Entropy(n_in, n_out, nw, h_in)</dd> 
 
<dd>where 'Output_Entropy' is specified in Section 3.1.5.1.2. If the conditioning function is non-vetted then</dd> 
 
<dd>h_out = min(Output_Entropy(n_in, n_out, nw, h_in), 0.999*n_out, h'*n_out)</dd> 
 
<dd>as stated in Section 3.1.5.2.</dd>
</dl>
<p><b>-o</b>: Set Output Type to JSON</p>
<dl> 
 
<dd>Changes the output format to JSON and sets the file location for the output file.</dd>
</dl>
<p><b>--version</b>: Prints tool version information</p> <h2>COPYRIGHT</h2>
<p>Disclaimer: NIST-developed software is provided by NIST as a public service. You may use, copy, and distribute copies of the software in any medium, provided that you keep intact this entire notice. You may improve, modify, and create derivative works of the software or any portion of the software, and you may copy and distribute such modifications or works. Modified works should carry a notice stating that you changed the software and should note the date and nature of any such change. Please explicitly acknowledge the National Institute of Standards and Technology as the source of the software.</p>
<p>NIST-developed software is expressly provided &quot;AS IS.&quot; NIST MAKES NO WARRANTY OF ANY KIND, EXPRESS, IMPLIED, IN FACT, OR ARISING BY OPERATION OF LAW, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, AND DATA ACCURACY. NIST NEITHER REPRESENTS NOR WARRANTS THAT THE OPERATION OF THE SOFTWARE WILL BE UNINTERRUPTED OR ERROR-FREE, OR THAT ANY DEFECTS WILL BE CORRECTED. NIST DOES NOT WARRANT OR MAKE ANY REPRESENTATIONS REGARDING THE USE OF THE SOFTWARE OR THE RESULTS THEREOF, INCLUDING BUT NOT LIMITED TO THE CORRECTNESS, ACCURACY, RELIABILITY, OR USEFULNESS OF THE SOFTWARE.</p>
<p>You are solely responsible for determining the appropriateness of using and distributing the software and you assume all risks associated with its use, including but not limited to the risks and costs of program errors, compliance with applicable laws, damage to or loss of data, programs or equipment, and the unavailability or interruption of operation. This software is not intended to be used in any situation where a failure could cause risk of injury or damage to property. The software developed by NIST employees is not subject to copyright protection within the United States.</p>
