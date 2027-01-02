---
title: "fsk_mod(1)"
name: "fsk_mod"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsk_mod/"
description: "fsk_mod – a diagnostic tool for the codec2 library to create a raw horus modem signal file from a codec2 bit file."
---

<p>fsk_mod – a diagnostic tool for the codec2 library to create a raw horus modem signal file from a codec2 bit file.</p> <h2>SYNOPSIS</h2>
<pre><code>fsk_mod usage: Mode SampleFreq SymbolFreq TxFreq1 TxFreqSpace InputOneBitPerCharFile OutputModRawFile</code></pre><h2>DESCRIPTION</h2>
<p>Reads in a set of bits to modulate from a file, passed as a parameter, and writes modulated output to another file</p> <h2>OPTIONS</h2>
<p>The first argument, <i>Mode</i> is an integer. 2 for 2FSK modem, 4 for 4FSK modem.</p>
<p>The second argument, <i>SampleFreq</i> is an integer specifying the sample rate.</p>
<p>The third argument, <i>SymbolFreq</i> is an integer.</p>
<p>The fourth argument, <i>TxFreq1</i> is an integer.</p>
<p>The fifth argument, <i>TxFreqSpace</i> is an integer.</p>
<p>The sixth argument, <i>InputOneBitPerCharFile</i> is the file name of a file with codec2 encoded bits. If &quot;-&quot; is given the input is taken from stdin.</p>
<p>The seventh argument, <i>OutputModRawFile</i> is the file name of a file to be created with modem sample data. If &quot;-&quot; is given the output is sent to stdout.</p> <h2>SEE ALSO</h2>
<p><b>fm_demod</b>(1), <b>fdmdv_mod</b>(1), <b>fdmdv_demod</b>(1), <b>fdmdv_get_test_bits</b>(1) <b>fdmdv_put_test_bits</b>(1)</p>
