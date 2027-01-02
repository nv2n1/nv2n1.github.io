---
title: "logmake(1)"
name: "logmake"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logmake/"
description: "logapp – An application output supervisor."
---

<p>logapp – An application output supervisor.</p> <h2>SYNOPSIS</h2>
<p>logapp [option]... application [--logapp_option]... [app.-argument]...</p><p>applicationsymlink [--logapp_option]... [application-argument]...</p><p>Instead of calling logapp directly you can also create a symlink with the name of the application pointing to logapp. Logapp will automatically start the application the name points to. It will also work if the symlink name is prefixed with log.</p><h2>DESCRIPTION</h2>
<p>Logapp is a wrapper utility that helps supervise the execution of applications that produce heavy console output (e.g. make, CVS and Subversion). It does this by logging, trimming, and coloring each line of the output before displaying it. It can be called instead of the executable that should be monitored; it then starts the application and logs all of its console output to a file. The output shown in the terminal is preprocessed, e.g. to limit the length of printed lines and to show the stderr output in a different color. It is also possible to automatically highlight lines that match a certain regular expression. The output is therefore reduced to the necessary amount, and all important lines are easy to identify.</p> <h2>OPTIONS</h2>
<p>The options provided before the <i>application</i> argument are processed directly by logapp. Options provided after the <i>application</i> argument are only parsed if they are prefixed with <b>--logapp_</b> (long option names only) otherwise they are passed to the application. If logapp is called via a symlink all unprefixed options are passed to the application.</p>
<p>Every application usually uses two independent output streams: <i>stdout</i> for normal output and <i>stderr</i> for errors and important messages. Both of them are handled independently by logapp, therefore many options are available for both streams.</p>
<p>Bool options are accepting <i>1/0</i> and <i>true/false</i> as value. For long boolean options the value can be omitted, in that case it will be assumed to be 'true'.</p> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show a short overview over all available options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>--configfile=</b><i>FILE</i></dt> 
<dd>Use a specific configuration file instead of searching the configuration search paths.</dd> 
<dt><b>--showconfig</b></dt> 
<dd>Print the current configuration of logapp and exit before the application is executed. This can be used this to check if all configuration options are setup correctly if something doesn't work as expected.</dd> 
<dt><b>--configsection=</b><i>NAME</i></dt> 
<dd>Enable a specific section in the configuration file. If this option is not provided the application name is used as default.</dd> 
<dt><b>--disable</b></dt> 
<dd>This disables logapp data handling completely. The application is still started, but logapp won't touch the data streams coming from the application. Neither logging nor output formating is performed, only the execution time and the exit state tracked. This is useful if logapp won't be able to deal with expected data correctly, for example when starting curses based applications. Have a look at <b>--disable_keywords</b> to see how this option can be enabled automatically.</dd> 
<dt><b>--disable_keywords=</b><i>keywordlist</i></dt> 
<dd>With this option a list of comma separated keywords can be provided which will cause the <b>--disable</b> to be enabled automatically if found in the applications option list. This is useful if an application usually provides line-based output, but creates binary data or uses a curses based frontend if called with a specific parameter. You can also use the <b>--detectescape</b> option for another way to do this without disabling the logging functionality.</dd> 
<dt><b>--detectescape=</b><i>bool</i></dt> 
<dd>This option can be used to switch escape-sequence detection on or off. With escape-sequence detection logapp will automatically enable char-based stream handling as soon as an escape-sequence is part of the specific stream. This behavior can be useful if you are working with an application that is usually line-based, but starts other applications which may be using escape sequences to format the screen. This option will prevent the terminal from being messed up in that case.</dd> 
<dt><b>--dumbterm=</b><i>bool</i></dt> 
<dd>With this option set to true there will be no terminal output coloring for <i>stdout</i> and <i>stderr</i>. Normally this option is disabled and logapp tries to detect &quot;dumb&quot; terminals itself.</dd> 
<dt><b>--usepty=</b><i>bool</i></dt> 
<dd>This option is only available if logapp has been compiled with PTY support. If PTY support is enabled with this option set to true, logapp will open a <i>pseudo terminal</i> for <i>stdout</i>. This helps wenn running logapp with applications that usually need a real terminal for output. You can disable this option for most line based applications like make, CVS or Subversion. Other applications like telnet or picocom may produce strange results when used without PTY support.</dd> 
<dt><b>--ptyremovecr=</b><i>bool</i></dt> 
<dd>This option is only available if logapp has been compiled with PTY support. When using a pseudo terminal for getting the application output you will always get CR-LF line endings, which is usually not desired when working in UNIX environments. With this option enabled, logapp will automatically translate all CR-LF line endings in LF line endings. This option is enabled as default.</dd> 
<dt><b>--stdout_blen=</b><i>bytes</i></dt> 
 
