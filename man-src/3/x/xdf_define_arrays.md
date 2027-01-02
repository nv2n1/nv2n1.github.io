---
title: "xdf_define_arrays(3)"
name: "xdf_define_arrays"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_define_arrays/"
description: "xdf_define_arrays – Specify the number of input/output arrays"
---

<p>xdf_define_arrays – Specify the number of input/output arrays</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_define_arrays(struct xdf* xdf,
unsigned int narrays, const size_t *strides);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_define_arrays</b>() specifies the number of arrays and its strides for upcoming calls to <b>xdf_write</b>(3) and <b>xdf_read</b>(3) using <i>xdf</i>. This function is used to configure the upcoming transfer. As such, it must be called before <b>xdf_prepare_transfer</b>(3) (calling it after will produce an error). However the function may be called several times but only the last call is meaningful for the transfer.</p>
<p><i>narrays</i> specifies the number of arrays that will be provided in the argument list of <b>xdf_write</b>(3) or <b>xdf_read</b>(3).</p>
<p><i>strides</i> argument should point to an array of <i>narrays</i> unsigned int corresponding respectively to the stride of each arrays that will be supplied to the upcoming call to <b>xdf_write</b>(3) or <b>xdf_read</b>(3). The stride corresponds to the length in byte between two consecutive samples of the same channel in the array.</p> <h2>RETURN VALUE</h2>
<p><b>xdf_define_arrays</b>() returns 0 in case of success, otherwise -1 and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>The system is unable to allocate resources.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_prepare_transfer</b>(3), <b>xdf_read</b>(3), <b>xdf_write</b>(3)</p>
