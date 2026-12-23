---
title: "gprofng-display-html(1)"
name: "gprofng-display-html"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gprofng-display-html/"
description: "gprofng-display-html – Generate an HTML based directory structure to browse the profiles"
---

<p>gprofng-display-html – Generate an HTML based directory structure to browse the profiles</p> <h2>SYNOPSIS</h2>
<pre><code>gprofng display html [option(s)]
    experiment(s)</code></pre><h2>DESCRIPTION</h2>
<p>Process one or more experiments to generate a directory containing the <i>index.html</i> file that may be used to browse the experiment data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose mode to show diagnostic messages about the processing of the data. By default verbose mode is disabled.</dd> 
<dt><b>-d [</b><i>db-vol-size</i><b>], --debug[=</b><i>db-vol-size</i><b>]</b></dt> 
<dd>Control the printing of run time debug information to assist with the troubleshooting, or further development of this tool. <p>The <i>db-vol-size</i> parameter controls the output volume and is one from the list <b>s</b>, <b>S</b>, <b>m</b>, <b>M</b>, <b>l</b>, <b>L</b>, <b>xl</b>, or <b>XL</b>. If <i>db-vol-size</i> is not set, a modest amount of information is printed. This is equivalent to select <b>s</b>, or <b>S</b>. The volume of data goes up as the size increases. Note that currently <b>l/L</b> is equivalent to <b>xl/XL</b>, but this is expected to change in future updates. By default debug mode is disabled.</p> </dd> 
<dt><b>--highlight-percentage=</b><i>value</i></dt> 
<dd>Set a percentage value in the interval [0,100] to select and color code source lines, as well as instructions, that are within this percentage of the maximum metric value(s). The default is 90 (%). A value of zero disables this feature.</dd> 
<dt><b>-o</b> <i>dirname</i><b>, --output=</b><i>dirname</i></dt> 
<dd>Use <i>dirname</i> as the directory name to store the results in. In absence of this option, the default name is <b>display.&lt;n&gt;.html</b>. This directory is created in the current directory. The number <i>&lt;n&gt;</i> is the first positive integer number not in use in this naming scheme. An existing directory with the same name is not overwritten. In case the directory exists already, an error message is printed and the tool terminates.</dd> 
<dt><b>-O</b> <i>dirname</i><b>, --overwrite=</b><i>dirname</i></dt> 
<dd>Use <i>dirname</i> as the directory name to store the results in. In absence of this option, the default name is <b>display.&lt;n&gt;.html</b>. This directory is created in the current directory. The number <i>&lt;n&gt;</i> is the first positive integer number not in use in this naming scheme. An existing directory with the same name is silently overwritten.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Disable the display of all warning, debug, verbose and any other messages. If enabled, the settings for verbose and debug are accepted, but ignored. With this option, there is no screen output, other than errors. By default quiet mode is disabled.</dd> 
<dt><b>--nowarnings</b></dt> 
<dd>Disable the printing of warning messages on stdout. By default warning messages are printed.</dd>
</dl> <h2>NOTES</h2>
<ul> <li>The options and values are case sensitive.</li> <li>In this release, the option syntax has changed to be more compliant with other tools and commands. <p>The options that used to have an <b>on</b> or <b>off</b> value only, now act as a switch. The option negates the default setting. For example, by default, verbose mode is disabled. It is enabled by using the <b>--verbose</b> option.</p> <p>The long options, those starting with &quot;--&quot;, that require a value, expect the &quot;=&quot; sign between the option and the value.</p> <p>While the previous syntax and choices are accepted still, we strongly recommend to change the usage of the options according to the new syntax and values. At some point, these legacy settings may no longer be accepted.</p> <p>To assist with the transition, a warning message is shown if the legacy syntax, or value, or both, are used.</p> </li> <li>The <b>-hp</b> option is still accepted, but it will be deprecated in a future release. Use the <b>--highlight-percentage</b> option instead.</li> <li>When setting a directory name for the HTML files to be stored in, make sure that umask is set to the correct access permissions.</li> <li>Regardless of the setting for the warning messages, if there are warnings, they are accessible through the main <i>index.html</i> page.</li> <li>The tool tries to accumulate as many warnings and errors as possible, before taking action. In this way, it is easier to address multiple issues at once. As a result of this approach, it may be that the messages do not show immediately. In particular, warnings are shown towards the end of the execution, but one or more errors will terminate execution before the processing begins.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprofng/">gprofng</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-archive/">gprofng-archive</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-collect-app/">gprofng-collect-app</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-src/">gprofng-display-src</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-text/">gprofng-display-text</a></b>(1)</p>
<p>The user guide for gprofng is maintained as a Texinfo manual. If the <b>info</b> and <b>gprofng</b> programs are correctly installed, the command <b>info gprofng</b> should give access to this document.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2022-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
