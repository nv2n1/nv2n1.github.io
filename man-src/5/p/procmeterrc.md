---
title: "procmeterrc(5)"
name: "procmeterrc"
section: "5"
letter: "p"
url: "/docs/linux/man/5-procmeterrc/"
description: "procmetetrc – The procmeterrc configuration file for procmeter3, procmeter3-xaw, gprocmeter3, procmeter3-gtk1, procmeter3-gtk2, procmeter3-gtk3, procmeter3-log and procmeter3-lcd programs."
---

<p>procmetetrc – The procmeterrc configuration file for procmeter3, procmeter3-xaw, gprocmeter3, procmeter3-gtk1, procmeter3-gtk2, procmeter3-gtk3, procmeter3-log and procmeter3-lcd programs.</p>
 <h2>SYNOPSIS</h2>
<p>This file contains the run-time options for the procmeter3, procmeter3-xaw, gprocmeter3, procmeter3-gtk1, procmeter3-gtk2, procmeter3-gtk3, procmeter3-log and procmeter3-lcd programs. These include the outputs that are displayed, the colours and fonts that are used (for X window outputs), the LCDproc server (for the procmeter-lcd version) and other program options.</p><h2>DESCRIPTION</h2>
<p>The resources for ProcMeter version 3.x are stored in the .procmeterrc file instead of using X resources. This gives more flexibility and allows for much simpler customisation.</p>
<p>When the procmeter3, procmeter3-xaw, gprocmeter3, procmeter3-gtk1, procmeter3-gtk2, procmeter3-gtk3, procmeter3-log or procmeter3-lcd programs start the <b>.procmeterrc</b> file is searched for in the current directory, the current users home directory or the system default installation directory (named procmeterrc). The file is used from the first one of these locations that matches.</p>
<p>The format of the <b>.procmeterrc</b> file is a number of sections with the section names marked in '[]'. As well as the fixed sections (described below) there is a section for each module that is named using the name that the module reports itself to be. There are then further sections for each of the possible outputs of each module. The names of the sections and parameters are not case sensitive although the values that they are given may be. Lines beginning with the characters ';' or '#' are comments and continuation using the '\' character at the end of a line is allowed.</p>
<p>Below is listed the resource values and the sections of the <b>.procmeterrc</b> file that they can exist in.</p>
 <h2>library SECTION</h2>