<dt><b>--stderr_blen=</b><i>bytes</i></dt> 
<dd>The line buffer size can be adjusted for <i>stdout</i> and <i>stderr</i> independently with this option. If the value is too small, lines will be split up if the buffer is full. The default is <i>2048 byte</i> which should be big enough for most applications.</dd> 
<dt><b>--stdout_charbased=</b><i>bool</i></dt> 
 
<dt><b>--stderr_charbased=</b><i>bool</i></dt> 
<dd>If you want to use logapp with applications that do not produce line based output you can enable this options for <i>stdout</i> and <i>stderr</i> independently. With this option enabled logapp won't expect complete lines and will handle data as it comes in. By default all single data packets are written to a new line if this option is enabled, this can be changed with the <b>--alignlog</b> option. If the result will be usable depends on what kind of data is generated by the application.</dd> 
<dt><b>--extended-regexp=</b><i>bool</i></dt> 
<dd>If this option is enabled logapp will interpret provided regular expression patterns as extended regular expressions. The default is to use basic regular expressions.</dd>
</dl> <h3>LOGGING OPTIONS</h3>
<p>This section contains options that affect the logfile.</p>
<dl> 
<dt><b>-l</b>, <b>--logfile=</b><i>file</i></dt> 
<dd>This option can be used to change the file that is used for storing the logged application data. If an empty string is provided, logging is disabled and no logfile will be created. The default is that logapp creates a logfile called <i>logapp.log</i> in the current directory.</dd> 
<dt><b>-a</b>, <b>--appendlog=</b><i>bool</i></dt> 
<dd>This option specifies if the logfile will be truncated or if the data will be appended to an existing file on logapp startup.</dd> 
<dt><b>--maxlogsize=</b><i>kibyte</i></dt> 
<dd>To limit the maximum size of the logfile you can set this option to a value between <i>10 and 4000000 kiBytes</i>. The default is <i>0</i> which disables the logfile size limit. There are different ways implemented how the logfile is limited. Have a look at the options <b>--logrename</b> and <b>--circularlog</b> to learn more. The default way is that the extension .old is added to the logfile and a new logfile is started.</dd> 
<dt><b>--logrename=</b><i>bool</i></dt> 
<dd>This option specifies the behavior when a logfile is to be truncated. If <b>--logrename</b> is enabled the logfile is renamed. The new filename will be the same as before with the extension defined with <b>--oldlogext</b> added. The default extension is .old. This option is used together with the value of <b>--appendlog</b> and <b>--maxlogsize</b></dd> 
<dt><b>--circularlog=</b><i>bool</i></dt> 
<dd>If this option is enabled together with a logfile size limit set with <b>--maxlogsize</b>, the logfile will be used in a circular way. This means if the maximum size is reached, the file pointer is set to the beginning of the file and the old content is overwritten from the beginning. There are tags added to the logfile to help navigating in the file.</dd> 
<dt><b>--oldlogext=</b><i>extension</i></dt> 
<dd>This defines the extion that is used when logapp is renaming a logfile. The <b>--logrename</b> option defines if logapp will rename the file and the default extension is .old.</dd> 
<dt><b>--locklogfile=</b><i>bool</i></dt> 
<dd>With this option active the logfile is locked in order to prevent it to be overwritten by another task. This is useful if otherwise an unreadable mix up of different contents would be the result. Depending on the value of the <b>--maxaltlogfiles</b> option another logfile is chosen with the same name and a number added. Logfile locking is activated by default.</dd> 
<dt><b>--warnlogfilelock=</b><i>bool</i></dt> 
<dd>This options defines if there should be a warning printed to the console if the chosen logfile is already locked or in other means not accessible. In this case there will be a message before the application is started and directly after its execution where the name of the alternative logfile is mentioned. This option is enabled by default. Also have a look at the <b>--printlogname</b> where you can define to always get the current logfile reported.</dd> 
<dt><b>--printlogname=</b><i>bool</i></dt> 
<dd>This option defines if the name of the used logfile should be printed after the application has finished its execution. This option is disabled by default. Also have a look at the <b>--warnlogfilelock</b> where you can enable/disable a warning if the logfile name is changed because of a locked logfile.</dd> 
<dt><b>--maxaltlogfiles=</b><i>number</i></dt> 
<dd>This options defines the maximum number that can be added to the logfile name, if the original file is not accessible. On logapp startup it will be checked if the currently defined logfile is writeable, if this is not the case automatically a number is added to the filename. If the alternative file is also not accessible this number is increased until a file is writable or the value of <i>maxaltlogfiles</i> is reached. In the latter case the application will exit with an error. If a value of 0 is used only the original logfile name is tried. Also have a look at the <b>--warnlogfilelock</b> and <b>--printlogname</b> options to define if there should be messages about the currently used logfile.</dd> 
<dt><b>--alignlog=</b><i>bool</i></dt> 
<dd>This option is used together with <b>--stdout_charbased</b> and <b>--stderr_charbased</b> and defines if data packets are written to the logfile as they come or if they are each written to a new line. The default is that each data packet is written to a new line, set this option to false to disable it.</dd> 
<dt><b>--alignlinebreaks=</b><i>bool</i></dt> 
<dd>This option is used together with <b>--stdout_charbased</b> and <b>--stderr_charbased</b> and aligns the lines to the left in the logfile with regard to prefix and timestamp. This option is enabled by default.</dd> 
<dt><b>--jointimeout=</b><i>time</i></dt> 
<dd>This option is used together with <b>--stdout_charbased</b> and <b>--stderr_charbased</b> and defines a ms timeout for joining single packets to one. This means if for example two chars get written within the timeout, they are treated as one packet. This is best used together with <b>--alignlog</b> and <b>--logtime</b>. Use this option if the data packets have lost their coherency for some reason (e.g. if the data comes through a serial line). This feature is disabled by default and can be enabled by setting <i>time</i> to a value bigger than 0 ms.</dd> 
<dt><b>-t</b>, <b>--logtime=</b><i>bool</i></dt> 
<dd>This option can be enabled to add a ms timestamp to each line of the logfile. Normally the time since the application start is used, but this can be changed with the <b>--logreltime</b> option.</dd> 
<dt><b>--logreltime=</b><i>bool</i></dt> 
<dd>If this option is set this to true, the <b>--logreltime</b> option will use the relative time since the last line for the logged timestamps.</dd> 
<dt><b>--logenv=</b><i>bool</i></dt> 
<dd>With this option set to true logapp will add a list of all active environment variables to the logfile. This option is disabled by default.</dd> 
<dt><b>-p</b>, <b>--stdout_lineprefix=</b><i>prefix</i></dt> 
 
