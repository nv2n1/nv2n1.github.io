---
title: "eegdev-open-options(5)"
name: "eegdev-open-options"
section: "5"
letter: "e"
url: "/docs/linux/man/5-eegdev-open-options/"
description: "eegdev-open-options – Device configuration format specification"
---

<p>eegdev-open-options – Device configuration format specification</p> <h2>DESCRIPTION</h2> <h3>Syntax of the configuration string</h3>
<p>The device configuration string should follow the syntax:</p>
<p> <br/> device[[|option1|value1]...[|optionN|valueN]] <br/>
</p>
<p>If the specified device does not support a certain pair of option|value, this will be silently ignored by the opening function. <i>device</i> should be the name of a eegdev plugin or <b>any</b>. In the later case, it will try to open one of the devices supported by the installed plugins.</p> <h3>Syntax of the configuration files</h3>
<p>The configuration files are made of statements (at most one per line) following this syntax (whitespace are ignored): <br/> option = value <br/>
</p>
<p>Comments are preceded by the '#' character:</p>

<pre># comment line 1
# comment line 2
option = value #comment2</pre><h2>FILES</h2>
<dl> 
<dt>/etc/eegdev/eegdev.conf</dt> 
<dd>Shared configuration file.</dd> 
<dt>/etc/eegdev/&lt;plugin&gt;.conf</dt> 
<dd>Configuration file loaded when the plugin <i>&lt;plugin&gt;</i> is used. The settings specified here overrides the settings in the shared configuration file.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Configuration string examples</h3>
<p>Device sourcing its data from the GDF file located at &quot;/home/user/data.gdf&quot;: <br/> datafile|path|/home/user/data.gdf <br/>
</p>
<p>Biosemi device configured to use 32 electrodes: <br/> biosemi|numch|32 <br/>
</p>
<p>gTec system consisting in a chain of 2 systems (the first 2 available) with a notch filter at 60Hz without lowpass or highpass sampling at 512Hz (default sampling rate): <br/> gtec|notch|60|lowpass|none|highpass|none|deviceid|any+any <br/>
</p>
<p>Any supported type of device but should have the serial number UB-2009.10.06 if it is a gTec system: <br/> any|deviceid|UB-2009.10.06 <br/>
</p> <h3>Configuration file example</h3><pre># gTec configuration examples
notch  = 60 # Notch value for USA
lowpass =none
highpass=none
 # Specify a coupled system by default
deviceid = any+any</pre><h2>SEE ALSO</h2>
<p><b>egd_open</b>(3)</p>
