---

title: "arcplugin(1)"
name: "arcplugin"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arcplugin/"
description: "arcplugin – ARC plugin management utility"
---

<p>arcplugin – ARC plugin management utility</p>
 <h2>DESCRIPTION</h2>
<p>The <b>arcplugin</b> command prints description of ARC plugin or creates ARC Plugin Descriptor (APD) file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>arcplugin [-c] [-r] [-p priority,regex] [-h] plugin_path [plugin_path [...]]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b> -h </b></dt> 
<dd>Prints help message and exits.</dd> 
<dt><b> -c </b></dt> 
<dd>If specified then APD file is created using same name as ARC plugin with suffix. replaced with .apd.</dd> 
<dt><b> -r </b></dt> 
<dd>If specified operation is fully recursive.</dd> 
<dt><b> -p </b></dt> 
<dd>Defines which priority to be assigned for each plugin. Each plugin's kind and name attributes are matched specified regex. One which matches gets specified This option can be specified multiple times. Priority is 32 bit positive integer. Default value is 128.</dd> 
<dt><b> plugin_path </b></dt> 
<dd>full path to ARC plugin loadable module file or directory containing such modules. In last case operation will recurse once into that directory. For fully recursive operation use -r.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to http://bugzilla.nordugrid.org</p>
 <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p>
 <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p>
