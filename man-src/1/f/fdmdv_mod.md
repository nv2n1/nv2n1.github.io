---
title: "fdmdv_mod(1)"
name: "fdmdv_mod"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdmdv_mod/"
description: "fdmdv_mod – a diagnostic tool for the codec2 library to create a raw modem signal file from a codec2 bit file."
---

<p>fdmdv_mod – a diagnostic tool for the codec2 library to create a raw modem signal file from a codec2 bit file.</p> <h2>SYNOPSIS</h2>
<pre><code>fdmdv_mod usage: InputBitFile OutputModemRawFile [Nc]</code></pre><h2>DESCRIPTION</h2>
<p>Given an input file of bits outputs a raw file (8kHz, 16 bit shorts) of FDMDV modem samples ready to send over a HF radio channel. The input file is assumed to be arranged as codec frames of 56 bits (7 bytes) which we send as two 28 bit modem frames.</p> <h2>EXAMPLE</h2><p> fdmdv_mod hts1a.c2 hts1a_fdmdv.raw</p> <h2>OPTIONS</h2>
<p>The first argument, <i>InputBitFile</i> is the file name of a file with codec2 encoded bits. If &quot;-&quot; is given the input is taken from stdin.</p>
<p>The second argument, <i>OutputModemRawFile</i> is the file name of a file to be created with modem sample data. If &quot;-&quot; is given the output is sent to stdout.</p>
<p>The optional third argument, <i>[Nc]</i> is the number of carriers to use in the modem. The default is 14. The minimum is 2 and the maximum is 20.</p> <h2>SEE ALSO</h2>
<p><b>fdmdv_demod</b>(1), <b>fdmdv_get_test_bits</b>(1) <b>fdmdv_put_test_bits</b>(1)</p>
