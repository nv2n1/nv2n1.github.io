---
title: "ea_transpose(1)"
name: "ea_transpose"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ea_transpose/"
description: "ea_transpose – Compute the transpose of the restart matrix"
---

<p><b>ea_transpose</b> - Compute the transpose of the restart matrix</p> <h2>SYNOPSIS</h2>
<pre><code>ea_transpose [-v] [-l &lt;index&gt;] &lt;file&gt; &lt;outfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Compute the transpose of the restart matrix of &lt;file&gt;, output to &lt;outfile&gt;.</p>
<p><b>-v</b>: Increase verbosity.</p>
<p><b>-l</b> &lt;index&gt;: Read the &lt;index&gt; substring of 1000000 samples.</p>
<p>&lt;file&gt;: File with (blocks of) 1000 sets of restart data, each set being 1000 samples. The result is saved in &lt;file&gt;.column This program computes the transpose of the restart matrix, and produces column data appropriate testing with the other tools. This helps to support the testing described in SP800-90B Section 3.1.2 #3</p>
<p><b>--version</b>: Prints tool version information</p>
 <h2>COPYRIGHT</h2>
<p>Disclaimer: NIST-developed software is provided by NIST as a public service. You may use, copy, and distribute copies of the software in any medium, provided that you keep intact this entire notice. You may improve, modify, and create derivative works of the software or any portion of the software, and you may copy and distribute such modifications or works. Modified works should carry a notice stating that you changed the software and should note the date and nature of any such change. Please explicitly acknowledge the National Institute of Standards and Technology as the source of the software.</p>
<p>NIST-developed software is expressly provided &quot;AS IS.&quot; NIST MAKES NO WARRANTY OF ANY KIND, EXPRESS, IMPLIED, IN FACT, OR ARISING BY OPERATION OF LAW, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, AND DATA ACCURACY. NIST NEITHER REPRESENTS NOR WARRANTS THAT THE OPERATION OF THE SOFTWARE WILL BE UNINTERRUPTED OR ERROR-FREE, OR THAT ANY DEFECTS WILL BE CORRECTED. NIST DOES NOT WARRANT OR MAKE ANY REPRESENTATIONS REGARDING THE USE OF THE SOFTWARE OR THE RESULTS THEREOF, INCLUDING BUT NOT LIMITED TO THE CORRECTNESS, ACCURACY, RELIABILITY, OR USEFULNESS OF THE SOFTWARE.</p>
<p>You are solely responsible for determining the appropriateness of using and distributing the software and you assume all risks associated with its use, including but not limited to the risks and costs of program errors, compliance with applicable laws, damage to or loss of data, programs or equipment, and the unavailability or interruption of operation. This software is not intended to be used in any situation where a failure could cause risk of injury or damage to property. The software developed by NIST employees is not subject to copyright protection within the United States.</p>
