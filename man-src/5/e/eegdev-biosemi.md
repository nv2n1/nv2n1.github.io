---
title: "eegdev-biosemi(5)"
name: "eegdev-biosemi"
section: "5"
letter: "e"
url: "/docs/linux/man/5-eegdev-biosemi/"
description: "eegdev-biosemi – eegdev backend for Biosemi ActiveTwo hardware"
---

<p>eegdev-biosemi – eegdev backend for Biosemi ActiveTwo hardware</p> <h2>DESCRIPTION</h2>
<p>The <b>biosemi</b> plugin implements the backend for the eegdev library for Biosemi Activetwo hardware. It supports both Mk1 and Mk2 models.</p> <h2>CONFIGURATION</h2>
<p>This plugin supports several options. The default value will be used if none of the configuration files nor the configuration string (see <b>egd_open</b>(3)) specify the option.</p>
<dl> 
<dt><b>numch</b></dt> 
<dd>Number of channel that should be supported by the BIOSEMI system. Accepted values are <b>32</b>, <b>64</b>, <b>128</b> or <b>256</b>. Beware that the value can be set superior to the actual number of ADC subsystem embedded into the acquisition hardware. If it is the case, the additional channel will return always 0. The default value is &quot;64&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/eegdev/eegdev.conf</dt> 
<dd>Shared configuration file.</dd> 
<dt>/etc/eegdev/biosemi.conf</dt> 
<dd>Configuration file loaded when the plugin is used. The settings specified here overrides the settings in the shared configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>egd_open</b>(3), <b>eegdev-options</b>(5)</p>
