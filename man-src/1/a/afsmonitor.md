---
title: "afsmonitor(1)"
name: "afsmonitor"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afsmonitor/"
description: "afsmonitor – Monitors File Servers and Cache Managers"
---

<p>afsmonitor – Monitors File Servers and Cache Managers</p> <h2>SYNOPSIS</h2>
<p>afsmonitor [initcmd] [-config &lt;configuration file&gt;] [-frequency &lt;poll frequency, in seconds&gt;] [-output &lt;storage file name&gt;] [-detailed] [-debug &lt;debug output file&gt;] [-fshosts &lt;list of file servers to monitor&gt;+] [-cmhosts &lt;list of cache managers to monitor&gt;+] [-buffers &lt;number of buffer slots&gt;] [-version] [-help]</p><p>afsmonitor [i] [-co &lt;configuration file&gt;] [-fr &lt;poll frequency, in seconds&gt;] [-o &lt;storage file name&gt;] [-det] [-deb &lt;debug output file&gt;] [-fs &lt;list of file servers to monitor&gt;+] [-cm &lt;list of cache managers to monitor&gt;+] [-b &lt;number of buffer slots&gt;] [-version] [-h]</p><h2>DESCRIPTION</h2>
<p>The afsmonitor command initializes a program that gathers and displays statistics about specified File Server and Cache Manager operations. It allows the issuer to monitor, from a single location, a wide range of File Server and Cache Manager operations on any number of machines in both local and foreign cells.</p>
<p>There are 271 available File Server statistics and 571 available Cache Manager statistics, listed in the appendix about <b>afsmonitor</b> statistics in the <i>OpenAFS Administration Guide</i>. By default, the command displays all of the relevant statistics for the file server machines named by the <b>-fshosts</b> argument and the client machines named by the <b>-cmhosts</b> argument. To limit the display to only the statistics of interest, list them in the configuration file specified by the <b>-config</b> argument. In addition, use the configuration file for the following purposes:</p>
<ul> <li>To set threshold values for any monitored statistic. When the value of a statistic exceeds the threshold, the <b>afsmonitor</b> command displays it in reverse video. There are no default threshold values.</li> <li>To invoke a program or script automatically when a statistic exceeds its threshold. The AFS distribution does not include any such scripts.</li> <li>To list the file server and client machines to monitor, instead of using the <b>-fshosts</b> and <b>-cmhosts</b> arguments.</li>
</ul>
<p>For a description of the configuration file, see <b>afsmonitor</b>(5).</p> <h2>CAUTIONS</h2>
<p>The following software must be accessible to a machine where the <b>afsmonitor</b> program is running:</p>
<ul> <li>The AFS xstat libraries, which the afsmonitor program uses to gather data.</li> <li>The curses graphics package, which most UNIX distributions provide as a standard utility.</li>
</ul>
<p>The <b>afsmonitor</b> screens format successfully both on so-called dumb terminals and in windowing systems that emulate terminals. For the output to looks its best, the display environment needs to support reverse video and cursor addressing. Set the TERM environment variable to the correct terminal type, or to a value that has characteristics similar to the actual terminal type. The display window or terminal must be at least 80 columns wide and 12 lines long.</p>
<p>The <b>afsmonitor</b> program must run in the foreground, and in its own separate, dedicated window or terminal. The window or terminal is unavailable for any other activity as long as the <b>afsmonitor</b> program is running. Any number of instances of the <b>afsmonitor</b> program can run on a single machine, as long as each instance runs in its own dedicated window or terminal. Note that it can take up to three minutes to start an additional instance.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>initcmd</b></dt> 
<dd>Accommodates the command's use of the AFS command parser, and is optional.</dd> 
<dt><b>-config</b> &lt;<i>file</i>&gt;</dt> 
<dd>Names the configuration file which lists the machines to monitor, statistics to display, and threshold values, if any. A partial pathname is interpreted relative to the current working directory. Provide this argument if not providing the <b>-fshosts</b> argument, <b>-cmhosts</b> argument, or neither. For instructions on creating this file, see the preceding <b>DESCRIPTION</b> section, and the section on the <b>afsmonitor</b> program in the <i>OpenAFS Administration Guide</i>.</dd> 
<dt><b>-frequency</b> &lt;<i>poll frequency</i>&gt;</dt> 
<dd>Specifies in seconds how often the afsmonitor program probes the File Servers and Cache Managers. Valid values range from 1 to 86400 (which is 24 hours); the default value is 60. This frequency applies to both File Servers and Cache Managers, but the <b>afsmonitor</b> program initiates the two types of probes, and processes their results, separately. The actual interval between probes to a host is the probe frequency plus the time required for all hosts to respond.</dd> 
<dt><b>-output</b> &lt;<i>file</i>&gt;</dt> 
<dd>Names the file to which the afsmonitor program writes all of the statistics that it collects. By default, no output file is created. See the section on the <b>afsmonitor</b> command in the <i>OpenAFS Administration</i> <i>Guide</i> for information on this file.</dd> 
<dt><b>-detailed</b></dt> 
<dd>Formats the information in the output file named by <b>-output</b> argument in a maximally readable format. Provide the <b>-output</b> argument along with this one.</dd> 
<dt><b>-fshosts</b> &lt;<i>host</i>&gt;+</dt> 
<dd>Names one or more machines from which to gather File Server statistics. For each machine, provide either a fully qualified host name, or an unambiguous abbreviation (the ability to resolve an abbreviation depends on the state of the cell's name service at the time the command is issued). This argument can be combined with the <b>-cmhosts</b> argument, but not with the <b>-config</b> argument.</dd> 
<dt><b>-cmhosts</b> &lt;<i>host</i>&gt;+</dt> 
<dd>Names one or more machines from which to gather Cache Manager statistics. For each machine, provide either a fully qualified host name, or an unambiguous abbreviation (the ability to resolve an abbreviation depends on the state of the cell's name service at the time the command is issued). This argument can be combined with the <b>-fshosts</b> argument, but not with the <b>-config</b> argument.</dd> 
<dt><b>-buffers</b> &lt;<i>slots</i>&gt;</dt> 
<dd>Is nonoperational and provided to accommodate potential future enhancements to the program.</dd> 
<dt><b>-debug</b> &lt;<i>debut output file</i>&gt;</dt> 
<dd>Turns on debugging output, and writes debugging information to the specified file.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd> 
<dt><b>-version</b></dt> 
<dd>Prints the program version and then exits. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The afsmonitor program displays its data on three screens:</p>
<dl> 
<dt>System Overview</dt> 
<dd>This screen appears automatically when the <b>afsmonitor</b> program initializes. It summarizes separately for File Servers and Cache Managers the number of machines being monitored and how many of them have <i>alerts</i> (statistics that have exceeded their thresholds). It then lists the hostname and number of alerts for each machine being monitored, indicating if appropriate that a process failed to respond to the last probe.</dd> 
<dt>File Server</dt> 
<dd>This screen displays File Server statistics for each file server machine being monitored. It highlights statistics that have exceeded their thresholds, and identifies machines that failed to respond to the last probe.</dd> 
<dt>Cache Managers</dt> 
<dd>This screen displays Cache Manager statistics for each client machine being monitored. It highlights statistics that have exceeded their thresholds, and identifies machines that failed to respond to the last probe.</dd>
</dl>
<p>Fields at the corners of every screen display the following information:</p>
<ul> <li>In the top left corner, the program name and version number.</li> <li>In the top right corner, the screen name, current and total page numbers, and current and total column numbers. The page number (for example, &quot;p. 1 of 3&quot;) indicates the index of the current page and the total number of (vertical) pages over which data is displayed. The column number (for example, &quot;c. 1 of 235&quot;) indicates the index of the current leftmost column and the total number of columns in which data appears. (The symbol &quot;&gt;&gt;&gt;&quot; indicates that there is additional data to the right; the symbol &quot;&lt;&lt;&lt;&quot; indicates that there is additional data to the left.)</li> <li>In the bottom left corner, a list of the available commands. Enter the first letter in the command name to run that command. Only the currently possible options appear; for example, if there is only one page of data, the &quot;next&quot; and &quot;prev&quot; commands, which scroll the screen up and down respectively, do not appear. For descriptions of the commands, see the following section about navigating the display screens.</li> <li>In the bottom right corner, the &quot;probes&quot; field reports how many times the program has probed File Servers (&quot;fs&quot;), Cache Managers (&quot;cm&quot;), or both. The counts for File Servers and Cache Managers can differ. The &quot;freq&quot; field reports how often the program sends probes.</li>
</ul> <h3>Navigating the afsmonitor Display Screens</h3>
<p>As noted, the lower left hand corner of every display screen displays the names of the commands currently available for moving to alternate screens, which can either be a different type or display more statistics or machines of the current type. To execute a command, press the lowercase version of the first letter in its name. Some commands also have an uppercase version that has a somewhat different effect, as indicated in the following list.</p>
<dl> 
<dt>&quot;cm&quot;</dt> 
<dd>Switches to the &quot;Cache Managers&quot; screen. Available only on the &quot;System Overview&quot; and &quot;File Servers&quot; screens.</dd> 
<dt>&quot;fs&quot;</dt> 
<dd>Switches to the &quot;File Servers&quot; screen. Available only on the &quot;System Overview&quot; and the &quot;Cache Managers&quot; screens.</dd> 
<dt>&quot;left&quot;</dt> 
<dd>Scrolls horizontally to the left, to access the data columns situated to the left of the current set. Available when the &quot;&lt;&lt;&lt;&quot; symbol appears at the top left of the screen. Press uppercase &quot;L&quot; to scroll horizontally all the way to the left (to display the first set of data columns).</dd> 
<dt>&quot;next&quot;</dt> 
<dd>Scrolls down vertically to the next page of machine names. Available when there are two or more pages of machines and the final page is not currently displayed. Press uppercase &quot;N&quot; to scroll to the final page.</dd> 
<dt>&quot;oview&quot;</dt> 
<dd>Switches to the &quot;System Overview&quot; screen. Available only on the &quot;Cache Managers&quot; and &quot;File Servers&quot; screens.</dd> 
<dt>&quot;prev&quot;</dt> 
<dd>Scrolls up vertically to the previous page of machine names. Available when there are two or more pages of machines and the first page is not currently displayed. Press uppercase &quot;N&quot; to scroll to the first page.</dd> 
<dt>&quot;right&quot;</dt> 
<dd>Scrolls horizontally to the right, to access the data columns situated to the right of the current set. This command is available when the &quot;&gt;&gt;&gt;&quot; symbol appears at the upper right of the screen. Press uppercase &quot;R&quot; to scroll horizontally all the way to the right (to display the final set of data columns).</dd>
</dl> <h3>The System Overview Screen</h3>
<p>The &quot;System Overview&quot; screen appears automatically as the <b>afsmonitor</b> program initializes. This screen displays the status of as many File Server and Cache Manager processes as can fit in the current window; scroll down to access additional information.</p>
<p>The information on this screen is split into File Server information on the left and Cache Manager information on the right. The header for each grouping reports two pieces of information:</p>
<ul> <li>The number of machines on which the program is monitoring the indicated process.</li> <li>The number of alerts and the number of machines affected by them (an <i>alert</i> means that a statistic has exceeded its threshold or a process failed to respond to the last probe).</li>
</ul>
<p>A list of the machines being monitored follows. If there are any alerts on a machine, the number of them appears in square brackets to the left of the hostname. If a process failed to respond to the last probe, the letters &quot;PF&quot; (probe failure) appear in square brackets to the left of the hostname.</p> <h3>The File Servers Screen</h3>
<p>The &quot;File Servers&quot; screen displays the values collected at the most recent probe for File Server statistics.</p>
<p>A summary line at the top of the screen (just below the standard program version and screen title blocks) specifies the number of monitored File Servers, the number of alerts, and the number of machines affected by the alerts.</p>
<p>The first column always displays the hostnames of the machines running the monitored File Servers.</p>
<p>To the right of the hostname column appear as many columns of statistics as can fit within the current width of the display screen or window; each column requires space for 10 characters. The name of the statistic appears at the top of each column. If the File Server on a machine did not respond to the most recent probe, a pair of dashes (&quot;--&quot;) appears in each column. If a value exceeds its configured threshold, it is highlighted in reverse video. If a value is too large to fit into the allotted column width, it overflows into the next row in the same column.</p> <h3>The Cache Managers Screen</h3>
<p>The &quot;Cache Managers&quot; screen displays the values collected at the most recent probe for Cache Manager statistics.</p>
<p>A summary line at the top of the screen (just below the standard program version and screen title blocks) specifies the number of monitored Cache Managers, the number of alerts, and the number of machines affected by the alerts.</p>
<p>The first column always displays the hostnames of the machines running the monitored Cache Managers.</p>
<p>To the right of the hostname column appear as many columns of statistics as can fit within the current width of the display screen or window; each column requires space for 10 characters. The name of the statistic appears at the top of each column. If the Cache Manager on a machine did not respond to the most recent probe, a pair of dashes (&quot;--&quot;) appears in each column. If a value exceeds its configured threshold, it is highlighted in reverse video. If a value is too large to fit into the allotted column width, it overflows into the next row in the same column.</p> <h3>Writing to an Output File</h3>
<p>Include the <b>-output</b> argument to name the file into which the <b>afsmonitor</b> program writes all of the statistics it collects. The output file can be useful for tracking performance over long periods of time, and enables the administrator to apply post-processing techniques that reveal system trends. The AFS distribution does not include any post-processing programs.</p>
<p>The output file is in ASCII format and records the same information as the &quot;File Server&quot; and &quot;Cache Manager&quot; display screens. Each line in the file uses the following format to record the time at which the <b>afsmonitor</b> program gathered the indicated statistic from the Cache Manager (&quot;CM&quot;) or File Server (&quot;FS&quot;) running on the machine called <i>host_name</i>. If a probe failed, the error code -1 appears in the <i>statistic</i> field.</p>

<pre>   &lt;time&gt;  &lt;host_name&gt;  CM|FS   &lt;statistic&gt;
</pre>
<p>If the administrator usually reviews the output file manually, rather than using it as input to an automated analysis program or script, including the <b>-detail</b> flag formats the data in a more easily readable form.</p> <h2>EXAMPLES</h2>
<p>For examples of commands, display screens, and configuration files, see the section about the <b>afsmonitor</b> program in the <i>OpenAFS</i> <i>Administration Guide</i>.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>afsmonitor</b>(5) <b>fstrace</b>(8), <b>scout</b>(1)</p>
<p>The <i>OpenAFS Administration Guide</i> at &lt;http://docs.openafs.org/AdminGuide/&gt;.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
