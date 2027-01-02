---
title: "egd_channel_info(3)"
name: "egd_channel_info"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_channel_info/"
description: "egd_channel_info – Get various information about a particular channel"
---

<p>egd_channel_info – Get various information about a particular channel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
int egd_channel_info(const struct eegdev* dev, int stype,
unsigned int index, int fieldtype, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_channel_info</b>() provides different type of information about the channel at the index <i>index</i> of the group specified by <i>stype</i> of the device referenced by <i>dev</i>. As described for <b>egd_acq_setup</b>(3), <i>stype</i> specifies the type of channel. It must one of the values returned by <b>egd_sensor_type</b>(3).</p>
<p>The information returned by the function is defined by the variable list of argument. This list is composed of successive couple grouping one field type identifier specifying the feature to be get and a pointer to a value whose type depends on the previous field type. The list <i>must finish</i> by <b>EGD_END</b>.</p>
<p>The field identifers can be the following (The expected corresponding pointer type is provided in parenthesis):</p>
<dl> 
<dt><b>EGD_LABEL</b> (<b>char*</b>)</dt> 
<dd>Name of the channel. The pointed array should be long enough to hold 32 characters (including the null termination character).</dd> 
<dt><b>EGD_ISINT</b> (<b>int*</b>)</dt> 
<dd>Indicates whether the data provided by the channel are integer or floating point. (zero indicates floating point, non-zero indicates integer).</dd> 
<dt><b>EGD_MM_I</b> (<b>int32_t*</b>)</dt> 
<dd>Returns in an array of 2 <b>int32_t</b> the minimal and maximal values that the channel can deliver (If the channel deliver floating point data, these values can be underestimated due to overflow)</dd> 
<dt><b>EGD_MM_F</b> (<b>float*</b>)</dt> 
<dd>Returns in an array of 2 <b>float</b> values the minimal and maximal values that the channel can deliver (If the channel deliver double floating point data, these values can be underestimated due to overflow)</dd> 
<dt><b>EGD_MM_D</b> (<b>double*</b>)</dt> 
<dd>Returns in an array of 2 <b>double</b> values the minimal and maximal values that the channel can deliver.</dd> 
<dt><b>EGD_UNIT</b> (<b>char*</b>)</dt> 
<dd>Unit in which the channel data is expressed. The pointed array should be long enough to hold 16 characters (including the null termination character).</dd> 
<dt><b>EGD_TRANSDUCTER</b> (<b>char*</b>)</dt> 
<dd>Transducter type of the sensor. The pointed array should be long enough to hold 128 characters (including the null termination character).</dd> 
<dt><b>EGD_PREFILTERING</b> (<b>char*</b>)</dt> 
<dd>Information about the filters already applied on data. The pointed array should be long enough to hold 128 characters (including the null termination character).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The function returns 0 in case of succes. Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_channel_info</b>() will fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>dev</i> is NULL, <i>stype</i> is an invalid sensor type, <i>index</i> is bigger than the maximal number of channel in the group, any field identifier is unknown or any pointer used is NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p><b>egd_channel_info</b>() is thread-safe.</p> <h2>SEE ALSO</h2>
<p><b>egd_acq_setup</b>(3), <b>egd_sensor_type</b>(3)</p>
