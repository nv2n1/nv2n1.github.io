---
title: "Compression(3)"
name: "compression"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compression/"
description: "Compression – no description"
---

<p>Compression – no description</p> <h2>Module</h2>
<p>Module Compression</p> <h2>Documentation</h2>
<p>Module <b>Compression</b> <br/> : <b>sig end</b></p>

<p><i>val output_value</i> : <b>out_channel -&gt; 'a -&gt; unit</b></p>

<p><b>Compression.output_value chan v</b> writes the representation of <b>v</b> on channel <b>chan</b> . If compression is supported, the marshaled data representing value <b>v</b> is compressed before being written to channel <b>chan</b> . If compression is not supported, this function behaves like <b>output_value</b> .</p>

<p><i>val input_value</i> : <b>in_channel -&gt; 'a</b></p>

<p><b>Compression.input_value chan</b> reads from channel <b>chan</b> the byte representation of a structured value, as produced by <b>Compression.output_value</b> , and reconstructs and returns the corresponding value. If compression is not supported, this function behaves like <b>input_value</b> .</p>

<p><i>val compression_supported</i> : <b>bool</b></p>
<p>Reports whether compression is supported.</p>