<dt><b>-P</b>, <b>--stderr_lineprefix=</b><i>prefix</i></dt> 
<dd>To be able to distinguish <i>stdout</i> and <i>stderr</i> output in the logfile logapp can prefix each line with a string that indicates if the line belongs to a specific data stream. Those strings can be changed with this option. The default is that <i>stdout</i> does not have a prefix and <i>stderr</i> is prefixed with <i>STDERR:</i>.</dd>
</dl> <h3>CONSOLE OUTPUT OPTIONS</h3>
<p>This section contains options that affect the visual output on the console.</p>
<dl> 
<dt><b>--dumbterm=</b><i>bool</i></dt> 
<dd>This option disables output coloring. This is usually done automatically if a <i>dumb</i> terminal is detected.</dd> 
<dt><b>-s</b>, <b>--print_summary=</b><i>bool</i></dt> 
<dd>If this option is set to true, then a short summary will be printed after the application has terminated. This option is disabled by default.</dd> 
<dt><b>-f</b>, <b>--stdout_fgcol=</b><i>color</i></dt> 
 
<dt><b>-F</b>, <b>--stderr_fgcol=</b><i>color</i></dt> 
<dd>This options define the foreground color for the specific data stream. The value can be one of the entries in the <i>console color table</i> at the end of this section.</dd> 
<dt><b>-b</b>, <b>--stdout_bold=</b><i>bool</i></dt> 
 
