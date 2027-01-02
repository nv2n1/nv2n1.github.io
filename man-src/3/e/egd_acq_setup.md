---
title: "egd_acq_setup(3)"
name: "egd_acq_setup"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_acq_setup/"
description: "egd_acq_setup – specify which and how channel data should be obtained"
---

<p>egd_acq_setup – specify which and how channel data should be obtained</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
int egd_acq_setup(struct eegdev* dev,
unsigned int narr, const size_t *strides,
unsigned int ngrp, const struct grpconf *grp);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_acq_setup</b>() configures the way data is provided by the device referenced by <i>dev</i> for the next calls to <b>egd_get_data</b>(3).</p>
<p>The <i>narr</i> argument specifies the number of buffers that will be supplied in the argument list of <b>egd_get_data</b>(3). <i>strides</i> should points to an array of <i>narr</i> values specifying respectively for each buffers its stride, i.e. the size in bytes between the data of two successive samples in this buffer.</p>
<p>The channels data that must be returns in those buffers are defined by <i>ngrp</i> groups of consecutive channels. The groups definition are passed by <i>grp</i> which points to an array of <i>ngrp</i> structures, defined as follows:</p>

<pre>struct grpconf {
    unsigned int sensortype;    /* type of channel */
    unsigned int index;         /* index of the first channel */
    unsigned int nch;           /* number of channels */
    unsigned int iarray;        /* index of the array */
    unsigned int arr_offset;    /* offset in the array */
    unsigned int datatype;      /* type in the array */
};</pre><p>The different fields in the structure defines the properties of the group:</p>
<dl> 
<dt> *</dt> 
<dd><i>sensortype</i> specifies the type of channel. it must one of the following values returned by <b>egd_sensor_type</b>(3).</dd> 
<dt> *</dt> 
<dd><i>index</i> indicates the index of the first channel in the group. Note that channel index i refers the i-th channel of the type specified previously, i.e. the channel index i refers to two differents channels if <i>sensortype</i> differs.</dd> 
<dt> *</dt> 
<dd><i>nch</i> specifies the number of consecutive channels that should be in the group.</dd> 
<dt> *</dt> 
<dd><i>iarray</i> indicates which buffer the data of the channel group must be written to.</dd> 
<dt> *</dt> 
<dd><i>arr_offset</i> defines the offset of the memory location of the data in the buffers relatively to the beginning of each sample.</dd> 
<dt> *</dt> 
<dd><i>datatype</i> specifies the type of data that must be written to the buffer. It must be one of the following value: <b>EGD_INT32</b>, <b>EGD_FLOAT</b> or <b>EGD_DOUBLE</b></dd>
</dl> <h2>RETURN VALUE</h2>
<p>The function returns 0 in case of succes. Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_acq_setup</b>() will fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>dev</i> is NULL.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The acquisition is running</dd>
</dl> <h2>THREAD SAFETY</h2>
<p><b>egd_acq_setup</b>() is thread-safe.</p> <h2>EXAMPLE</h2>
<p>See <b>egd_get_data</b>(3) for a example</p> <h2>SEE ALSO</h2>
<p><b>egd_get_data</b>(3), <b>egd_start</b>(3), <b>egd_sensor_type</b>(3)</p>
