---
title: "egd_get_cap(3)"
name: "egd_get_cap"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_get_cap/"
description: "egd_get_cap – Query various information about the device capabilities"
---

<p>egd_get_cap – Query various information about the device capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
int egd_get_cap(const struct eegdev* dev, int cap, void* val);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_get_cap</b>() returns the information about the capability specified by <i>cap</i> of the recording device referenced by <i>dev</i> by the mean of the pointer <i>val</i>.</p>
<p>The type of pointer passed through <i>val</i> is dependent on the requested capability <i>cap</i> which can be one the following (The expected type pointed by <i>val</i> is provided in parenthesis):</p>
<dl> 
<dt><b>EGD_CAP_FS</b> (<b>int</b>)</dt> 
<dd>Sampling frequency that is currently set. The same value is returned by the function.</dd> 
<dt><b>EGD_CAP_TYPELIST</b> (<b>const int*</b>)</dt> 
<dd>Array of sensor types sampled by the device terminated by -1. These values became valid as argument for <b>egd_sensor_name</b>(3) when opening the device <i>dev</i> if they were not yet before. The number of elements in the array (excluding the -1 element) is provided by the return value of the function.</dd> 
<dt><b>EGD_CAP_DEVTYPE</b> (<b>const char*</b>)</dt> 
<dd>Null terminated string describing the type of the recording device (Manufacturer and model if <i>dev</i> refers to actual hardware). The length of string (excluding the null character) is provided by the return value of the function.</dd> 
<dt><b>EGD_DEVID</b> (<b>const char*</b>)</dt> 
<dd>Null-terminated string describing the model of the recording device (or an unique identifier of the resource). The length of string (excluding the null character) is provided by the return value of the function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>In case of success, the function returns a positive value depending on the requested capability. Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_get_cap</b>() will fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>dev</i> is NULL, <i>cap</i> is not valid value or <i>val</i> is NULL while <i>cap</i> is not <b>EGD_CAP_FS</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>egd_sensor_name</b>(3)</p>
