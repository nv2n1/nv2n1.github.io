---
title: "procmeter3-log(1)"
name: "procmeter3-log"
section: "1"
letter: "p"
url: "/docs/linux/man/1-procmeter3-log/"
description: "procmeter3-log – A system monitoring / logging program."
---

<p>procmeter3-log – A system monitoring / logging program.</p>
 <h2>SYNOPSIS</h2>
<pre><code>procmeter3-log [-h|--help] [--rc=&lt;filename&gt;] [--...] [...]</code></pre><h2>DESCRIPTION</h2>
<p><i>ProcMeter</i> Displays one or more pieces of information about the operating system and other resources. Most of the information that is displayed comes from the /proc filesystem. The program is modular and very configurable.</p>
 <h2>OPTIONS</h2>
<p>The command line options are described below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Provides a help message listing the available outputs. This will be different for different computers depending on the Linux kernel version that is being used and the hardware/software that is configured.</dd> 
<dt><b>--rc=&lt;filename&gt;</b></dt> 
<dd>Load the specified <b>.procmeterrc</b> file in stead of the searching in the usual places.</dd> 
<dt><b>--...</b></dt> 
<dd>A list of configuration file options that will override the values in the <b>.procmeterrc</b> file. The format of these options is (for example) <i>--library.path=/usr/local/procmeter3</i> which is equivalent to the entry in the .procmeterrc file of <p> <br/> [library] <br/> path = /usr/local/procmeter3</p> <p>All spaces around the equal sign must be removed and if spaces are required in the value on the right hand side then quotes must be used around the entire command line option.</p> </dd> 
<dt><b>...</b></dt> 
<dd>A list of names of outputs that are to be displayed. This can include any of the outputs that are available (see the -h option). For the CPU usage is in a module named <b>Statistics</b> with an output named <b>CPU</b> and there are graph (-g), text (-t) and bar (-b) options. Since this version of the program does not display anything, but logs the data to a file it does not matter which one is chosen. To store the CPU usage data you would use the command line option <b>Statistics.CPU-t</b>  </dd>
</dl> <h2>USAGE</h2>
<p>When started the program will log all of the requested information on the standard output (stdout). The outputs that are displayed are those from the command line and those from the <b>.procmeterrc</b> configuration file.</p>
 <h2>MODULES</h2>
<p>The modules that are available for procmeter3-log are described in the procmeter3_modules(1) manual page.</p>
 <h2>SEE ALSO</h2>
<p>procmeterrc(5) procmeter3_modules(1)</p>
 <h2>AUTHOR</h2>
<p>Andrew M. Bishop 1998-2007</p>