<dt><b>-B</b>, <b>--stderr_bold=</b><i>bool</i></dt> 
<dd>This options define if the font for the specific data stream should be printed bold.</dd> 
<dt><b>-r</b>, <b>--stdout_regexp=</b><i>regular expression</i></dt> 
 
<dt><b>-R</b>, <b>--stderr_regexp=</b><i>regular expression</i></dt> 
<dd>The regular expression that can be defined with this option is applied to every line of the specific data stream. On a match the background color changes to the value provided with the <b>--stdout_regexp_bgcol</b> respectively <b>--stderr_regexp_bgcol</b> option.</dd> 
<dt><b>--stdout_regexp_bgcol=</b><i>color</i></dt> 
 
<dt><b>--stderr_regexp_bgcol=</b><i>color</i></dt> 
<dd>This options define the background color for the specific data stream for the case that the appropriate regular expression provided with <b>--stdout_regexp</b> or <b>--stderr_regexp</b> matches. The value can be one of the entries in the <i>console color table</i> at the end of this section.</dd> 
<dt><b>-c</b>, <b>--stdout_clip=</b><i>width</i></dt> 
 
<dt><b>-C</b>, <b>--stderr_clip=</b><i>width</i></dt> 
<dd>This options define at which column the output should be clipped for the specific stream to reduce the amount of data written to the console. If a value of <i>-1</i> is provided clipping is disabled for the stream. A value of <i>-2</i> sets the clipping to the current console width. It is also possible to use <i>disable</i> and <i>auto</i> instead of the numeric values. The default is that <i>stdout</i> is limited to the console width and that clipping is deactivated for <i>stderr</i>. <p><b>Console color table</b></p> <table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">#</td> <td>color</td> </tr> <tr> <td style="border-right-style: solid;">-1</td> <td>(console) default</td> </tr> <tr> <td style="border-right-style: solid;">0</td> <td>black</td> </tr> <tr> <td style="border-right-style: solid;">1</td> <td>red</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>green</td> </tr> <tr> <td style="border-right-style: solid;">3</td> <td>brown</td> </tr> <tr> <td style="border-right-style: solid;">4</td> <td>blue</td> </tr> <tr> <td style="border-right-style: solid;">5</td> <td>magenta</td> </tr> <tr> <td style="border-right-style: solid;">6</td> <td>cyan</td> </tr> <tr> <td style="border-right-style: solid;">7</td> <td>white</td> </tr> </table>  </dd>
</dl> <h3>COMMAND EXECUTION OPTIONS</h3>
<p>This section contains options that configure the execution of commands on regular expression matches.</p>
<dl> 
<dt><b>--exitonexecfail=</b><i>BOOL</i></dt> 
<dd>This option defines if logapp should exit and end the wrapped application if the return value of an executed command indicates a failure. As default this option is disabled and logapp ignores the return state of executed commands.</dd> 
<dt><b>--preexec=</b><i>command</i></dt> 
<dd>The command that can be provided with this option is executed directly before the application is started. At this time the header is already written to the logfile and can be parsed by the command.</dd> 
<dt><b>--postexec=</b><i>command</i></dt> 
<dd>The command that can be provided with this option is executed directly after the application has exited. At this time the logfile is already closed for writing so all application output and the footer are already included and can be processed by the command.</dd> 
<dt><b>-e</b>, <b>--stdout_execregexp=</b><i>regular expression</i></dt> 
 
