---
title: "scout(1)"
name: "scout"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scout/"
description: "scout – Monitors the File Server process"
---

<p>scout – Monitors the File Server process</p> <h2>SYNOPSIS</h2>
<p>scout [initcmd] -server &lt;servers to monitor&gt;+ [-basename &lt;base server name&gt;] [-frequency &lt;poll frequency, in seconds&gt;] [-host] [-attention &lt;specify attention (highlighting) level&gt;+] [-columnwidths &lt;number of characters&gt;+] [-debug &lt;turn debugging output on to the named file&gt;] [-version] [-help]</p><p>scout [i] -s &lt;servers to monitor&gt;+ [-b &lt;base server name&gt;] [-f &lt;poll frequency, in seconds&gt;] [-ho] [-a &lt;specify attention (highlighting) level&gt;+] [-c &lt;number of characters+&gt;] [-d &lt;turn debugging output on to the named file&gt;] [-version] [-he]</p><h2>DESCRIPTION</h2>
<p>The scout command displays statistics gathered from the File Server process running on each machine specified with the <b>-server</b> argument. &quot;OUTPUT&quot; explains the meaning of the statistics and describes how they appear in the command shell, which is preferably a window managed by a window manager program.</p> <h2>CAUTIONS</h2>
<p>The <b>scout</b> program must be able to access the curses graphics package, which it uses to display statistics. Most UNIX distributions include curses as a standard utility.</p>
<p>Both dumb terminals and windowing systems that emulate terminals can display the <b>scout</b> program's statistics. The display makes use of reverse video and cursor addressing, so the display environment must support those features for it to look its best (most windowing systems do, most dumb terminals do not). Also, set the TERM environment variable to the correct terminal type, or one with characteristics similar to the actual ones. For machines running the AIX operating system, the recommended setting for TERM is &quot;vt100&quot;, as long as the terminal is similar to that. For other operating systems, the wider range of acceptable values includes &quot;xterm&quot;, &quot;xterms&quot;, &quot;vt100&quot;, &quot;vt200&quot;, and &quot;wyse85&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>initcmd</b></dt> 
<dd>Accommodates the command's use of the AFS command parser, and is optional.</dd> 
<dt><b>-server</b> &lt;<i>servers to monitor</i>&gt;+</dt> 
<dd>Specifies each file server machine running a File Server process to monitor. Provide each machine's fully qualified hostname unless the <b>-basename</b> argument is used. In that case, specify only the unique initial part of each machine name, omitting the domain name suffix (the basename) common to all the names. It is also acceptable to use the shortest abbreviated form of a host name that distinguishes it from other machines, but successful resolution depends on the availability of a name resolution service (such as the Domain Name Service or a local host table) at the time the command is issued.</dd> 
<dt><b>-basename</b> &lt;<i>base server name</i>&gt;</dt> 
<dd>Specifies the basename (domain name) suffix common to all of the file server machine names specified with the <b>-server</b> argument, and is automatically appended to them. This argument is normally the name of the cell to which the machines belong. Do not include the period that separates this suffix from the distinguishing part of each file server machine name, but do include any periods that occur within the suffix itself. For example, in the Example Corporation cell, the proper value is &quot;example.com&quot; rather than &quot;.example.com&quot;.</dd> 
<dt><b>-frequency</b> &lt;<i>poll frequency</i>&gt;</dt> 
<dd>Indicates how often to probe the File Server processes. Specify a number of seconds greater than 0 (zero). The default is 60 seconds.</dd> 
<dt><b>-host</b></dt> 
<dd>Displays the name of the machine that is running the scout program, in the banner line of the display screen.</dd> 
<dt><b>-attention</b> &lt;<i>attention level</i>&gt;+</dt> 
<dd>Defines a list of entries, each of which pairs a statistic and a threshold value. When the value of the statistic exceeds the indicated threshold value, it is highlighted (in reverse video) in the display. List the pairs in any order. The acceptable values are the following:</dd>
</dl> <dl> 
<dt>conn &lt;<i>connections</i>&gt;</dt> 
<dd>Indicates the number of open connections to client processes at which to highlight the statistic. The statistic returns to regular display when the value goes back below the threshold. There is no default threshold. <p>An example of an acceptable value is conn 300.</p> </dd> 
<dt>disk &lt;<i>blocks_free</i>&gt;</dt> 
<dd>Indicates the number of remaining free kilobyte blocks at which to highlight the statistic. The statistic returns to regular display when the value again exceeds the threshold. There is no default threshold. <p>An example of an acceptable value is disk 5000.</p> </dd> 
<dt>disk &lt;<i>percent_full</i>&gt;%</dt> 
<dd>Indicates the percentage of disk usage at which to highlight the statistic. The statistic returns to regular display when the value goes back below the threshold. The default threshold is 95%. Acceptable values are the integers in the range from 0 to 99, followed by the percent sign (&quot;%&quot;) to distinguish this type of value from the one described just previously. <p>An example is disk 90%.</p> </dd> 
<dt>fetch &lt;<i>fetch RPCs</i>&gt;</dt> 
<dd>Indicates the cumulative number of fetch RPCs from client processes at which to highlight the statistic. The statistic does not return to regular display until the File Server process restarts, at which time the value returns to zero. There is no default threshold. <p>Example of a legal value: fetch 6000000</p> </dd> 
<dt>store &lt;<i>store RPCs</i>&gt;</dt> 
<dd>Indicates the cumulative number of store RPCs from client processes at which to highlight the statistic. The statistic does not return to regular display until the File Server process restarts, at which time the value returns to zero. There is no default threshold. <p>Example of an acceptable value: store 200000</p> </dd> 
<dt>ws &lt;<i>active client machines</i>&gt;</dt> 
<dd>Indicates the number of client machines with active open connections at which to highlight the statistic. An active connection is defined as one over which the File Server and client have communicated in the last 15 minutes. The statistic returns to regular display when the value goes back below the threshold. There is no default threshold. <p>Example of an acceptable value: ws 65</p> </dd>
</dl> 
<dl> 
<dt><b>-columnwidths</b> &lt;<i>number of characters</i>&gt;+</dt> 
<dd>Specifies the number of characters to display in each column of the <b>scout</b> statistics display region. Specify one to six numbers separated by spaces to set the number of characters to be displayed in each column. The values specify the widths of the columns in the same order the columns are displayed from left to right. Use 0 as a placeholder to specify a default column width.</dd> 
<dt><b>-debug</b> &lt;<i>debugging trace file</i>&gt;</dt> 
<dd>Specifies the pathname of the file into which to write a debugging trace. Partial pathnames are interpreted relative to the current working directory.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd> 
<dt><b>-version</b></dt> 
<dd>Prints the program version and then exits. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The <b>scout</b> program can display statistics either in a dedicated window or on a plain screen if a windowing environment is not available. For best results, the window or screen needs the ability to print in reverse video.</p>
<p>The <b>scout</b> screen has three main parts: the banner line, the statistics display region and the message/probe line.</p> <h3>The Banner Line</h3>
<p>By default, the string &quot;Scout&quot; appears in the banner line at the top of the window or screen. Two optional arguments place additional information in the banner line:</p>
<ul> <li>The <b>-host</b> flag displays the name of the machine where the <b>scout</b> program is running. As mentioned previously, this is useful when running the <b>scout</b> program on several machines but displaying the results on a single machine. <p>For example, when the <b>-host</b> flag is included and the <b>scout</b> program is running on the machine &quot;client1.example.com&quot;, the banner line reads as follows:</p>  <pre>   [client1.example.com] Scout
    </pre> </li> <li>The <b>-basename</b> argument displays the indicated basename on the banner line. For example, including the argument &quot;-basename example.com&quot; argument results in the following banner line:  <pre>   Scout for example.com
    </pre> </li>
