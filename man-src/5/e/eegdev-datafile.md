---
title: "eegdev-datafile(5)"
name: "eegdev-datafile"
section: "5"
letter: "e"
url: "/docs/linux/man/5-eegdev-datafile/"
description: "eegdev-datafile – eegdev backend for reading from biosignal data file"
---

<p>eegdev-datafile – eegdev backend for reading from biosignal data file</p> <h2>DESCRIPTION</h2>
<p>The <b>datafile</b> plugin implements the backend for the eegdev library for sourcing signal from a biosignal data file. This plugin supports all the file formats supported by the xdffileio library.</p> <h2>CONFIGURATION</h2>
<p>This plugin supports several options. The default value will be used if none of the configuration files nor the configuration string (see <b>egd_open</b>(3)) specify the option.</p>
<dl> 
<dt><b>path</b></dt> 
<dd>Specifies the path to the datafile that should be used as a signal source. The default value is &quot;test.bdf&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/eegdev/eegdev.conf</dt> 
<dd>Shared configuration file.</dd> 
<dt>/etc/eegdev/datafile.conf</dt> 
<dd>Configuration file loaded when the <b>datafile</b> plugin is used. The settings specified here overrides the settings in the shared configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>egd_open</b>(3), <b>eegdev-options</b>(5)</p>