<dt><b>-E</b>, <b>--stderr_execregexp=</b><i>regular expression</i></dt> 
<dd>The regular expression that can be defined with this option is applied to every line of the specific data stream. On a match the command provided with the <b>--stdout_execcommand</b> respectively <b>--stderr_execcomand</b> option is executed. An empty value for this option disables the regular expression matching.</dd> 
<dt><b>-x</b>, <b>--stdout_execcommand=</b><i>command</i></dt> 
 
<dt><b>-X</b>, <b>--stderr_execcommand=</b><i>command</i></dt> 
<dd>This option defines the command that is executed on a regular expression match. The regular expression can be defined separately for the <i>stdout</i> and <i>stderr</i> stream with the <b>--stdout_execregexp</b> respectively <b>--stderr_execregexp</b> option.</dd>
</dl> <h2>REGULAR EXPRESSIONS</h2>
<p>Regular expressions are patterns that describe strings. Logapp uses this patterns to execute actions based on strings found in the data stream. The implementation is identical to the one that is used by <i>grep</i>.</p>
<p>Logapp understands the &quot;basic&quot; and &quot;extended&quot; syntax of regular expressions as defined by POSIX. The default is to use the basic set, but you can switch to extended patterns with the <b>--extended-regexp</b> parameter. Please have a look at the <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) and <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) manpage for detailed information.</p> <h3>EXAMPLES</h3>
<dl> 
<dt><b>String</b></dt> 
<dd>Matches &quot;String&quot;</dd> 
<dt><b>^String</b></dt> 
<dd>Matches &quot;String&quot; at the beginning of a line</dd> 
<dt><b>String$</b></dt> 
<dd>Matches &quot;String&quot; at the end of a line</dd> 
<dt><b>^String$</b></dt> 
<dd>Line contains only &quot;String&quot;</dd> 
<dt><b>[Ss]tring</b></dt> 
<dd>Matches &quot;String&quot; or &quot;string&quot;</dd> 
<dt><b>Str.ng</b></dt> 
<dd>The dot matches all characters, so this matches for example &quot;String&quot; or &quot;Strong&quot;</dd> 
<dt><b>Str.*ng</b></dt> 
<dd>The dot together with star matches any number of characters, so this matches for example &quot;String&quot; or &quot;Streaming&quot;</dd> 
<dt><b>^[A-Z] *</b></dt> 
<dd>Matches any one of the characters from A to Z at the beginning of a line followed by zero or any number of spaces</dd> 
<dt><b>String\|Word</b></dt> 
<dd>Matches &quot;String&quot; or &quot;Word&quot; when working with <i>basic regular expressions</i></dd> 
<dt><b>String|Word</b></dt> 
<dd>Matches &quot;String&quot; or &quot;Word&quot; when working with <i>extended regular expressions</i></dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TERM</b></dt> 
<dd>This variable is checked to see which type of console logapp is running in. Currently only the value <i>dumb</i> is handled in a special way — by disabling console colors. If the <b>TERM</b> variable is missing also a dumb terminal is assumed. The setting can be overridden by enabling/disabling the dumb terminal mode using the <b>--dumbterm</b> option.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.logapprc</i>, <i>/etc/logapp.conf</i>, <i>/etc/logapp/logapp.conf</i></dt> 
<dd>Configuration file locations that are tried if no <b>--configfile</b> option is provided.</dd>
</dl> <h2>BUGS</h2>
<p>See the <i>TODO</i> file included in the source package.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Michael Brunner</p> <h2>COPYING</h2>
<p>Copyright (C) 2007–2011 Michael Brunner</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the General Public License for more details.</p>
