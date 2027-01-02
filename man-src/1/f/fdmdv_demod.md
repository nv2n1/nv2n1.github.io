---
title: "fdmdv_demod(1)"
name: "fdmdv_demod"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdmdv_demod/"
description: "fdmdv_demod – a diagnostic tool for the codec2 library to create a codec2 bit file from a series of FDMDV modem samples."
---

<p>fdmdv_demod – a diagnostic tool for the codec2 library to create a codec2 bit file from a series of FDMDV modem samples.</p> <h2>SYNOPSIS</h2>
<pre><code>fdmdv_demod usage: InputModemRawFile OutputBitFile [Nc] [OctaveDumpFile]</code></pre><h2>DESCRIPTION</h2>
<p>Given an input raw file (8kHz, 16 bit shorts) of FDMDV modem samples outputs a file of bits. The output file is assumed to be arranged as codec frames of 56 bits (7 bytes) which are received as two 28 bit modem frames.</p>
<p>Demod states can be optionally logged to an Octave file for display using the Octave script fdmdv_demod_c.m. This is useful for checking demod performance.</p> <h2>EXAMPLE</h2><p> fdmdv_dmod hts1a_fdmdv.raw hts1a.c2</p> <h2>OPTIONS</h2>
<p>The first argument, <i>InputModemRawFile</i> is the file name of a file with FDMDV modem samples. If &quot;-&quot; is given the input is taken from stdin.</p>
<p>The second argument, <i>OutputBitFile</i> is the file name of a file to be created with codec2 bits. If &quot;-&quot; is given the output is sent to stdout.</p>
<p>The optional third argument, <i>[Nc]</i> is the number of carriers to use in the modem. The default is 14. The minimum is 2 and the maximum is 20.</p>
<p>The optional fourth argument, <i>[OctaveDumpFile]</i> is the name of to Octave data file to create.</p> <h2>SEE ALSO</h2>
<p><b>c2dec</b>(1), <b>c2enc</b>(1), <b>fdmdv_mod</b>(1), <b>fdmdv_get_test_bits</b>(1) <b>fdmdv_put_test_bits</b>(1)</p>
