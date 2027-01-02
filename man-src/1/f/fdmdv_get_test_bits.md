---
title: "fdmdv_get_test_bits(1)"
name: "fdmdv_get_test_bits"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdmdv_get_test_bits/"
description: "fdmdv_get_test_bits – a diagnostic tool for the codec2 library to generate data for fdmdv_mod."
---

<p>fdmdv_get_test_bits – a diagnostic tool for the codec2 library to generate data for fdmdv_mod.</p> <h2>SYNOPSIS</h2>
<pre><code>fdmdv_get_test_bits usage: OutputBitFile numBits [Nc]</code></pre><h2>DESCRIPTION</h2>
<p>Generates a file of packed test bits, useful for input to fdmdv_mod.</p> <h2>EXAMPLE</h2><p> fdmdv_get_test_bits test.c2 1400</p> <h2>OPTIONS</h2>
<p>The first argument, <i>OutputBitFile</i> is the file name of a file to be created with test sample data. If &quot;-&quot; is given the output is sent to stdout.</p>
<p>The second argument, <i>numBits</i> is an integer number of bits per second to use.</p>
<p>The optional third argument, <i>[Nc]</i> is the number of carriers to use in the modem. The default is 14. The minimum is 2 and the maximum is 20.</p> <h2>SEE ALSO</h2>
<p><b>fdmdv_mod</b>(1), <b>fdmdv_demod</b>(1) <b>fdmdv_put_test_bits</b>(1)</p>
