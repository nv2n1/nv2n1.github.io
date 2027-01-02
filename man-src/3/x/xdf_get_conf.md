---
title: "xdf_get_conf(3)"
name: "xdf_get_conf"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_get_conf/"
description: "xdf_set_conf, xdf_get_conf – set or get the configuration of xDF file"
---

<p>xdf_set_conf, xdf_get_conf – set or get the configuration of xDF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_set_conf(struct xdf* xdf, enum xdffield field, ...);
int xdf_get_conf(const struct xdf* xdf, enum xdffield field, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_set_conf</b>() sets the configuration (usually one of the field file header) of a xDF file referenced by <i>xdf</i> according to the variable list of arguments. This list is composed of successive couple grouping one variable of type enum xdffield defining the feature to be set and a value whose type depends on the previous field type. The list <b>must finish</b> by <b>XDF_NOF</b>.</p>
<p><b>xdf_get_conf</b>() gets the configuration of the channel referenced by <i>xdf</i> according to the variable list of argument. The variable list is the same list terminated by <b>XDF_NOF</b> as for <b>xdf_set_conf</b>() excepting that the second part of the couple is not that value but a <b>pointer to the value</b>.</p>
<p>Both functions process the argument list <i>from left to right</i>. This means that if a particular field request provokes an error, none of the field requests on its right will be processed. The order of processing is also important for field requests that influences the value of other fields (like <b>XDF_F_REC_NSAMPLE</b> or <b>XDF_F_SAMPLING_FREQ</b>).</p>
<p>The functions accepts two types of field value. The first one are file configuration field (XDF_F_*) which set different aspects of the general configuration of the file. The second type are the channel configuration fields (XDF_CF_*). When used in <b>xdf_set_conf</b>(), those fields set the default values that will be used for the creation of the next channel (see <b>xdf_add_channel</b>(3)). The list of channel configuration fields and their meaning are specified in the documentation of <b>xdf_set_chconf</b>(3).</p>
<p>If the file is opened for writing, each field is initialized to sensible or non-informative values in case of optional field or incorrect values in the case of &quot;must be set&quot; field (only <b>XDF_F_REC_NSAMPLE</b> or <b>XDF_F_SAMPLING_FREQ</b><b>). The default value are specified in squared</b> <b>bracked in the list.</b></p>
<p>Here is the list of file configuration field value. The type of value expected is provided in the parenthesis (the expected type of the value for <b>xdf_set_conf</b>(), or a pointer to this type for <b>xdf_get_conf</b>()). If a list of data formats is specified in curl brackets, it means that the field is supported only in those formats (no list means that all formats support the field):</p>
<dl> 
<dt><b>XDF_F_REC_DURATION</b> (double) [1]</dt> 
<dd>Specify the duration of one record. The value should be positive.</dd> 
<dt><b>XDF_F_REC_NSAMPLE</b> (int) [0]</dt> 
<dd>Specify the number of time points contained in each record. The value should be positive. Setting the number of sample per record modifies the sampling frequency (field <b>XDF_SAMPLING_FREQ</b>).</dd> 
<dt><b>XDF_F_SAMPLING_FREQ</b> (int) [0]</dt> 
<dd>Get or set the sampling frequency of the recording. Setting the sampling frequency modifies the number of sample per record (field <b>XDF_F_REC_NSAMPLE</b>).</dd> 
<dt><b>XDF_F_NCHANNEL</b> (int) (get function only)</dt> 
<dd>Get the number of channel in the file.</dd> 
<dt><b>XDF_F_NEVTTYPE</b> (int) (get function only)</dt> 
<dd>Get the number of different event types.</dd> 
<dt><b>XDF_F_NEVENT</b> (int) (get function only)</dt> 
<dd>Get the number of events.</dd> 
<dt><b>XDF_F_FILEFMT</b> (int) (get function only)</dt> 
<dd>Get the file format type (one of the value defined by the enumeration xdffiletype other than <b>XDF_ANY</b>)</dd> 
<dt><b>XDF_F_RECTIME</b> (double) [current time] {EDF BDF GDF}</dt> 
<dd>Date and time of recording. It is expressed as number of seconds elapsed since the Epoch, 1970-01-01 00:00:00 +0000 (UTC). This number is the convertion to <b>double</b> of the value returned by the function <b><a href="/docs/linux/man/3-time/">time</a></b>(3) of the standard C library. On file creation, this field is initialized to the current time.</dd> 
<dt><b>XDF_F_SUBJ_DESC</b> (const char*) [&quot;&quot;] {EDF BDF GDF}</dt> 
<dd>Specify the string describing the subject.</dd> 
<dt><b>XDF_F_SESS_DESC</b> (const char*) [&quot;&quot;] {EDF BDF GDF}</dt> 
<dd>Specify the string describing the session of recording.</dd> 
<dt><b>XDF_F_ADDICTION</b> (unsigned int) [0] {GDF}</dt> 
 
<dt><b>XDF_F_BIRTHDAY</b> (double) [0] {GDF}</dt> 
<dd>Birthday of the patient using the same format as specified for field <b>XDF_F_RECTIME</b>.</dd> 
<dt><b>XDF_F_HEIGHT</b> (double) [0] {GDF}</dt> 
<dd>Height of the subject in centimeters.</dd> 
<dt><b>XDF_F_WEIGHT</b> (double) [0] {GDF}</dt> 
<dd>Weight of the subject in kilograms.</dd> 
<dt><b>XDF_F_GENDER</b> (unsigned int) [0] {GDF}</dt> 
<dd>Sex of the subject. Use <b>1</b> for male, <b>2</b> for female and <b>0</b> if unknown.</dd> 
<dt><b>XDF_F_HANDNESS</b> (unsigned int) [0] {GDF}</dt> 
<dd>Handness of the subject. Use <b>0</b> if unknown, <b>1</b> if right, <b>2</b> if left and <b>3</b> if ambidextrious.</dd> 
<dt><b>XDF_F_VISUAL_IMP</b> (unsigned int) [0] {GDF}</dt> 
<dd>Visual impairment. Use <b>0</b> if unknown, <b>1</b> if no impairment, <b>2</b> if impaired and <b>3</b> if impaired but corrected.</dd> 
<dt><b>XDF_F_HEART_IMP</b> (unsigned int) [0] {GDF}</dt> 
<dd>Heart impairment. Use <b>0</b> if unknown, <b>1</b> if no impairment, <b>2</b> if impaired and <b>3</b> if the subject wear a pacemaker.</dd> 
<dt><b>XDF_F_LOCATION</b> (double[3]) [0,0,0] {GDF}</dt> 
<dd>Location of the recording. The first 2 component specify the latitude and longitude in degrees, the third specifies the altitude in meters.</dd> 
<dt><b>XDF_F_ICD_CLASS</b> (char[6]) [0x000000000000] {GDF}</dt> 
<dd>Patient classification according to the International Statistical Classification of Diseases and Related Health Problems (ICD).</dd> 
<dt><b>XDF_F_HEADSIZE</b> (double[3]) [0,0,0] {GDF}</dt> 
<dd>Size of the subject's head (circumference, distance nasion – inion, left to right mastoid) expressed in millimeters.</dd> 
<dt><b>XDF_F_REF_POS</b> (double[3]) [0,0,0] {GDF}</dt> 
<dd>X, Y, Z coordinates of the reference electrode.</dd> 
<dt><b>XDF_F_GND_POS</b> (double[3]) [0,0,0] {GDF}</dt> 
<dd>X, Y, Z coordinates of the ground electrode.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The two functions returns 0 in case of success. Otherwise -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERROR</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL or <i>field</i> is not a proper value of the enumeration xdffield accepted by the function (for example <b>XDF_F_NCHANNEL</b> and <b>xdf_set_conf</b>() )</dd> 
<dt><b>EPERM</b></dt> 
<dd>The request submitted to <b>xdf_set_conf</b>() is not allowed for this type of xDF file or is not supported with the mode <b>XDF_READ</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example of usage of <b>xdf_set_conf</b>() and <b>xdf_get_conf</b>():</p>
 <pre><b></b>
<b>/* Assume xdfr and xdfw reference 2 XDF files opened respectively</b>
<b> * for reading and for writing */</b>
<b>const char *subjstr, *sessstr;</b>
<b>xdf_get_conf(xdfr, XDF_F_SUBJ_DESC, &amp;subjstr,</b>
<b>                   XDF_F_SESS_DESC, &amp;sessstr,</b>
<b>                   XDF_NOF);</b>
<b>printf(&quot;subject: %s\nrecording: %s\n&quot;, subjstr, sessstr);</b>
<b>xdf_set_conf(xdfw, XDF_F_SUBJ_DESC, subjstr,</b>
<b>                   XDF_F_SESS_DESC, sessstr,</b>
<b>                   XDF_NOF);</b>
<b></b></pre> <h2>SEE ALSO</h2>
<p><b>xdf_copy_conf</b>(3), <b>xdf_set_chconf</b>(3), <b>xdf_add_channel</b>(3)</p>
