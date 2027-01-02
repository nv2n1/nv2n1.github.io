---
title: "ea_non_iid(1)"
name: "ea_non_iid"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ea_non_iid/"
description: "ea_non_iid – Run Non-IID tests for entropy assesment"
---

<p>ea_non_iid – Run Non-IID tests for entropy assesment</p> <h2>SYNOPSIS</h2>
<pre><code>ea_non_iid [-i|-c] [-a|-t] [-v] [-q] [-l &lt;index&gt;,&lt;samples&gt; ] &lt;file_name&gt; [bits_per_symbol]</code></pre><h2>DESCRIPTION</h2>
<p>Run Non-IID tests for entropy assesment</p>
<p>&lt;file_name&gt;: Must be relative path to a binary file with at least 1 million entries (samples).</p>
<p>[bits_per_symbol]: Must be between 1-8, inclusive. By default this value is inferred from the data.</p>
<p>[<b>-i</b>|<b>-c</b>]: '-i' for initial entropy estimate, '-c' for conditioned sequential dataset entropy estimate. The initial entropy estimate is the default.</p>
<p>[<b>-a</b>|<b>-t</b>]: '-a' produces the 'H_bitstring' assessment using all read bits, '-t' truncates the bitstring used to produce the `H_bitstring` assessment to 1000000 bits. Test all data by default. Note: When testing binary data, no `H_bitstring` assessment is produced, so the `-a` and `-t` options produce the same results for the initial assessment of binary data.</p>
<p><b>-v</b>: Optional verbosity flag for more output. Can be used multiple times.</p>
<p><b>-q</b>: Quiet mode, less output to screen. This will override any verbose flags.</p>
<p><b>-l</b> &lt;index&gt;,&lt;samples&gt; Read the &lt;index&gt; substring of length &lt;samples&gt;.</p>
<dl> 
 
<dd>Samples are assumed to be packed into 8-bit values, where the least significant 'bits_per_symbol' bits constitute the symbol.</dd>
</dl>
<p><b>-i</b>: Initial Entropy Estimate (Section 3.1.3)</p>
<dl> 
 
<dd>Computes the initial entropy estimate H_I as described in Section 3.1.3 (not accounting for H_submitter) using the entropy estimators specified in Section 6.3. If 'bits_per_symbol' is greater than 1, the samples are also converted to bitstrings and assessed to create H_bitstring; for multi-bit symbols, two entropy estimates are computed: H_original and H_bitstring. Returns min(H_original, bits_per_symbol X H_bitstring). The initial entropy estimate H_I = min(H_submitter, H_original, bits_per_symbol X H_bitstring).</dd>
</dl>
<p><b>-c</b>: Conditioned Sequential Dataset Entropy Estimate (Section 3.1.5.2)</p>
<dl> 
 
<dd>Computes the entropy estimate per bit h' for the conditioned sequential dataset if the conditioning function is non-vetted. The samples are converted to a bitstring. Returns h' = min(H_bitstring).</dd>
</dl>
<p><b>-o</b>: Set Output Type to JSON</p>
<dl> 
 
<dd>Changes the output format to JSON and sets the file location for the output file.</dd>
</dl>
<p><b>--version</b>: Prints tool version information</p> <h2>COPYRIGHT</h2>
<p>Disclaimer: NIST-developed software is provided by NIST as a public service. You may use, copy, and distribute copies of the software in any medium, provided that you keep intact this entire notice. You may improve, modify, and create derivative works of the software or any portion of the software, and you may copy and distribute such modifications or works. Modified works should carry a notice stating that you changed the software and should note the date and nature of any such change. Please explicitly acknowledge the National Institute of Standards and Technology as the source of the software.</p>
<p>NIST-developed software is expressly provided &quot;AS IS.&quot; NIST MAKES NO WARRANTY OF ANY KIND, EXPRESS, IMPLIED, IN FACT, OR ARISING BY OPERATION OF LAW, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, AND DATA ACCURACY. NIST NEITHER REPRESENTS NOR WARRANTS THAT THE OPERATION OF THE SOFTWARE WILL BE UNINTERRUPTED OR ERROR-FREE, OR THAT ANY DEFECTS WILL BE CORRECTED. NIST DOES NOT WARRANT OR MAKE ANY REPRESENTATIONS REGARDING THE USE OF THE SOFTWARE OR THE RESULTS THEREOF, INCLUDING BUT NOT LIMITED TO THE CORRECTNESS, ACCURACY, RELIABILITY, OR USEFULNESS OF THE SOFTWARE.</p>
<p>You are solely responsible for determining the appropriateness of using and distributing the software and you assume all risks associated with its use, including but not limited to the risks and costs of program errors, compliance with applicable laws, damage to or loss of data, programs or equipment, and the unavailability or interruption of operation. This software is not intended to be used in any situation where a failure could cause risk of injury or damage to property. The software developed by NIST employees is not subject to copyright protection within the United States.</p>