<p>This section contains the information about the ProcMeter modules that are available. This applies to all versions of the program.</p>
<dl> 
<dt><b>path=...</b></dt> 
<dd>The pathname of the library that contains the compiled ProcMeter modules. (defaults to the program's compiled-in installation location).</dd> 
<dt><b>others=...</b></dt> 
<dd>A list of other modules to be loaded (full pathnames separated by spaces).</dd>
</dl> <h2>startup SECTION</h2>
<p>This section controls how the ProcMeter window should look when the program is started.</p>
<dl> 
<dt><b>order=...</b></dt> 
<dd>A list of the outputs that are to be started up in the order that they are to be displayed (separated by spaces). If command line options are also specified then they appear after those specified here.  </dd>
</dl> <h2>resources SECTION</h2>
<p>This section contains the general program display resources. Not all of the options apply to all of the versions of the program. Specific versions that the options apply to are specified below.</p>
<dl> 
<dt><b>horizontal=...</b></dt> 
<dd>A Boolean to indicate that the outputs are stacked horizontally instead of the default which is vertically. (For X versions of ProcMeter only.)</dd> 
<dt><b>background=...</b></dt> 
<dd>The colour to use as the default background for all outputs. (An X11 colour name or an RGB value in hex as #RRGGBB; for X versions of ProcMeter only.)</dd> 
<dt><b>foreground=...</b></dt> 
<dd>The colour to use as the default foreground for all outputs. (An X11 colour name or an RGB value in hex as #RRGGBB; for X versions of ProcMeter only.)</dd> 
<dt><b>label-font=...</b></dt> 
<dd>The font to use for the label that describes the output. (An X11 font name, also known as an X Logical Font Description; for Xaw and GTK1/2 versions of ProcMeter only.)</dd> 
<dt><b>label-font-pango=...</b></dt> 
<dd>The font to use for the label that describes the output. (A Pango font name; for GTK3 version of ProcMeter only.)</dd> 
<dt><b>label-foreground=...</b></dt> 
<dd>The colour to use as the foreground for the label. (An X11 colour name or an RGB value in hex as #RRGGBB; for X versions of ProcMeter only.)</dd> 
<dt><b>label-position=...</b></dt> 
<dd>The position of the label relative to the body of the output. (Either top, bottom or none; for X versions of ProcMeter only.)</dd> 
<dt><b>grid-foreground=...</b></dt> 
<dd>The colour to use for the grid lines. (An X11 colour name or an RGB value in hex as #RRGGBB; for X versions of ProcMeter only.)</dd> 
<dt><b>graph-solid=...</b></dt> 
<dd>A boolean to indicate if the graph should be solid (the default) or a single line. (yes or no, true or false, 0 or 1; for X versions of ProcMeter only.)</dd> 
<dt><b>grid-min=...</b></dt> 
<dd>The minimum number of grid lines to display on a graph or bar chart. (An integer; for X and LCD versions of ProcMeter only.) This is particularly important with the bar chart because with this set too low the bar will always be the same length on screen and the number of grid lines will change with the data.</dd> 
<dt><b>grid-max=...</b></dt> 
<dd>The maximum number of grid lines to display on a graph or bar chart. (An integer; for X and LCD versions of ProcMeter only.)</dd> 
<dt><b>text-font=...</b></dt> 
<dd>The font to use for the textual outputs. (An X11 font name, also known as an X Logical Font Description; for Xaw and GTK1/2 versions of ProcMeter only.)</dd> 
<dt><b>text-font-pango=...</b></dt> 
<dd>The font to use for the textual outputs. (A Pango font name; for GTK3 version of ProcMeter only.)</dd> 
<dt><b>menu-foreground=...</b></dt> 
<dd>The colour to use as the foreground for the menus. (An X11 colour name or an RGB value in hex as #RRGGBB; for Xaw version of ProcMeter only.)</dd> 
<dt><b>menu-background=...</b></dt> 
<dd>The colour to use as the background for the menus. (An X11 colour name or an RGB value in hex as #RRGGBB; for Xaw and GTK3 versions of ProcMeter only; the background of all items on the same menu must be the same.)</dd> 
<dt><b>menu-font=...</b></dt> 
<dd>The font to use for the menus. (An X11 font name, also known as an X Logical Font Description; for Xaw version of ProcMeter only.)</dd> 
<dt><b>update=...</b></dt> 
<dd>The update interval for the output in seconds (an integer).</dd>
</dl> <h2>LCD SECTION</h2>
<p>This section contains parameters that are only used by the procmeter3-lcd version of the program.</p>
<dl> 
<dt><b>host=...</b></dt> 
<dd>The name of the host that the LCDd daemon is running on.</dd> 
<dt><b>port=...</b></dt> 
<dd>The port number that the LCDd daemon is running on.</dd> 
<dt><b>duration=...</b></dt> 
<dd>The length of time that all of the ProcMeter outputs are displayed on the LCD display for before cycling to the next.</dd> 
<dt><b>priority=...</b></dt> 
<dd>The priority of all of the ProcMeter outputs when they are displayed on the LCD display. This values should be a numeric value for LCDd verions before 0.5 or priority names for later versions. Using numeric values will likely fail for LCDd versions after 0.5 due to a bug in LCDd. The safest solution is not to use this option unless you are sure what value to use.  </dd>
</dl> <h2>MODULE SECTION</h2>
<p>The name of the section is the name of the ProcMeter module (see the help, procmeter3 -h), for example: <i>ProcMeter</i></p>
<p>These can contain any of the resource values which will then apply to all outputs of this module. There are also extra options that can be applied to the module and as defaults for the all of the outputs of that module.</p>
<dl> 
<dt><b>options=...</b></dt> 
<dd>A string containing options that are passed to the module at startup, different modules have different options, see the procmeter3_modules(1) manual page.</dd> 
<dt><b>graph-scale=...</b></dt> 
<dd>The scaling of the graph or bar chart, the number of units between each of the grid lines. (An integer; for X versions of ProcMeter only.)</dd> 
<dt><b>run=...</b></dt> 
<dd>A string that specifies a program that can be run by selecting it from the menu for the left mouse button. (For X versions of ProcMeter only.) The way that the command is run can be specified using one of the following abbreviations; <b>XTerm(</b> <i>command</i> <b>)</b> to run <i>command</i> in an <b>xterm</b> then exit. <b>XTermWait(</b> <i>command</i> <b>)</b> to run <i>command</i> in an <b>xterm</b> and wait for user input before exiting. <b>Shell(</b> <i>command</i> <b>)</b> to run <i>command</i> in an <b>shell</b> and exit. This last one is equivalent to using none of these abbreviations.</dd>
</dl> <h2>OUTPUT SECTION</h2>
<p>The name of the section is the name of the ProcMeter output (see the help, procmeter3 -h), for example: <i>ProcMeter.Version</i></p>
<p>The output sections can contain any of the resource or module options (except ´options') which will then apply only to the specified output. There are also options that can only be applied to individual outputs.</p>
<dl> 
<dt><b>label=...</b></dt> 
<dd>Changes the default label for the output to the specified string.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Below is an example <b>.procmeterrc</b> file, it is a much reduced version of the system default procmeterrc file.</p>
<p> <br/> [startup]</p>
<p> <br/> # ProcMeter version, clock, CPU graph, load text <br/> order=ProcMeter.Version Date_Time.Time_HM \ <br/> Statistics.CPU-g Processes.Load-t</p>
<p> <br/> [resources]</p>
<p> <br/> # The outputs, black on white <br/> foreground = black <br/> background = white</p>
<p> <br/> # A large-medium size text font. <br/> text-font = 8x13 <br/> text-font-pango = Sans 8</p>
<p> <br/> # Solid graphs with at least 5 grid lines in grey. <br/> graph-solid = yes <br/> grid-min = 5 <br/> grid-foreground = grey50</p>
<p> <br/> # Black on white output labels, small font, below the data. <br/> label-font = 5x7 <br/> label-font-pango = Sans 5 <br/> label-foreground = black <br/> label-position = bottom</p>
<p> <br/> # Black on white menu items in a small-medium size font. <br/> menu-foreground = black <br/> menu-background = white <br/> menu-font = 7x13</p>
<p> <br/> [ProcMeter.Version]</p>
<p> <br/> # A smaller font than normal with no label. <br/> text-font = 6x10 <br/> text-font-gtk3 = Sans 6 <br/> label-position = none</p>
<p> <br/> [Statistics]</p>
<p> <br/> [Statistics.CPU]</p>
<p> <br/> # The minimum number of grid lines, they are 20% each. <br/> grid-min = 5</p>
<p> <br/> [Processes]</p>
<p> <br/> run = XTerm(top)</p>
<p> <br/> [Network]</p>
<p> <br/> # To pick up extra devices not automatically recognised. <br/> #options=ppp0 slip0</p>
 <h2>FILES</h2>
<p><b>./.procmeterrc</b></p>
<p><b>~/.procmeterrc</b></p>
<p><b>/usr/local/lib/X11/ProcMeter3/procmeterrc</b> or <b>/usr/lib/X11/ProcMeter3/procmeterrc</b></p>
 <h2>SEE ALSO</h2>
<p>procmeter3(1), procmeter3-xaw(1), gprocmeter3(1), procmeter3-gtk1(1), procmeter3-gtk2(1), procmeter3-gtk3(1), procmeter3-log(1), procmeter3-lcd(1), procmeter3_modules(1).</p>
 <h2>AUTHOR</h2>
<p>Andrew M. Bishop (c) 1998-2011</p>
