---
title: "egd_open(3)"
name: "egd_open"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_open/"
description: "egd_open – Open an EEG device"
---

<p>egd_open – Open an EEG device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
struct eegdev* egd_open(const char* devstring);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_open</b>() opens a EEG device according to the <i>devstring</i> description. If <i>devstring</i> is NULL, the first device supported by the library will be opened.</p>
<p>The <i>devstring</i> argument specifies the type of EEG device required to be opened and the parameters parameters which the system should be configured with (overriding defaults settings). The syntax of the string is defined in <b>eegdev-open-options</b>(5).</p>
<p>The syntax may change in future releases and programs should not rely on it to configure the device. It is provided only to users of the programs to select the EEG acquisition device and configure it. Programs using the eegdev library should pass the string provided by the users untouched.</p>
<p><i>devstring</i> is not the only way to provides configuration information about the device to open. The configuration is read from the configuration files. The final values of the settings provided to the opening function are defined (and overriden) in the following order:</p>
<dl> 
<dt> *</dt> 
<dd>default values</dd> 
<dt> *</dt> 
<dd>shared configuration file</dd> 
<dt> *</dt> 
<dd>device specific configuration file</dd> 
<dt> *</dt> 
<dd><i>devstring</i></dd>
</dl>
<p>This order indicates that a setting value specified in <i>devstring</i> will always override any setting value defined by other mean.</p> <h2>RETURN VALUE</h2>
<p>The function returns a pointer to the opened EEG device in case of success. Otherwise NULL is returned <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_open</b>() will fail if:</p>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>the device part of <i>devstring</i> does not refer to a device supported by any of the installed eegdev plugin modules.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>one of the option specified in <i>devstring</i> is unknown.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>The specified device is not connected.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The specified device is already in use.</dd> 
<dt><b>ECHILD</b></dt> 
<dd>The specified device needs an auxiliary child process whose executable file cannot be found.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>EEGDEV_PLUGINS_DIR</b></dt> 
<dd>This variable controls which folder should be search to find plugin modules. If unset, they will be searched in the subfolder <b>eegdev</b> of the installation folder of the libraries.</dd> 
<dt><b>EEGDEV_CONF_DIR</b></dt> 
<dd>This variable controls which folder should be search to find the configuration files. If unset, they will be searched in <b>/etc/eegdev</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>egd_close</b>(3), <b>eegdev-open-options</b>(5)</p>