</ul> <h3>The Statistics Display Region</h3>
<p>In this region, which occupies the majority of the window, the <b>scout</b> process displays the statistics gathered for each File Server process. Each process appears on its own line.</p>
<p>The region is divided into six columns, labeled as indicated and displaying the following information:</p>
<dl> 
<dt>Conn</dt> 
<dd>The first column displays the number of RPC connections open between the File Server process and client machines. This number equals or exceeds the number in the &quot;Ws&quot; column (see the fourth entry below), because each user on the machine can have several separate connections open at once, and one client machine can handle several users.</dd> 
<dt>Fetch</dt> 
<dd>The second column displays the number of fetch-type RPCs (fetch data, fetch access list, and fetch status) that client machines have made to the File Server process since the latter started. This number is reset to zero each time the File Server process restarts.</dd> 
<dt>Store</dt> 
<dd>The third column displays the number of store-type RPCs (store data, store access list, and store status) that client machines have made to the File Server process since the latter started. This number is reset to zero each time the File Server process restarts.</dd> 
<dt>Ws</dt> 
<dd>The fourth column displays the number of client machines (&quot;Ws&quot; stands for workstations) that have communicated with the File Server process within the last 15 minutes. Such machines are termed <i>active</i>). This number is likely to be smaller than the number in the first (&quot;Conn&quot;) column because a single client machine can have several connections open to one File Server.</dd> 
<dt>server name</dt> 
<dd>The fifth, unlabeled, column displays the name of the file server machine on which the File Server process is running. Names of 12 characters or less are displayed in full; longer names are truncated and an asterisk (&quot;*&quot;) appears as the last character in the name. Using the <b>-basename</b> argument is a good way to avoid truncation, but only if all machine names end in a common string.</dd> 
<dt>Disk attn</dt> 
<dd>The sixth column displays the number of available kilobyte blocks on each AFS disk partition on the file server machine. <p>The display for each partition has the following form:</p>  <pre>   x:&lt;free_blocks&gt;
    </pre> <p>where &quot;x&quot; indicates the partition name. For example, &quot;a:8949&quot; specifies that the <i>/vicepa</i> partition has 8,949 1-KB blocks free. Available space can be displayed for up to 26 partitions. If the window is not wide enough for all partition entries to appear on a single line, the <b>scout</b> process automatically creates multiple lines, stacking the partition entries into sub-columns within the sixth column.</p> <p>The label on the &quot;Disk attn&quot; column indicates the threshold value at which entries in the column become highlighted. By default, the label is</p>  <pre>   Disk attn: &gt; 95% used
    </pre> <p>because by default the scout program highlights the entry for any partition that is over 95% full.</p> </dd>
</dl>
<p>For all columns except the fifth (file server machine name), the optional <b>-attention</b> argument sets the value at which entries in the column are highlighted to indicate that a certain value has been exceeded. Only values in the fifth and &quot;Disk attn&quot; columns ever become highlighted by default.</p>
<p>If the scout program is unable to access or otherwise obtain information about a partition, it generates a message similar to the following example:</p>

<pre>   Could not get information on server fs1.example.com partition /vicepa
</pre> <h3>The Message/Probe Line</h3>
<p>The bottom line of the scout screen indicates how many times the <b>scout</b> program has probed the File Server processes for statistics. The statistics gathered in the latest probe appear in the statistics display region. The <b>-frequency</b> argument overrides the default probe frequency of 60 seconds.</p> <h2>EXAMPLES</h2>
<p>See the chapter on monitoring tools in the <i>OpenAFS Administration</i> <i>Guide</i>, which illustrates the displays that result from different combinations of options.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>afsmonitor</b>(1), <b>fstrace</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
