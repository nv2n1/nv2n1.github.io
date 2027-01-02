---
title: "egd_get_available(3)"
name: "egd_get_available"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_get_available/"
description: "egd_get_data – peek buffered data"
---

<p>egd_get_data – peek buffered data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
ssize_t egd_get_available(struct eegdev* dev);
ssize_t egd_get_data(struct eegdev* dev, size_t ns, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_get_available</b>() returns the number of samples that have been buffered by the device referenced by <i>dev</i> and that have not been read yet.</p>
<p><b>egd_get_data</b>() peeks the <i>ns</i> next samples from the buffered data acquired by the device referenced by <i>dev</i> and fills the arrays provided in the variable list of arguments with the obtained data. If all requested samples have been already acquired, the function returns immediately. Otherwise, the call blocks until the requested data is available, the acquisition stops or a problem occurs. In the last two cases, the data read may be less than requested.</p>
<p>The arrays provided in the variable list of argument are filled following the formats specified by previous call to <b>egd_acq_setup</b>(3). In particular, the number of arrays supplied in the variable list of argument and their size should be consistent with the number of arrays and strides specified by the call to <b>egd_acq_setup</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>egd_get_available</b>() returns the number of unread samples in case of succes. Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p>
<p>In case of success, <b>egd_get_data</b>() returns the number of read samples (which can be less than the requested number). Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_get_available</b>() and <b>egd_get_data</b>() will fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>dev</i> is NULL.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The internal ringbuffer of the device referenced by <i>dev</i> is full.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The underlying hardware referenced by <i>dev</i> has encountered a loss of connection, maybe due some cable disconnected or a power switch set to off.</dd> 
<dt><b>EIO</b></dt> 
<dd>The underlying hardware referenced by <i>dev</i> has encountered a loss of synchronization for an unknown reason.</dd>
</dl> <h2>NOTES</h2>
<p>Please be aware that the user has no obligation to make all the calls to <b>egd_get_data</b>() and <b>egd_get_available</b>() during the acquisition. He can also peform some of them after the acquisition which will correspond to get the remaining buffered data.</p>
<p>For example, it might happened that a user want to wait for an certain external event to occur before stopping the acquisition. In this situation, the usual workflow would be to start the acquisition, get regurlarly some data while scanning the event to occur. When this happens, the acquisition is immediately stopped. However at the moment of stopping the acquisition, there might still be some buffered data which could be important. Calling <b>egd_get_available</b>() after <b>egd_stop</b>(3) would then return the size of the remaining data that could be obtained with <b>egd_get_data</b>().</p> <h2>EXAMPLE</h2> <pre>#define NEEG	8
#define NTRI	1
#define NS	4
int ns_tot;
ssize_t ns_read;
float eegarr[NEEG*NS];
int32_t triarr[NTRI*NS];
struct grpconf grp[2];
unsigned int strides[2];
<b>/* Assume that a device has been successfully opened, i.e. there</b>
<b>is a valid 'dev' variable of type struct eegdev* */</b>
strides[0] = NEEG*sizeof(float);
strides[1] = NTRI*sizeof(int32_t);
grp[0].sensortype = egd_sensor_type(&quot;eeg&quot;);
grp[0].index = 0;
grp[0].iarray = 0;
grp[0].arr_offset = 0;
grp[0].nch = NEEG;
grp[0].datatype = EGD_FLOAT;
grp[1].sensortype = egd_sensor_type(&quot;trigger&quot;);
grp[1].index = 0;
grp[1].iarray = 1;
grp[1].arr_offset = 0;
grp[1].nch = NTRI;
grp[1].datatype = EGD_INT32;
<b>/* Setup how to get the data */</b>
egd_acq_setup(dev, 2, strides, 2, grp);
<b>/* Start the acquisition. </b>
<b>From now, all incoming samples will be buffered */</b>
egd_start(dev);
ns_tot = 0;
while (ns_tot &lt; 1000) {
	<b>/* Get the data */</b>
	ns_read = egd_get_data(dev, NS, eegarr, triarr);
	if (ns_read &lt; 0) {
		<b>/* Handle failure */</b>
	}
	ns_tot += ns_read;
	<b>/* do something with the new data */</b>
}
<b>/* Stop the acquisition, i.e. no new data is buffered */</b>
egd_stop(dev);</pre> <h2>SEE ALSO</h2>
<p><b>egd_acq_setup</b>(3), <b>egd_start</b>(3), <b>egd_stop</b>(3)</p>
