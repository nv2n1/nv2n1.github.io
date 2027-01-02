---
title: "procmeter3-xaw(1)"
name: "procmeter3-xaw"
section: "1"
letter: "p"
url: "/docs/linux/man/1-procmeter3-xaw/"
description: "procmeter3, procmeter3-xaw – A user friendly system monitoring program."
---

<p>procmeter3, procmeter3-xaw – A user friendly system monitoring program.</p>
 <h2>SYNOPSIS</h2>
<pre><code>procmeter3|procmeter3-xaw [-w &lt;hint1&gt;[,&lt;hint2&gt;]] [-h|--help] [--rc=&lt;filename&gt;] [--...] [...] [X windows options]</code></pre><h2>DESCRIPTION</h2>
<p><i>ProcMeter</i> Displays one or more pieces of information about the operating system and other resources. Most of the information that is displayed comes from the /proc filesystem. The program is modular and very configurable.</p>
 <h2>OPTIONS</h2>
<p>The command line options are described below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Provides a help message listing the available outputs. This will be different for different computers depending on the Linux kernel version that is being used and the hardware/software that is configured.</dd> 
<dt><b>-w</b></dt> 
<dd>Gives Extended Window Manager hints (EWMH) to change the way that the Window Manager treats the ProcMeter3 window. Implemented hints are: above, below, skip_pager, skip_taskbar, sticky. <p>You can give more than one hint separated by commas (e. g. -w above,skip_taskbar,sticky), or use -w multiple times (e. g. -w above -w sticky).</p> </dd> 
<dt><b>--rc=&lt;filename&gt;</b></dt> 
<dd>Load the specified <b>.procmeterrc</b> file in stead of the searching in the usual places.</dd> 
<dt><b>--...</b></dt> 
<dd>A list of configuration file options that will override the values in the <b>.procmeterrc</b> file. The format of these options is (for example) <i>--resources.background=grey50</i> which is equivalent to the entry in the .procmeterrc file of <p> <br/> [resources] <br/> background = grey50</p> <p>All spaces around the equal sign must be removed and if spaces are required in the value on the right hand side then quotes must be used around the entire command line option.</p> </dd> 
<dt><b>...</b></dt> 
<dd>A list of names of outputs that are to be displayed. This can include any of the outputs that are available (see the -h option). For the CPU usage is in a module named <b>Statistics</b> with an output named <b>CPU</b> and there are graph (-g), text (-t) and bar (-b) options. To display the CPU usage graph you would use the command line option <b>Statistics.CPU-g</b></dd> 
<dt><b>X</b> windows<b> options</b></dt> 
<dd>The standard set of X Windows program options, see X(1) for information. These include <b>-geometry</b> to set the size of the window, <b>-display</b> to set the display and other general X window options.  </dd>
</dl> <h2>USAGE</h2>
<p>When started the program will display all of the requested information in a set of output panels (vertically aligned by default). Each output can be either a graph, text or bar, and can have a label indicating what it represents. The outputs that are displayed are those from the command line and those from the <b>.procmeterrc</b> configuration file.</p>
<p>The left mouse button will produce a menu of options that are specific to the output that is selected. The <b>Properties</b> option on this menu will give more detailed information about the origin and meaning of the information that is displayed. When the properties information window is displayed, clicking on another output will change the displayed information. The <b>Move to Above</b> and <b>Move to Below</b> options allow the output to be moved around in the window. Selecting one of these options will change the mouse cursor to a hand, use this to select another output. The output that was selected first will be moved to above or below the output that was selected second. The <b>Run</b> option on the menu (which may not be available on all outputs) will run the specified command. This may be to display a list of running processes, show the amount of free memory or disk space for example. This menu option is configurable in the <b>.procmeterrc</b> file.</p>
<p>The right mouse button will produce a set of menus that list the modules that are available and for each of them the available set of outputs. There are three types of output, text and two graphical outputs, these are indicated in the sub-menus by icons. Selecting one of the outputs from a sub-menu will cause that output to be displayed if it is not already visible. If it is currently displayed then it will be disabled. Those that are currently displayed are indicated by a marker to the left in the sub-menu. When the output is added to the window it will be placed at the bottom, use the left mouse button to move it if required.</p>
<p>The middle mouse button will display the sub-menu that is associated with the module for the output that is selected. This is one of sub-menus that are found with the right mouse button.</p>
 <h2>MODULES</h2>
<p>The modules that are available for procmeter3 and procmeter3-xaw are described in the procmeter3_modules(1) manual page.</p>
 <h2>X RESOURCES</h2>
<p>As with all X Window programs X resources can be used. For this version of ProcMeter (compared to previous versions) this is not the default method of configuring the program. The file $HOME/.procmeterrc contains the configuration information.</p>
 <h2>SEE ALSO</h2>
<p>X(1) procmeterrc(5) procmeter3_modules(1)</p>
 <h2>AUTHOR</h2>
<p>Andrew M. Bishop 1998-2008</p>
