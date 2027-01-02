---
title: "xdf_set_chconf(3)"
name: "xdf_set_chconf"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_set_chconf/"
description: "xdf_set_chconf, xdf_get_chconf – set or get the configuration of a channel descriptor handle"
---

<p>xdf_set_chconf, xdf_get_chconf – set or get the configuration of a channel descriptor handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_set_chconf(struct xdfch* ch, enum xdffield field, ...);
int xdf_get_chconf(const struct xdfch* ch, enum xdffield field, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_set_chconf</b>() sets the configuration of the channel referenced by <i>ch</i> according to the variable list of argument. This list is composed of successive couple grouping one variable of type enum xdffield defining the feature to be set and a value whose type depends on the previous field type. The list <i>must finish</i> by <b>XDF_NOF</b>.</p>
<p><b>xdf_get_chconf</b>() gets the configuration of the channel referenced by <i>ch</i> according to the variable list of argument. The variable list is the same list terminated by <b>XDF_NOF</b> as for <b>xdf_set_chconf</b>() excepting that the second part of the couple is not that value but a <b>pointer to the value</b>.</p>
<p>Both functions process the argument list <i>from left to right</i>. This means that if a particular field request provokes an error, none of the field requests on its right will be processed. The order of processing is also important for field requests that influences the value of other fields (like <b>XDF_CF_STOTYPE</b>).</p>
<p>Here is the list of admissible value. The expected type of value is provided in the parenthesis (the expected type of the value for <b>xdf_set_chconf</b>(), or a pointer to this type for <b>xdf_get_chconf</b>()). The default value of each field is provided in squared brackets (however these defaults can be overridden by a call to <b>xdf_set_conf</b>(3) if the file is open for writing. If the file is opened for reading, the default are meaningful only for the fields <b>XDF_CF_ARR*</b>). If a list of data formats is specified in curl brackets, it means that the field is supported only in those formats (no list means that all formats support the field):</p>
<dl> 
<dt><b>XDF_CF_ARRINDEX</b> (int) [0]</dt> 
<dd>Specify the array from/to which the channel value should be transfered. If the mode of the file is <b>XDF_READ</b> and the value is negative, the channel will not be read. If the mode is <b>XDF_WRITE</b> and the value is negative, the function will fail.</dd> 
<dt><b>XDF_CF_ARROFFSET</b> (int) [0 for channel 0, packed channels for the rest]</dt> 
<dd>Specify the offset in the array from/to which the channel value should be transfered.</dd> 
<dt><b>XDF_CF_ARRDIGITAL</b> (int) [0 if writing, 1 if reading]</dt> 
<dd>Indicate that the data in the array from/to which the channel value should be transfered is provided in digital unit. This means in practice that no scaling is performed during the transfer from/to the disk (non zero indicate no scaling).</dd> 
<dt><b>XDF_CF_ARRTYPE</b> (enum xdftype) [same as <b>XDF_CF_STOTYPE</b>]</dt> 
<dd>specify the type in the channel should casted to/from when accessed in the array.</dd> 
<dt><b>XDF_CF_PMIN</b> (double) [min of <b>XDF_CF_ARRTYPE</b>]</dt> 
<dd>Set/get the minimal value that a physical value can get. Cannot be set if XDF_READ.</dd> 
<dt><b>XDF_CF_PMAX</b> (double) [max of <b>XDF_CF_ARRTYPE</b>]</dt> 
<dd>Set/get the maximal value that a physical value can get. Cannot be set if XDF_READ.</dd> 
<dt><b>XDF_CF_STOTYPE</b> (enum xdftype) [any datatype supported by file type]</dt> 
<dd>Specify the type stored in the file of the channel value. If the XDF file has been opened in XDF_READ, this field cannot be set. If this field is successfully set, it will set as well the digital minimum (<b>XDF_CF_DMIN</b>) and the digital maximum (<b>XDF_CF_MAX</b>) to the minimum and maximum values allowed by the data type.</dd> 
<dt><b>XDF_CF_DMIN</b> (double) [min of <b>XDF_CF_STOTYPE</b>]</dt> 
<dd>Set/get the minimal value that a digital value can get. Cannot be set if XDF_READ. This is also automatically set by <b>XDF_CF_STOTYPE</b>.</dd> 
<dt><b>XDF_CF_DMAX</b> (double) [min of <b>XDF_CF_STOTYPE</b>]</dt> 
<dd>Set/get the maximal value that a digital value can get. Cannot be set if XDF_READ. This is also automatically set by <b>XDF_CF_STOTYPE</b>.</dd> 
<dt><b>XDF_CF_LABEL</b> (const char*) [&quot;&quot;]</dt> 
<dd>Set/get the label of the channel. Cannot be set if XDF_READ.</dd> 
<dt><b>XDF_CF_UNIT</b> (const char*) [&quot;&quot;] {EDF BDF GDF}</dt> 
<dd>Set/get the unit of the channel. Cannot be set if XDF_READ.</dd> 
<dt><b>XDF_CF_TRANSDUCTER</b> (const char*) [&quot;&quot;] {EDF BDF GDF}</dt> 
<dd>Set/get the type of sensor used for this channel. Cannot be set if XDF_READ.</dd> 
<dt><b>XDF_CF_PREFILTERING</b> (const char*) [&quot;&quot;] {EDF BDF GDF}</dt> 
<dd>Set/get the information about the filters already applied on channel data. Cannot be set if XDF_READ.</dd> 
<dt><b>XDF_CF_ELECPOS</b> (double[3]) [0,0,0] {GDF}</dt> 
<dd>Position of the sensor/electrode expressed in X,Y,Z components Cannot be set if XDF_READ.</dd> 
<dt><b>XDF_CF_IMPEDANCE</b> (double) [0] {GDF}</dt> 
<dd>Impedance of the sensor/electrode. Cannot be set if XDF_READ.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The two functions returns 0 in case of success. Otherwise -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERROR</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>ch</i> is NULL or <i>field</i> is not a proper value of the enumeration xdffield</dd> 
<dt><b>EPERM</b></dt> 
<dd>The request submitted to <b>xdf_set_chconf</b>() is not allowed for this channel or is forbidden for file opened with the mode <b>XDF_READ</b>.</dd> 
<dt><b>EDOM</b></dt> 
<dd>The value set in <b>xdf_set_chconf</b>() as digital or physical min/max (fields XDF_CF_{D/P}{MIN/MAX}) goes beyond the limits of respectively the stored or array data type.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example of usage of <b>xdf_set_chconf</b>():</p>
 <pre><b></b>
<b>/* Assume xdf referenced an XDF file opened for writing */</b>
<b>unsigned int iarray = 2, offset = 0;</b>
<b>const char label[] = &quot;Channel EEG&quot;;</b>
<b>hchxdf ch = xdf_add_channel(xdf);</b>
<b>xdf_set_chconf(ch, XDF_CF_ARRINDEX, iarray,</b>
<b>                        XDF_CF_ARROFFSET, offset,</b>
<b>                        XDF_CF_LABEL, label,</b>
<b>                        XDF_NOF);</b>
<b></b></pre> <p>Example of usage of <b>xdf_get_chconf</b>():</p>
 <pre><b></b>
<b>/* Assume xdf referenced an XDF file opened for reading */</b>
<b>unsigned int iarray, offset;</b>
<b>const char label[128];</b>
<b>hchxdf ch = xdf_get_channel(xdf, 1);</b>
<b>xdf_get_chconf(ch, XDF_CF_ARRINDEX, &amp;iarray,</b>
<b>                        XDF_CF_ARROFFSET, &amp;offset,</b>
<b>                        XDF_CF_LABEL, &amp;label,</b>
<b>                        XDF_NOF);</b>
<b>printf(&quot;iarray = %u\n&quot;, iarray);</b>
<b>printf(&quot;offset = %u\n&quot;, offset);</b>
<b>printf(&quot;label = %s\n&quot;, label);</b>
<b></b></pre> <h2>SEE ALSO</h2>
<p><b>xdf_copy_chconf</b>(3)</p>
