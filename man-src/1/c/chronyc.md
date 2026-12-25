---

title: "chronyc(1)"
name: "chronyc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chronyc/"
description: "chronyc – command-line interface for chrony daemon"
---

<p>chronyc – command-line interface for chrony daemon</p> <h2>SYNOPSIS</h2>
<pre><code>chronyc [OPTION]... [COMMAND]...</code></pre><h2>DESCRIPTION</h2>
<p><b>chronyc</b> is a command-line interface program which can be used to monitor <b>chronyd</b>'s performance and to change various operating parameters whilst it is running.</p>
<p>If no commands are specified on the command line, <b>chronyc</b> will expect input from the user. The prompt <i>chronyc&gt;</i> will be displayed when it is being run from a terminal. If <b>chronyc</b>'s input or output are redirected from or to a file, the prompt will not be shown.</p>
<p>There are two ways <b>chronyc</b> can access <b>chronyd</b>. One is the Internet Protocol (IPv4 or IPv6) and the other is a Unix domain socket, which is accessible locally by the root or <i>chrony</i> user. By default, <b>chronyc</b> first tries to connect to the Unix domain socket. The compiled-in default path is <i>/run/chrony/chronyd.sock</i>. If that fails (e.g. because <b>chronyc</b> is running under a non-root user), it will try to connect to 127.0.0.1 and then ::1.</p>
<p>Only the following monitoring commands, which do not affect the behaviour of <b>chronyd</b>, are allowed from the network by default: <b>activity</b>, <b>manual list</b>, <b>rtcdata</b>, <b>smoothing</b>, <b>sourcename</b>, <b>sources</b>, <b>sourcestats</b>, <b>tracking</b>, <b>waitsync</b>. The set of hosts from which <b>chronyd</b> will accept these commands can be configured with the <b>cmdallow</b> directive in the <b>chronyd</b>'s configuration file or the <b>cmdallow</b> command in <b>chronyc</b>. By default, the commands are accepted only from localhost (127.0.0.1 or ::1).</p>
<p>Other monitoring commands can be enabled for network access by the <b>opencommands</b> directive. Monitoring commands with disabled network access and commands that affect the behaviour of <b>chronyd</b> are allowed only through the Unix domain socket. If they are sent over the network, <b>chronyd</b> will respond with a ‘Not authorised’ error, even if it is from localhost.</p>
<p>Having full access to <b>chronyd</b> via <b>chronyc</b> is more or less equivalent to being able to modify the <b>chronyd</b>'s configuration file and restart it.</p> <h2>OPTIONS</h2>
<p><b>-4</b></p>
<p>With this option hostnames will be resolved only to IPv4 addresses.</p>
<p><b>-6</b></p>
<p>With this option hostnames will be resolved only to IPv6 addresses.</p>
<p><b>-n</b></p>
<p>This option disables resolving of IP addresses to hostnames, e.g. to avoid slow DNS lookups. Long addresses will not be truncated to fit into the column.</p>
<p><b>-N</b></p>
<p>This option enables printing of original hostnames or IP addresses of NTP sources that were specified in the configuration file, or <b>chronyc</b> commands. Without the <b>-n</b> and <b>-N</b> option, the printed hostnames are obtained from reverse DNS lookups and can be different from the specified hostnames.</p>
<p><b>-c</b></p>
<p>This option enables printing of reports in a comma-separated values (CSV) format. Reverse DNS lookups will be disabled, time will be printed as number of seconds since the epoch, and values in seconds will not be converted to other units.</p>
<p><b>-e</b></p>
<p>With this option each <b>chronyc</b> response will end with a line containing a single dot.</p>
<p><b>-d</b></p>
<p>This option enables printing of debugging messages if <b>chronyc</b> was compiled with debugging support.</p>
<p><b>-m</b></p>
<p>Normally, all arguments on the command line are interpreted as one command. With this option multiple commands can be specified. Each argument will be interpreted as a whole command.</p>
<p><b>-h</b> <i>host</i></p>
<p>This option specifies the host to be contacted by <b>chronyc</b>. It can be specified with a hostname, IP address, or path to the local Unix domain socket. Multiple values can be specified as a comma-separated list to provide a fallback.</p><p>The default value is <i>/run/chrony/chronyd.sock,127.0.0.1,::1</i>, i.e. the host where <b>chronyc</b> is being run. First, it tries to connect to the Unix domain socket and if that fails (e.g. due to running under a non-root user), it will try to connect to 127.0.0.1 and then ::1.</p> <p><b>-p</b> <i>port</i></p>
<p>This option allows the user to specify the UDP port number which the target <b>chronyd</b> is using for its monitoring connections. This defaults to 323; there would rarely be a need to change this.</p>
<p><b>-u</b> <i>user</i></p>
<p>This option sets the name of the user to which <b>chronyc</b> will switch when it is started under the root user in order to drop its privileges. <b>chronyc</b> will not try to change its identity if the option is set to <i>root</i>, or the effective user ID of the started process is not 0. The compiled-in default value is <i>_chrony</i>.</p>
<p><b>-f</b> <i>file</i></p>
<p>This option is ignored and is provided only for compatibility.</p>
<p><b>-a</b></p>
<p>This option is ignored and is provided only for compatibility.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>With this option <b>chronyc</b> displays its version number on the terminal and exits.</p>
<p><b>--help</b></p>
<p>With this option <b>chronyc</b> displays a help message on the terminal and exits.</p> <h2>COMMANDS</h2>
<p>This section describes each of the commands available within the <b>chronyc</b> program.</p> <h3>System clock</h3>
<p><b>tracking</b></p>
<p>The <b>tracking</b> command displays parameters about the system’s clock performance. An example of the output is shown below.</p> <pre>Reference ID    : CB00710F (ntp1.example.net)
Stratum         : 3
Ref time (UTC)  : Fri Jan 27 09:49:17 2017
System time     : 0.000006523 seconds slow of NTP time
Last offset     : -0.000006747 seconds
RMS offset      : 0.000035822 seconds
Frequency       : 3.225 ppm slow
Residual freq   : -0.000 ppm
Skew            : 0.129 ppm
Root delay      : 0.013639022 seconds
Root dispersion : 0.001100737 seconds
Update interval : 64.2 seconds
Leap status     : Normal</pre> <p>The fields are explained as follows:</p>
<p><b>Reference ID</b></p>
<p>This is the reference ID and name (or IP address) of the server to which the computer is currently synchronised. For IPv4 addresses, the reference ID is equal to the address and for IPv6 addresses it is the first 32 bits of the MD5 sum of the address.</p><p>If the reference ID is <i>7F7F0101</i> and there is no name or IP address, it means the computer is not synchronised to any external source and that you have the <i>local</i> mode operating (via the <b>local</b> command in <b>chronyc</b>, or the <b>local</b> directive in the configuration file).</p>
<p>The reference ID is printed as a hexadecimal number. Note that in older versions it used to be printed in quad-dotted notation and could be confused with an IPv4 address.</p> <p><b>Stratum</b></p>
<p>The stratum indicates how many hops away from a computer with an attached reference clock we are. Such a computer is a stratum-1 computer, so the computer in the example is two hops away (i.e. <i>ntp1.example.net</i> is a stratum-2 and is synchronised from a stratum-1).</p>
<p><b>Ref time</b></p>
<p>This is the time (UTC) at which the last measurement from the reference source was processed.</p>
<p><b>System time</b></p>
<p>This is the current offset between the NTP clock and system clock. The NTP clock is a software (virtual) clock maintained by <b>chronyd</b>, which is synchronised to the configured time sources and provides time to NTP clients. The system clock is synchronised to the NTP clock. To avoid steps in the system time, which might have adverse consequences for certain applications, the system clock is normally corrected only by speeding up or slowing down (up to the rate configured by the <b>maxslewrate</b> directive). If the offset is too large, this correction will take a very long time. A step can be forced by the <b>makestep</b> command, or the <b>makestep</b> directive in the configuration file.</p><p>Note that all other offsets reported by <b>chronyc</b> and most offsets in the log files are relative to the NTP clock, not the system clock.</p> <p><b>Last offset</b></p>
<p>This is the estimated local offset on the last clock update. A positive value indicates the local time (as previously estimated true time) was ahead of the time sources.</p>
<p><b>RMS offset</b></p>
<p>This is a long-term average of the offset value.</p>
<p><b>Frequency</b></p>
<p>The ‘frequency’ is the rate by which the system’s clock would be wrong if <b>chronyd</b> was not correcting it. It is expressed in ppm (parts per million). For example, a value of 1 ppm would mean that when the system’s clock thinks it has advanced 1 second, it has actually advanced by 1.000001 seconds relative to true time.</p>
<p><b>Residual freq</b></p>
<p>This shows the ‘residual frequency’ for the currently selected reference source. This reflects any difference between what the measurements from the reference source indicate the frequency should be and the frequency currently being used.</p><p>The reason this is not always zero is that a smoothing procedure is applied to the frequency. Each time a measurement from the reference source is obtained and a new residual frequency computed, the estimated accuracy of this residual is compared with the estimated accuracy (see ‘skew’ next) of the existing frequency value. A weighted average is computed for the new frequency, with weights depending on these accuracies. If the measurements from the reference source follow a consistent trend, the residual will be driven to zero over time.</p> <p><b>Skew</b></p>
<p>This is the estimated error bound on the frequency.</p>
<p><b>Root delay</b></p>
<p>This is the total of the network path delays to the stratum-1 computer from which the computer is ultimately synchronised.</p>
<p><b>Root dispersion</b></p>
<p>This is the total dispersion accumulated through all the computers back to the stratum-1 computer from which the computer is ultimately synchronised. Dispersion is due to system clock resolution, statistical measurement variations, etc.</p><p>An absolute bound on the computer’s clock accuracy (assuming the stratum-1 computer is correct) is given by:</p>
 <pre>clock_error &lt;= |system_time_offset| + root_dispersion + (0.5 * root_delay)</pre> <p><b>Update interval</b></p>
<p>This is the interval between the last two clock updates.</p>
<p><b>Leap status</b></p>
<p>This is the leap status, which can be <i>Normal</i>, <i>Insert second</i>, <i>Delete</i> <i>second</i> or <i>Not synchronised</i>.</p> <p><b>makestep</b>, <b>makestep</b> <i>threshold</i> <i>limit</i></p>
<p>Normally <b>chronyd</b> will cause the system to gradually correct any time offset, by slowing down or speeding up the clock as required. In certain situations, the system clock might be so far adrift that this slewing process would take a very long time to correct the system clock.</p><p>The <b>makestep</b> command can be used in this situation. There are two forms of the command. The first form has no parameters. It tells <b>chronyd</b> to cancel any remaining correction that was being slewed and jump the system clock by the equivalent amount, making it correct immediately.</p>
<p>The second form configures the automatic stepping, similarly to the <b>makestep</b> directive. It has two parameters, stepping threshold (in seconds) and number of future clock updates for which the threshold will be active. This can be used with the <b>burst</b> command to quickly make a new measurement and correct the clock by stepping if needed, without waiting for <b>chronyd</b> to complete the measurement and update the clock.</p>
 <pre>makestep 0.1 1
burst 1/2</pre> <p>BE WARNED: Certain software will be seriously affected by such jumps in the system time. (That is the reason why <b>chronyd</b> uses slewing normally.)</p> <p><b>maxupdateskew</b> <i>skew-in-ppm</i></p>
<p>This command has the same effect as the <b>maxupdateskew</b> directive in the configuration file.</p>
<p><b>waitsync</b> [<i>max-tries</i> [<i>max-correction</i> [<i>max-skew</i> [<i>interval</i>]]]]</p>
<p>The <b>waitsync</b> command waits for <b>chronyd</b> to synchronise.</p><p>Up to four optional arguments can be specified. The first is the maximum number of tries before giving up and returning a non-zero error code. When 0 is specified, or there are no arguments, the number of tries will not be limited.</p>
<p>The second and third arguments are the maximum allowed remaining correction of the system clock and the maximum allowed skew (in ppm) as reported by the <b>tracking</b> command in the <b>System time</b> and <b>Skew</b> fields. If not specified or zero, the value will not be checked.</p>
<p>The fourth argument is the interval specified in seconds in which the check is repeated. The interval is 10 seconds by default.</p>
<p>An example is:</p>
 <pre>waitsync 60 0.01</pre> <p>which will wait up to about 10 minutes (60 times 10 seconds) for <b>chronyd</b> to synchronise to a source and the remaining correction to be less than 10 milliseconds.</p> <h3>Time sources</h3>
<p><b>sources</b> [<b>-a</b>] [<b>-v</b>]</p>
<p>This command displays information about the current time sources that <b>chronyd</b> is accessing.</p><p>If the <b>-a</b> option is specified, all sources are displayed, including those that do not have a known address yet. Such sources have an identifier in the format <i>ID#XXXXXXXXXX</i>, which can be used in other commands expecting a source address.</p>
<p>The <b>-v</b> option enables a verbose output. In this case, extra caption lines are shown as a reminder of the meanings of the columns.</p>
 <pre>MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
#* GPS0                          0   4   377    11   -479ns[ -621ns] +/-  134ns
^? ntp1.example.net              2   6   377    23   -923us[ -924us] +/-   43ms
^+ ntp2.example.net              1   6   377    21  -2629us[-2619us] +/-   86ms</pre> <p>The columns are as follows:</p>
<p><b>M</b></p>
<p>This indicates the mode of the source. <i>^</i> means a server, <i>=</i> means a peer and <i>#</i> indicates a locally connected reference clock.</p>
<p><b>S</b></p>
<p>This column indicates the selection state of the source.</p>
<p>•<i>*</i> indicates the best source which is currently selected for synchronisation.</p>

<p>•<i>+</i> indicates other sources selected for synchronisation, which are combined with the best source.</p>

<p>•<i>-</i> indicates a source which is considered to be selectable for synchronisation, but not currently selected.</p>

<p>•<i>x</i> indicates a source which <b>chronyd</b> thinks is a falseticker (i.e. its time is inconsistent with a majority of other sources, or sources specified with the <b>trust</b> option).</p>

<p>•<i>~</i> indicates a source whose time appears to have too much variability.</p>

<p>•<i>?</i> indicates a source which is not considered to be selectable for synchronisation for other reasons (e.g. unreachable, not synchronised, or does not have enough measurements).</p> 

<p>The <b>selectdata</b> command can be used to get more details about the selection state.</p>
<p><b>Name/IP address</b></p>
<p>This shows the name or the IP address of the source, or reference ID for reference clocks.</p>
<p><b>Stratum</b></p>
<p>This shows the stratum of the source, as reported in its most recently received sample. Stratum 1 indicates a computer with a locally attached reference clock. A computer that is synchronised to a stratum 1 computer is at stratum 2. A computer that is synchronised to a stratum 2 computer is at stratum 3, and so on.</p>
<p><b>Poll</b></p>
<p>This shows the rate at which the source is being polled, as a base-2 logarithm of the interval in seconds. Thus, a value of 6 would indicate that a measurement is being made every 64 seconds. <b>chronyd</b> automatically varies the polling rate in response to prevailing conditions.</p>
<p><b>Reach</b></p>
<p>This shows the source’s reachability register printed as an octal number. The register has 8 bits. It is shifted to left by one bit with each poll and it is updated by 1 when a valid NTP response, or just a sample in case of a reference clock, is received from the source. A value of 377 indicates that a valid response or sample was received for all of the last 8 polls. Note that samples can be dropped if they are not considered good enough for synchronisation, but the reachability register will still have 1s for their polls.</p>
<p><b>LastRx</b></p>
<p>This column shows how long ago the last good sample (which is shown in the next column) was received from the source. Measurements that failed some tests are ignored. This is normally in seconds. The letters <i>m</i>, <i>h</i>, <i>d</i> or <i>y</i> indicate minutes, hours, days, or years.</p>
<p><b>Last sample</b></p>
<p>This column shows the offset between the local clock and the source at the last measurement. The number in the square brackets shows the actual measured offset. This can be suffixed by <i>ns</i> (indicating nanoseconds), <i>us</i> (indicating microseconds), <i>ms</i> (indicating milliseconds), or <i>s</i> (indicating seconds). The number to the left of the square brackets shows the original measurement, adjusted to allow for any slews applied to the local clock since. Positive offsets indicate that the local clock is ahead of the source. The number following the <i>+/-</i> indicator shows the margin of error in the measurement (NTP root distance).</p> <p><b>sourcestats</b> [<b>-a</b>] [<b>-v</b>]</p>
<p>The <b>sourcestats</b> command displays information about the drift rate and offset estimation process for each of the sources currently being examined by <b>chronyd</b>.</p><p>If the <b>-a</b> option is specified, all sources are displayed, including those that do not have a known address yet. Such sources have an identifier in the format <i>ID#XXXXXXXXXX</i>, which can be used in other commands expecting a source address.</p>
<p>The <b>-v</b> option enables a verbose output. In this case, extra caption lines are shown as a reminder of the meanings of the columns.</p>
<p>An example report is:</p>
 <pre>Name/IP Address            NP  NR  Span  Frequency  Freq Skew  Offset  Std Dev
===============================================================================
ntp1.example.net           11   5   46m     -0.001      0.045      1us    25us</pre> <p>The columns are as follows:</p>
<p><b>Name/IP Address</b></p>
<p>This is the name or IP address of the NTP server (or peer) or reference ID of the reference clock to which the rest of the line relates.</p>
<p><b>NP</b></p>
<p>This is the number of sample points currently being retained for the server. The drift rate and current offset are estimated by performing a linear regression through these points.</p>
<p><b>NR</b></p>
<p>This is the number of runs of residuals having the same sign following the last regression. If this number starts to become too small relative to the number of samples, it indicates that a straight line is no longer a good fit to the data. If the number of runs is too low, <b>chronyd</b> discards older samples and re-runs the regression until the number of runs becomes acceptable.</p>
<p><b>Span</b></p>
<p>This is the interval between the oldest and newest samples. If no unit is shown the value is in seconds. In the example, the interval is 46 minutes.</p>
<p><b>Frequency</b></p>
<p>This is the estimated residual frequency for the server, in parts per million. In this case, the computer’s clock is estimated to be running 1 part in 10^9 slow relative to the server.</p>
<p><b>Freq Skew</b></p>
<p>This is the estimated error bounds on <b>Freq</b> (again in parts per million).</p>
<p><b>Offset</b></p>
<p>This is the estimated offset of the source.</p>
<p><b>Std Dev</b></p>
<p>This is the estimated sample standard deviation.</p> <p><b>selectdata</b> [<b>-a</b>] [<b>-v</b>]</p>
<p>The <b>selectdata</b> command displays information specific to the selection of time sources. If the <b>-a</b> option is specified, all sources are displayed, including those that do not have a known address yet. With the <b>-v</b> option, extra caption lines are shown as a reminder of the meanings of the columns.</p><p>An example of the output is shown below.</p>
 <pre>S Name/IP Address        Auth COpts EOpts Last Score     Interval  Leap
=======================================================================
D ntp1.example.net          Y ----- --TR-    4   1.0   -61ms   +62ms  N
* ntp2.example.net          N ----- -----    0   1.0 -6846us +7305us  N
+ ntp3.example.net          N ----- -----   10   1.0 -7381us +7355us  N</pre> <p>The columns are as follows:</p>
<p><b>S</b></p>
<p>This column indicates the state of the source after the last source selection. It is similar to the state reported by the <b>sources</b> command, but more states are reported.</p>

<p>The following states indicate the source is not considered selectable for synchronisation:</p>
<p>•<i>N</i> - has the <b>noselect</b> option.</p>

<p>•<i>M</i> - does not have enough measurements.</p>

<p>•<i>s</i> - is not synchronised.</p>

<p>•<i>d</i> - has a root distance larger than the maximum distance (configured by the <b>maxdistance</b> directive).</p>

<p>•<i>~</i> - has a jitter larger than the maximum jitter (configured by the <b>maxjitter</b> directive).</p>

<p>•<i>w</i> - waits for other sources to get out of the <i>M</i> state.</p>

<p>•<i>S</i> - has only measurements older than reachable sources, or is unreachable for too many polls (configured by the <b>maxunreach</b> option).</p>

<p>•<i>O</i> - has a stratum equal or larger than the orphan stratum (configured by the <b>local</b> directive).</p>

<p>•<i>T</i> - does not fully agree with sources that have the <b>trust</b> option.</p>

<p>•<i>x</i> - does not agree with other sources (falseticker).</p> 

<p>The following states indicate the source is considered selectable, but it is not currently used for synchronisation:</p>
<p>•<i>W</i> - waits for other sources to be selectable (required by the <b>minsources</b> directive, or the <b>require</b> option of another source).</p>

<p>•<i>P</i> - another selectable source is preferred due to the <b>prefer</b> option.</p>

<p>•<i>U</i> - waits for a new measurement (after selecting a different best source).</p>

<p>•<i>D</i> - has, or recently had, a root distance which is too large to be combined with other sources (configured by the <b>combinelimit</b> directive).</p> 

<p>The following states indicate the source is used for synchronisation of the local clock:</p>
<p>•<i>+</i> - combined with the best source.</p>

<p>•<i>*</i> - selected as the best source to update the reference data (e.g. root delay, root dispersion).</p> <p><b>Name/IP address</b></p>
<p>This column shows the name or IP address of the source if it is an NTP server, or the reference ID if it is a reference clock.</p>
<p><b>Auth</b></p>
<p>This column indicates whether an authentication mechanism is enabled for the source. <i>Y</i> means yes and <i>N</i> means no.</p>
<p><b>COpts</b></p>
<p>This column displays the configured selection options of the source.</p>
<p>•<i>N</i> indicates the <b>noselect</b> option.</p>

<p>•<i>P</i> indicates the <b>prefer</b> option.</p>

<p>•<i>T</i> indicates the <b>trust</b> option.</p>

<p>•<i>R</i> indicates the <b>require</b> option.</p> <p><b>EOpts</b></p>
<p>This column displays the current effective selection options of the source, which can be different from the configured options due to the authentication selection mode (configured by the <b>authselectmode</b> directive). The symbols are the same as in the <b>COpts</b> column.</p>
<p><b>Last</b></p>
<p>This column displays how long ago was the last measurement of the source made when the selection was performed.</p>
<p><b>Score</b></p>
<p>This column displays the current score against the source in the <i>*</i> state. The scoring system avoids frequent reselection when multiple sources have a similar root distance. A value larger than 1 indicates this source was better than the <i>*</i> source in recent selections. If the score reaches 10, the best source will be reselected and the scores will be reset to 1.</p>
<p><b>Interval</b></p>
<p>This column displays the lower and upper endpoint of the interval which was expected to contain the true offset of the local clock considering the root distance at the time of the selection.</p>
<p><b>Leap</b></p>
<p>This column displays the current leap status of the source.</p>
<p>•<i>N</i> indicates the normal status (no leap second).</p>

<p>•<i>+</i> indicates that a leap second will be inserted at the end of the month.</p>

<p>•<i>-</i> indicates that a leap second will be deleted at the end of the month.</p>

<p>•<i>?</i> indicates the unknown status (i.e. no valid measurement was made).</p> <p><b>selectopts</b> <i>address|refid</i> [<i>+|-option</i>]...</p>
<p>The <b>selectopts</b> command modifies the configured selection options of an NTP source specified by IP address (or the <i>ID#XXXXXXXXXX</i> identifier used for unknown addresses), or a reference clock specified by reference ID as a string.</p><p>The selection options can be added with the <b>+</b> symbol or removed with the <b>-</b> symbol. The <b>selectdata</b> command can be used to verify the configuration. The modified options will be applied in the next source selection, e.g. when a new measurement is made, or the <b>reselect</b> command is executed.</p>
<p>An example of using this command is shown below.</p>
 <pre>selectopts 1.2.3.4 -noselect +prefer
selectopts GPS +trust</pre> <p><b>reselect</b></p>
<p>To avoid excessive switching between sources, <b>chronyd</b> can stay synchronised to a source even when it is not currently the best one among the available sources.</p><p>The <b>reselect</b> command can be used to force <b>chronyd</b> to reselect the best synchronisation source.</p> <p><b>reselectdist</b> <i>distance</i></p>
<p>The <b>reselectdist</b> command sets the reselection distance. It is equivalent to the <b>reselectdist</b> directive in the configuration file.</p>
<p><b>offset</b> <i>address|refid</i> <i>offset</i></p>
<p>The <b>offset</b> command modifies the offset correction of an NTP source specified by IP address (or the <i>ID#XXXXXXXXXX</i> identifier used for unknown addresses), or a reference clock specified by reference ID as a string. It is equivalent to the <b>offset</b> option in the <b>server</b> or <b>refclock</b> directive respectively.</p> <h3>NTP sources</h3>
<p><b>activity</b></p>
<p>This command reports the number of servers and peers that are online and offline. If the <b>auto_offline</b> option is used in specifying some of the servers or peers, the <b>activity</b> command can be useful for detecting when all of them have entered the offline state after the network link has been disconnected.</p><p>The report shows the number of servers and peers in 5 states:</p>
<p><b>online</b></p>
<p>the server or peer is currently online (i.e. assumed by <b>chronyd</b> to be reachable)</p>
<p><b>offline</b></p>
<p>the server or peer is currently offline (i.e. assumed by <b>chronyd</b> to be unreachable, and no measurements from it will be attempted.)</p>
<p><b>burst_online</b></p>
<p>a burst command has been initiated for the server or peer and is being performed; after the burst is complete, the server or peer will be returned to the online state.</p>
<p><b>burst_offline</b></p>
<p>a burst command has been initiated for the server or peer and is being performed; after the burst is complete, the server or peer will be returned to the offline state.</p>
<p><b>unresolved</b></p>
<p>the name of the server or peer was not resolved to an address yet; this source is not visible in the <b>sources</b> and <b>sourcestats</b> reports.</p> <p><b>authdata</b> [<b>-a</b>]</p>
<p>The <b>authdata</b> command displays information specific to authentication of NTP sources. If the <b>-a</b> option is specified, all sources are displayed, including those that do not have a known address yet. An example of the output is shown below.</p> <pre>Name/IP address             Mode KeyID Type KLen Last Atmp  NAK Cook CLen
=========================================================================
ntp1.example.net             NTS     1   15  256 135m    0    0    8  100
ntp2.example.net              SK    30   13  128    -    0    0    0    0
ntp3.example.net               -     0    0    0    -    0    0    0    0</pre> <p>The columns are as follows:</p>
<p><b>Name/IP address</b></p>
<p>This column shows the name or the IP address of the source.</p>
<p><b>Mode</b></p>
<p>This column shows which mechanism authenticates NTP packets received from the source. <i>NTS</i> means Network Time Security, <i>SK</i> means a symmetric key, and <i>-</i> means authentication is disabled.</p>
<p><b>KeyID</b></p>
<p>This column shows an identifier of the key used for authentication. With a symmetric key, it is the ID from the key file. With NTS, it is a number starting at zero and incremented by one with each successful key establishment using the NTS-KE protocol, i.e. it shows how many times the key establishment was performed with this source.</p>
<p><b>Type</b></p>
<p>This columns shows an identifier of the algorithm used for authentication. With a symmetric key, it is the hash function or cipher specified in the key file. With NTS, it is an authenticated encryption with associated data (AEAD) algorithm, which is negotiated in the NTS-KE protocol. The following values can be reported:</p>
<p>•1: MD5</p>

<p>•2: SHA1</p>

<p>•3: SHA256</p>

<p>•4: SHA384</p>

<p>•5: SHA512</p>

<p>•6: SHA3-224</p>

<p>•7: SHA3-256</p>

<p>•8: SHA3-384</p>

<p>•9: SHA3-512</p>

<p>•10: TIGER</p>

<p>•11: WHIRLPOOL</p>

<p>•13: AES128</p>

<p>•14: AES256</p>

<p>•15: AEAD-AES-SIV-CMAC-256</p>

<p>•30: AEAD-AES-128-GCM-SIV</p> <p><b>KLen</b></p>
<p>This column shows the length of the key in bits.</p>
<p><b>Last</b></p>
<p>This column shows how long ago the last successful key establishment was performed. It is in seconds, or letters <i>m</i>, <i>h</i>, <i>d</i> or <i>y</i> indicate minutes, hours, days, or years.</p>
<p><b>Atmp</b></p>
<p>This column shows the number of attempts to perform the key establishment since the last successful key establishment. A number larger than 1 indicates a problem with the network or server.</p>
<p><b>NAK</b></p>
<p>This column shows whether an NTS NAK was received since the last request. A NAK indicates that authentication failed on the server side due to <b>chronyd</b> using a cookie which is no longer valid and that it needs to perform the key establishment again in order to get new cookies.</p>
<p><b>Cook</b></p>
<p>This column shows the number of NTS cookies that <b>chronyd</b> currently has. If the key establishment was successful, a number smaller than 8 indicates a problem with the network or server.</p>
<p><b>CLen</b></p>
<p>This column shows the length in bytes of the NTS cookie which will be used in the next request.</p> <p><b>ntpdata</b> [<i>address</i>]</p>
<p>The <b>ntpdata</b> command displays the last valid measurement and other NTP-specific information about the specified NTP source, or all NTP sources (with a known address) if no address was specified. An example of the output is shown below.</p> <pre>Remote address  : 203.0.113.15 (CB00710F)
Remote port     : 123
Local address   : 203.0.113.74 (CB00714A)
Leap status     : Normal
Version         : 4
Mode            : Server
Stratum         : 1
Poll interval   : 10 (1024 seconds)
Precision       : -24 (0.000000060 seconds)
Root delay      : 0.000015 seconds
Root dispersion : 0.000015 seconds
Reference ID    : 47505300 (GPS)
Reference time  : Fri Nov 25 15:22:12 2016
Offset          : -0.000060878 seconds
Peer delay      : 0.000175634 seconds
Peer dispersion : 0.000000681 seconds
Response time   : 0.000053050 seconds
Jitter asymmetry: +0.00
NTP tests       : 111 111 1111
Interleaved     : No
Authenticated   : No
TX timestamping : Kernel
RX timestamping : Kernel
Total TX        : 24
Total RX        : 24
Total valid RX  : 24
Total good RX   : 22
Total kernel TX : 24
Total kernel RX : 24
Total HW TX     : 0
Total HW RX     : 0</pre> <p>The fields are explained as follows:</p>
<p><b>Remote address</b></p>
<p>The IP address of the NTP server or peer, and the corresponding reference ID.</p>
<p><b>Remote port</b></p>
<p>The UDP port number to which the request was sent. The standard NTP port is 123.</p>
<p><b>Local address</b></p>
<p>The local IP address which received the response, and the corresponding reference ID.</p>
<p><b>Leap status</b>, <b>Version</b>, <b>Mode</b>, <b>Stratum</b>, <b>Poll interval</b>, <b>Precision</b>, <b>Root delay</b>, <b>Root dispersion</b>, <b>Reference ID</b>, <b>Reference time</b></p>
<p>The NTP values from the last valid response.</p>
<p><b>Offset</b>, <b>Peer delay</b>, <b>Peer dispersion</b></p>
<p>The measured values.</p>
<p><b>Response time</b></p>
<p>The time the server or peer spent in processing of the request and waiting before sending the response.</p>
<p><b>Jitter asymmetry</b></p>
<p>The estimated asymmetry of network jitter on the path to the source. The asymmetry can be between -0.5 and 0.5. A negative value means the delay of packets sent to the source is more variable than the delay of packets sent from the source back.</p>
<p><b>NTP tests</b></p>
<p>Results of RFC 5905 tests 1 through 3, 5 through 7, and tests for maximum delay, delay ratio, delay dev ratio (or delay quantile), and synchronisation loop.</p>
<p><b>Interleaved</b></p>
<p>This shows if the response was in the interleaved mode.</p>
<p><b>Authenticated</b></p>
<p>This shows if the response was authenticated.</p>
<p><b>TX timestamping</b></p>
<p>The source of the local transmit timestamp. Valid values are <i>Daemon</i>, <i>Kernel</i>, and <i>Hardware</i>.</p>
<p><b>RX timestamping</b></p>
<p>The source of the local receive timestamp.</p>
<p><b>Total TX</b></p>
<p>The number of packets sent to the source.</p>
<p><b>Total RX</b></p>
<p>The number of all packets received from the source.</p>
<p><b>Total valid RX</b></p>
<p>The number of packets which passed the first two groups of NTP tests.</p>
<p><b>Total good RX</b></p>
<p>The number of packets which passed all three groups of NTP tests, i.e. the NTP measurement was accepted.</p>
<p><b>Total kernel TX</b></p>
<p>The number of packets sent to the source for which a timestamp was captured by the kernel.</p>
<p><b>Total kernel RX</b></p>
<p>The number of packets received from the source for which a timestamp was captured by the kernel.</p>
<p><b>Total HW TX</b></p>
<p>The number of packets sent to the source for which a timestamp was captured by the NIC.</p>
<p><b>Total HW RX</b></p>
<p>The number of packets received from the source for which a timestamp was captured by the NIC.</p> <p><b>add peer</b> <i>name</i> [<i>option</i>]...</p>
<p>The <b>add peer</b> command allows a new NTP peer to be added whilst <b>chronyd</b> is running.</p><p>Following the words <b>add peer</b>, the syntax of the following parameters and options is identical to that for the <b>peer</b> directive in the configuration file.</p>
<p>An example of using this command is shown below.</p>
 <pre>add peer ntp1.example.net minpoll 6 maxpoll 10 key 25</pre> <p><b>add pool</b> <i>name</i> [<i>option</i>]...</p>
<p>The <b>add pool</b> command allows a pool of NTP servers to be added whilst <b>chronyd</b> is running.</p><p>Following the words <b>add pool</b>, the syntax of the following parameters and options is identical to that for the <b>pool</b> directive in the configuration file.</p>
<p>An example of using this command is shown below:</p>
 <pre>add pool ntp1.example.net maxsources 3 iburst</pre> <p><b>add server</b> <i>name</i> [<i>option</i>]...</p>
<p>The <b>add server</b> command allows a new NTP server to be added whilst <b>chronyd</b> is running.</p><p>Following the words <b>add server</b>, the syntax of the following parameters and options is identical to that for the <b>server</b> directive in the configuration file.</p>
<p>An example of using this command is shown below:</p>
 <pre>add server ntp1.example.net minpoll 6 maxpoll 10 key 25</pre> <p><b>delete</b> <i>address</i></p>
<p>The <b>delete</b> command allows an NTP server or peer to be removed from the current set of sources.</p>
<p><b>burst</b> <i>good</i>/<i>max</i> [<i>mask</i>/<i>masked-address</i>], <b>burst</b> <i>good</i>/<i>max</i> [<i>masked-address</i>/<i>masked-bits</i>], <b>burst</b> <i>good</i>/<i>max</i> [<i>address</i>]</p>
<p>The <b>burst</b> command tells <b>chronyd</b> to make a set of measurements to each of its NTP sources over a short duration (rather than the usual periodic measurements that it makes). After such a burst, <b>chronyd</b> will revert to the previous state for each source. This might be either online, if the source was being periodically measured in the normal way, or offline, if the source had been indicated as being offline. (A source can be switched between the online and offline states with the <b>online</b> and <b>offline</b> commands.)</p><p>The <i>mask</i> and <i>masked-address</i> arguments are optional, in which case <b>chronyd</b> will initiate a burst for all of its currently defined sources.</p>
<p>The arguments have the following meaning and format:</p>
<p><i>good</i></p>
<p>This defines the number of good measurements that <b>chronyd</b> will want to obtain from each source. A measurement is good if it passes certain tests, for example, the round trip time to the source must be acceptable. (This allows <b>chronyd</b> to reject measurements that are likely to be bogus.)</p>
<p><i>max</i></p>
<p>This defines the maximum number of measurements that <b>chronyd</b> will attempt to make, even if the required number of good measurements has not been obtained.</p>
<p><i>mask</i></p>
<p>This is an IP address with which the IP address of each of <b>chronyd</b>'s sources is to be masked.</p>
<p><i>masked-address</i></p>
<p>This is an IP address. If the masked IP address of a source matches this value then the burst command is applied to that source.</p>
<p><i>masked-bits</i></p>
<p>This can be used with <i>masked-address</i> for CIDR notation, which is a shorter alternative to the form with mask.</p>
<p><i>address</i></p>
<p>This is an IP address or a hostname. The burst command is applied only to that source.</p> 
 <p>If no <i>mask</i> or <i>masked-address</i> arguments are provided, every source will be matched.</p>
<p>An example of the two-argument form of the command is:</p>
 <pre>burst 2/10</pre> <p>This will cause <b>chronyd</b> to attempt to get two good measurements from each source, stopping after two have been obtained, but in no event will it try more than ten probes to the source.</p>
<p>Examples of the four-argument form of the command are:</p>
 <pre>burst 2/10 255.255.0.0/1.2.0.0
burst 2/10 2001:db8:789a::/48</pre> <p>In the first case, the two out of ten sampling will only be applied to sources whose IPv4 addresses are of the form <i>1.2.x.y</i>, where <i>x</i> and <i>y</i> are arbitrary. In the second case, the sampling will be applied to sources whose IPv6 addresses have first 48 bits equal to <i>2001:db8:789a</i>.</p>
<p>Example of the three-argument form of the command is:</p>
 <pre>burst 2/10 ntp1.example.net</pre> <p><b>maxdelay</b> <i>address</i> <i>delay</i></p>
<p>This allows the <b>maxdelay</b> option for one of the sources to be modified, in the same way as specifying the <b>maxdelay</b> option for the <b>server</b> directive in the configuration file.</p>
<p><b>maxdelaydevratio</b> <i>address</i> <i>ratio</i></p>
<p>This allows the <b>maxdelaydevratio</b> option for one of the sources to be modified, in the same way as specifying the <b>maxdelaydevratio</b> option for the <b>server</b> directive in the configuration file.</p>
<p><b>maxdelayratio</b> <i>address</i> <i>ratio</i></p>
<p>This allows the <b>maxdelayratio</b> option for one of the sources to be modified, in the same way as specifying the <b>maxdelayratio</b> option for the <b>server</b> directive in the configuration file.</p>
<p><b>maxpoll</b> <i>address</i> <i>maxpoll</i></p>
<p>The <b>maxpoll</b> command is used to modify the maximum polling interval for one of the current set of sources. It is equivalent to the <b>maxpoll</b> option in the <b>server</b> directive in the configuration file.</p><p>Note that the new maximum polling interval only takes effect after the next measurement has been made.</p> <p><b>minpoll</b> <i>address</i> <i>minpoll</i></p>
<p>The <b>minpoll</b> command is used to modify the minimum polling interval for one of the current set of sources. It is equivalent to the <b>minpoll</b> option in the <b>server</b> directive in the configuration file.</p><p>Note that the new minimum polling interval only takes effect after the next measurement has been made.</p> <p><b>minstratum</b> <i>address</i> <i>minstratum</i></p>
<p>The <b>minstratum</b> command is used to modify the minimum stratum for one of the current set of sources. It is equivalent to the <b>minstratum</b> option in the <b>server</b> directive in the configuration file.</p>
<p><b>offline</b> [<i>address</i>], <b>offline</b> [<i>masked-address</i>/<i>masked-bits</i>], <b>offline</b> [<i>mask</i>/<i>masked-address</i>]</p>
<p>The <b>offline</b> command is used to warn <b>chronyd</b> that the network connection to a particular host or hosts is about to be lost, e.g. on computers with intermittent connection to their time sources.</p><p>Another case where <b>offline</b> could be used is where a computer serves time to a local group of computers, and has a permanent connection to true time servers outside the organisation. However, the external connection is heavily loaded at certain times of the day and the measurements obtained are less reliable at those times. In this case, it is probably most useful to determine the gain or loss rate during the quiet periods and let the whole network coast through the loaded periods. The <b>offline</b> and <b>online</b> commands can be used to achieve this.</p>
<p>There are four forms of the <b>offline</b> command. The first form is a wildcard, meaning all sources (including sources that do not have a known address yet). The second form allows an IP address mask and a masked address to be specified. The third form uses CIDR notation. The fourth form uses an IP address or a hostname. These forms are illustrated below.</p>
 <pre>offline
offline 255.255.255.0/1.2.3.0
offline 2001:db8:789a::/48
offline ntp1.example.net</pre> <p>The second form means that the <b>offline</b> command is to be applied to any source whose IPv4 address is in the <i>1.2.3</i> subnet. (The host’s address is logically and-ed with the mask, and if the result matches the <i>masked-address</i> the host is processed.) The third form means that the command is to be applied to all sources whose IPv6 addresses have their first 48 bits equal to <i>2001:db8:789a</i>. The fourth form means that the command is to be applied only to that one source.</p>
<p>The wildcard form of the address is equivalent to:</p>
 <pre>offline 0.0.0.0/0.0.0.0
offline ::/0</pre> <p><b>online</b> [<i>address</i>], <b>online</b> [<i>masked-address</i>/<i>masked-bits</i>], <b>online</b> [<i>mask</i>/<i>masked-address</i>]</p>
<p>The <b>online</b> command is opposite in function to the <b>offline</b> command. It is used to advise <b>chronyd</b> that network connectivity to a particular source or sources has been restored.</p><p>The syntax is identical to that of the <b>offline</b> command.</p> <p><b>onoffline</b></p>
<p>The <b>onoffline</b> command tells <b>chronyd</b> to switch all sources that have a known address to the online or offline status according to the current network configuration. A source is considered online if it is possible to send requests to it, i.e. a network route to the source is present.</p>
<p><b>polltarget</b> <i>address</i> <i>polltarget</i></p>
<p>The <b>polltarget</b> command is used to modify the poll target for one of the current set of sources. It is equivalent to the <b>polltarget</b> option in the <b>server</b> directive in the configuration file.</p>
<p><b>refresh</b></p>
<p>The <b>refresh</b> command can be used to force <b>chronyd</b> to resolve the names of configured NTP sources to IP addresses again and replace any addresses missing in the list of resolved addresses.</p><p>Sources that stop responding are replaced with newly resolved addresses automatically after 8 polling intervals. This command can be used to replace them immediately, e.g. after suspending and resuming the machine in a different network.</p>
<p>Note that with pools which have more than 16 addresses, or not all IPv4 or IPv6 addresses are included in a single DNS response (e.g. pool.ntp.org), this command might replace the addresses even if they are still in the pool.</p> <p><b>reload</b> <b>sources</b></p>
<p>The <b>reload sources</b> command causes <b>chronyd</b> to re-read all <i>*.sources</i> files from the directories specified by the <b>sourcedir</b> directive.</p><p>Note that modified sources (e.g. specified with a new option) are not modified in memory. They are removed and added again, which causes them to lose old measurements and reset the selection state.</p> <p><b>sourcename</b> <i>address</i></p>
<p>The <b>sourcename</b> command prints the original hostname or address that was specified for an NTP source in the configuration file, or the <b>add</b> command. This command is an alternative to the <b>-N</b> option, which can be useful in scripts.</p><p>Note that different NTP sources can share the same name, e.g. servers from a pool.</p> <h3>Manual time input</h3>
<p><b>manual</b> <b>on</b>, <b>manual</b> <b>off</b>, <b>manual</b> <b>delete</b> <i>index</i>, <b>manual</b> <b>list</b>, <b>manual</b> <b>reset</b></p>
<p>The manual command enables and disables use of the <b>settime</b> command, and is used to modify the behaviour of the manual clock driver.</p><p>The <b>on</b> form of the command enables use of the <b>settime</b> command.</p>
<p>The <b>off</b> form of the command disables use of the <b>settime</b> command.</p>
<p>The <b>list</b> form of the command lists all the samples currently stored in <b>chronyd</b>. The output is illustrated below.</p>
 <pre>210 n_samples = 1
#    Date  Time(UTC)    Slewed   Original   Residual
====================================================
 0 27Jan99 22:09:20       0.00       0.97       0.00</pre> <p>The columns are as as follows:</p>

<p>1.The sample index (used for the <b>manual delete</b> command).</p>

<p>2.The date and time of the sample.</p>

<p>3.The system clock error when the timestamp was entered, adjusted to allow for changes made to the system clock since.</p>

<p>4.The system clock error when the timestamp was entered, as it originally was (without allowing for changes to the system clock since).</p>

<p>5.The regression residual at this point, in seconds. This allows ‘outliers’ to be easily spotted, so that they can be deleted using the <b>manual delete</b> command.</p> 
 <p>The <b>delete</b> form of the command deletes a single sample. The parameter is the index of the sample, as shown in the first column of the output from <b>manual</b> <b>list</b>. Following deletion of the data point, the current error and drift rate are re-estimated from the remaining data points and the system clock trimmed if necessary. This option is intended to allow ‘outliers’ to be discarded, i.e. samples where the administrator realises they have entered a very poor timestamp.</p>
<p>The <b>reset</b> form of the command deletes all samples at once. The system clock is left running as it was before the command was entered.</p> <p><b>settime</b> <i>time</i></p>
<p>The <b>settime</b> command allows the current time to be entered manually, if this option has been configured into <b>chronyd</b>. (It can be configured either with the <b>manual</b> directive in the configuration file, or with the <b>manual</b> command of <b>chronyc</b>.)</p><p>It should be noted that the computer’s sense of time will only be as accurate as the reference you use for providing this input (e.g. your watch), as well as how well you can time the press of the return key.</p>
<p>Providing your computer’s time zone is set up properly, you will be able to enter a local time (rather than UTC).</p>
<p>The response to a successful <b>settime</b> command indicates the amount that the computer’s clock was wrong. It should be apparent from this if you have entered the time wrongly, e.g. with the wrong time zone.</p>
<p>The rate of drift of the system clock is estimated by a regression process using the entered measurement and all previous measurements entered during the present run of <b>chronyd</b>. However, the entered measurement is used for adjusting the current clock offset (rather than the estimated intercept from the regression, which is ignored). Contrast what happens with the <b>manual delete</b> command, where the intercept is used to set the current offset (since there is no measurement that has just been entered in that case).</p>
<p>The time is parsed by the public domain <i>getdate</i> algorithm. Consequently, you can only specify time to the nearest second.</p>
<p>Examples of inputs that are valid are shown below:</p>
 <pre>settime 16:30
settime 16:30:05
settime Nov 21, 2015 16:30:05</pre> <p>For a full description of getdate, see the getdate documentation (bundled, for example, with the source for GNU tar).</p> <h3>NTP access</h3>
<p><b>accheck</b> <i>address</i></p>
<p>This command allows you to check whether client NTP access is allowed from a particular host.</p><p>Examples of use, showing a named host and a numeric IP address, are as follows:</p>
 <pre>accheck ntp1.example.net
accheck 1.2.3.4
accheck 2001:db8::1</pre> <p>This command can be used to examine the effect of a series of <b>allow</b>, <b>allow</b> <b>all</b>, <b>deny</b>, and <b>deny all</b> commands specified either via <b>chronyc</b>, or in <b>chronyd</b>'s configuration file.</p> <p><b>clients</b> [<b>-p</b> <i>packets</i>] [<b>-k</b>] [<b>-r</b>]</p>
<p>This command shows a list of clients that have accessed the server, through the NTP, command, or NTS-KE port. It does not include accesses over the Unix domain command socket.</p><p>The <b>-p</b> option specifies the minimum number of received NTP or command packets, or accepted NTS-KE connections, needed to include a client in the list. The default value is 0, i.e. all clients are reported. With the <b>-k</b> option the last four columns will show the NTS-KE accesses instead of command accesses. If the <b>-r</b> option is specified, <b>chronyd</b> will reset the counters of received and dropped packets or connections after reporting the current values.</p>
<p>An example of the output is:</p>
 <pre>Hostname                      NTP   Drop Int IntL Last     Cmd   Drop Int  Last
===============================================================================
localhost                       2      0   2   -   133      15      0  -1     7
ntp1.example.net               12      0   6   -    23       0      0   -     -</pre> <p>Each row shows the data for a single host. Only hosts that have passed the host access checks (set with the <b>allow</b>, <b>deny</b>, <b>cmdallow</b> and <b>cmddeny</b> commands or configuration file directives) are logged. The intervals are displayed as a power of 2 in seconds.</p>
<p>The columns are as follows:</p>

<p>1.The hostname of the client.</p>

<p>2.The number of NTP packets received from the client.</p>

<p>3.The number of NTP packets dropped to limit the response rate.</p>

<p>4.The average interval between NTP packets.</p>

<p>5.The average interval between NTP packets after limiting the response rate.</p>

<p>6.Time since the last NTP packet was received</p>

<p>7.The number of command packets or NTS-KE connections received/accepted from the client.</p>

<p>8.The number of command packets or NTS-KE connections dropped to limit the response rate.</p>

<p>9.The average interval between command packets or NTS-KE connections.</p>

<p>10.Time since the last command packet or NTS-KE connection was received/accepted.</p> <p><b>serverstats</b></p>
<p>The <b>serverstats</b> command displays NTP and command server statistics.</p><p>An example of the output is shown below.</p>
 <pre>NTP packets received       : 1598
NTP packets dropped        : 8
Command packets received   : 19
Command packets dropped    : 0
Client log records dropped : 0
NTS-KE connections accepted: 3
NTS-KE connections dropped : 0
Authenticated NTP packets  : 189
Interleaved NTP packets    : 43
NTP timestamps held        : 44
NTP timestamp span         : 120
NTP daemon RX timestamps   : 0
NTP daemon TX timestamps   : 1537
NTP kernel RX timestamps   : 1590
NTP kernel TX timestamps   : 43
NTP hardware RX timestamps : 0
NTP hardware TX timestamps : 0</pre> <p>The fields have the following meaning:</p>
<p><b>NTP packets received</b></p>
<p>The number of valid NTP requests received by the server.</p>
<p><b>NTP packets dropped</b></p>
<p>The number of NTP requests dropped by the server due to rate limiting (configured by the <b>ratelimit</b> directive).</p>
<p><b>Command packets received</b></p>
<p>The number of command requests received by the server.</p>
<p><b>Command packets dropped</b></p>
<p>The number of command requests dropped by the server due to rate limiting (configured by the <b>cmdratelimit</b> directive).</p>
<p><b>Client log records dropped</b></p>
<p>The number of client log records dropped by the server to limit the memory use (configured by the <b>clientloglimit</b> directive).</p>
<p><b>NTS-KE connections accepted</b></p>
<p>The number of NTS-KE connections accepted by the server.</p>
<p><b>NTS-KE connections dropped</b></p>
<p>The number of NTS-KE connections dropped by the server due to rate limiting (configured by the <b>ntsratelimit</b> directive).</p>
<p><b>Authenticated NTP packets</b></p>
<p>The number of received NTP requests that were authenticated (with a symmetric key or NTS).</p>
<p><b>Interleaved NTP packets</b></p>
<p>The number of received NTP requests that were detected to be in the interleaved mode.</p>
<p><b>NTP timestamps held</b></p>
<p>The number of pairs of receive and transmit timestamps that the server is currently holding in memory for clients using the interleaved mode.</p>
<p><b>NTP timestamp span</b></p>
<p>The interval (in seconds) covered by the currently held NTP timestamps.</p>
<p><b>NTP daemon RX timestamps</b></p>
<p>The number of NTP responses which included a receive timestamp captured by the daemon.</p>
<p><b>NTP daemon TX timestamps</b></p>
<p>The number of NTP responses which included a transmit timestamp captured by the daemon.</p>
<p><b>NTP kernel RX timestamps</b></p>
<p>The number of NTP responses which included a receive timestamp captured by the kernel.</p>
<p><b>NTP kernel TX timestamps</b></p>
<p>The number of NTP responses (in the interleaved mode) which included a transmit timestamp captured by the kernel.</p>
<p><b>NTP hardware RX timestamps</b></p>
<p>The number of NTP responses which included a receive timestamp captured by the NIC.</p>
<p><b>NTP hardware TX timestamps</b></p>
<p>The number of NTP responses (in the interleaved mode) which included a transmit timestamp captured by the NIC.</p> <p><b>allow</b> [<b>all</b>] [<i>subnet</i>]</p>
<p>The effect of the allow command is identical to the <b>allow</b> directive in the configuration file.</p><p>The syntax is illustrated in the following examples:</p>
 <pre>allow 1.2.3.4
allow all 3.4.5.0/24
allow 2001:db8:789a::/48
allow 0/0
allow ::/0
allow
allow all</pre> <p><b>deny</b> [<b>all</b>] [<i>subnet</i>]</p>
<p>The effect of the allow command is identical to the <b>deny</b> directive in the configuration file.</p><p>The syntax is illustrated in the following examples:</p>
 <pre>deny 1.2.3.4
deny all 3.4.5.0/24
deny 2001:db8:789a::/48
deny 0/0
deny ::/0
deny
deny all</pre> <p><b>local</b> [<i>option</i>]..., <b>local</b> <b>off</b></p>
<p>The <b>local</b> command allows <b>chronyd</b> to be told that it is to appear as a reference source, even if it is not itself properly synchronised to an external source. This can be used on isolated networks, to allow a computer to be the primary time server for other computers.</p><p>The first form enables the local reference mode on the host. The syntax is identical to the <b>local</b> directive in the configuration file.</p>
<p>The second form disables the local reference mode.</p> <p><b>smoothing</b></p>
<p>The <b>smoothing</b> command displays the current state of the NTP server time smoothing, which can be enabled with the <b>smoothtime</b> directive. An example of the output is shown below.</p> <pre>Active         : Yes
Offset         : +1.000268817 seconds
Frequency      : -0.142859 ppm
Wander         : -0.010000 ppm per second
Last update    : 17.8 seconds ago
Remaining time : 19988.4 seconds</pre> <p>The fields are explained as follows:</p>
<p><b>Active</b></p>
<p>This shows if the server time smoothing is currently active. Possible values are <i>Yes</i> and <i>No</i>. If the <b>leaponly</b> option is included in the <b>smoothtime</b> directive, <i>(leap second only)</i> will be shown on the line.</p>
<p><b>Offset</b></p>
<p>This is the current offset applied to the time sent to NTP clients. Positive value means the clients are getting time that’s ahead of true time.</p>
<p><b>Frequency</b></p>
<p>The current frequency offset of the served time. Negative value means the time observed by clients is running slower than true time.</p>
<p><b>Wander</b></p>
<p>The current frequency wander of the served time. Negative value means the time observed by clients is slowing down.</p>
<p><b>Last update</b></p>
<p>This field shows how long ago the time smoothing process was updated, e.g. <b>chronyd</b> accumulated a new measurement.</p>
<p><b>Remaining time</b></p>
<p>The time it would take for the smoothing process to get to zero offset and frequency if there were no more updates.</p> <p><b>smoothtime</b> <b>activate</b>, <b>smoothtime</b> <b>reset</b></p>
<p>The <b>smoothtime</b> command can be used to activate or reset the server time smoothing process if it is configured with the <b>smoothtime</b> directive.</p> <h3>Monitoring access</h3>
<p><b>cmdaccheck</b> <i>address</i></p>
<p>This command is similar to the <b>accheck</b> command, except that it is used to check whether monitoring access is permitted from a named host.</p><p>Examples of use are as follows:</p>
 <pre>cmdaccheck ntp1.example.net
cmdaccheck 1.2.3.4
cmdaccheck 2001:db8::1</pre> <p><b>cmdallow</b> [<b>all</b>] [<i>subnet</i>]</p>
<p>This is similar to the <b>allow</b> command, except that it is used to allow particular hosts or subnets to use <b>chronyc</b> to monitor with <b>chronyd</b> on the current host.</p>
<p><b>cmddeny</b> [<b>all</b>] [<i>subnet</i>]</p>
<p>This is similar to the <b>deny</b> command, except that it is used to allow particular hosts or subnets to use <b>chronyc</b> to monitor <b>chronyd</b> on the current host.</p> <h3>Real-time clock (RTC)</h3>
<p><b>rtcdata</b></p>
<p>The <b>rtcdata</b> command displays the current RTC parameters.</p><p>An example output is shown below.</p>
 <pre>RTC ref time (GMT) : Sat May 30 07:25:56 2015
Number of samples  : 10
Number of runs     : 5
Sample span period :  549
RTC is fast by     :    -1.632736 seconds
RTC gains time at  :  -107.623 ppm</pre> <p>The fields have the following meaning:</p>
<p><b>RTC ref time (GMT)</b></p>
<p>This is the RTC reading the last time its error was measured.</p>
<p><b>Number of samples</b></p>
<p>This is the number of previous measurements being used to determine the RTC gain or loss rate.</p>
<p><b>Number of runs</b></p>
<p>This is the number of runs of residuals of the same sign following the regression fit for (RTC error) versus (RTC time). A value which is small indicates that the measurements are not well approximated by a linear model, and that the algorithm will tend to delete the older measurements to improve the fit.</p>
<p><b>Sample span period</b></p>
<p>This is the period that the measurements span (from the oldest to the newest). Without a unit the value is in seconds; suffixes <i>m</i> for minutes, <i>h</i> for hours, <i>d</i> for days or <i>y</i> for years can be used.</p>
<p><b>RTC is fast by</b></p>
<p>This is the estimate of how many seconds fast the RTC when it thought the time was at the reference time (above). If this value is large, you might (or might not) want to use the <b>trimrtc</b> command to bring the RTC into line with the system clock. (Note, a large error will not affect <b>chronyd</b>'s operation, unless it becomes so big as to start causing rounding errors.)</p>
<p><b>RTC gains time at</b></p>
<p>This is the amount of time gained (positive) or lost (negative) by the real time clock for each second that it ticks. It is measured in parts per million. So if the value shown was +1, suppose the RTC was exactly right when it crosses a particular second boundary. Then it would be 1 microsecond fast when it crosses its next second boundary.</p> <p><b>trimrtc</b></p>
<p>The <b>trimrtc</b> command is used to correct the system’s real-time clock (RTC) to the main system clock. It has no effect if the error between the two clocks is currently estimated at less than a second.</p><p>The command takes no arguments. It performs the following steps (if the RTC is more than 1 second away from the system clock):</p>

<p>1.Remember the currently estimated gain or loss rate of the RTC and flush the previous measurements.</p>

<p>2.Step the real-time clock to bring it within a second of the system clock.</p>

<p>3.Make several measurements to accurately determine the new offset between the RTC and the system clock (i.e. the remaining fraction of a second error).</p>

<p>4.Save the RTC parameters to the RTC file (specified with the <b>rtcfile</b> directive in the configuration file).</p> 
 <p>The last step is done as a precaution against the computer suffering a power failure before either the daemon exits or the <b>writertc</b> command is issued.</p>
<p><b>chronyd</b> will still work perfectly well both whilst operating and across machine reboots even if the <b>trimrtc</b> command is never used (and the RTC is allowed to drift away from true time). The <b>trimrtc</b> command is provided as a method by which it can be corrected, in a manner compatible with <b>chronyd</b> using it to maintain accurate time across machine reboots.</p>
<p>The <b>trimrtc</b> command can be executed automatically by <b>chronyd</b> with the <b>rtcautotrim</b> directive in the configuration file.</p> <p><b>writertc</b></p>
<p>The <b>writertc</b> command writes the currently estimated error and gain or loss rate parameters for the RTC to the RTC file (specified with the <b>rtcfile</b> directive). This information is also written automatically when <b>chronyd</b> is killed (by the SIGHUP, SIGINT, SIGQUIT or SIGTERM signals) or when the <b>trimrtc</b> command is issued.</p> <h3>Other daemon commands</h3>
<p><b>cyclelogs</b></p>
<p>The <b>cyclelogs</b> command causes all of <b>chronyd</b>'s open log files to be closed and re-opened. This allows them to be renamed so that they can be periodically purged. An example of how to do this is shown below.</p> <pre># mv /var/log/chrony/measurements.log /var/log/chrony/measurements1.log
# chronyc cyclelogs
# rm /var/log/chrony/measurements1.log</pre> <p>Note that log files enabled by the <b>log</b> directive are opened when the first entry is made. The message log file specified by the <b>chronyd</b>'s <b>-l</b> option is opened early on start and closed on the <b>cyclelogs</b> command only if opening of the new file succeeds to avoid losing messages. If <b>chronyd</b> is configured to drop root privileges and the directory containing the log file is not writable for the specified user, <b>chronyd</b> will not be able to open the file again.</p> <p><b>dump</b></p>
<p>The <b>dump</b> command causes <b>chronyd</b> to write its current history of measurements for each of its sources to dump files in the directory specified in the configuration file by the <b>dumpdir</b> directive and also write server NTS keys and client NTS cookies to the directory specified by the <b>ntsdumpdir</b> directive. Note that <b>chronyd</b> does this automatically when it exits. This command is mainly useful for inspection whilst <b>chronyd</b> is running.</p>
<p><b>rekey</b></p>
<p>The <b>rekey</b> command causes <b>chronyd</b> to re-read the key file specified in the configuration file by the <b>keyfile</b> directive. It also re-reads the server NTS keys if <b>ntsdumpdir</b> is specified and automatic rotation is disabled in the configuration file.</p>
<p><b>reset</b> <b>sources</b></p>
<p>The <b>reset sources</b> command causes <b>chronyd</b> to drop all measurements and switch to the unsynchronised state. This command can help <b>chronyd</b> with recovery when the measurements are known to be no longer valid or accurate, e.g. due to moving the computer to a different network, or resuming the computer from a low-power state (which resets the system clock). <b>chronyd</b> will drop the measurements automatically when it detects the clock has made an unexpected jump, but the detection is not completely reliable.</p>
<p><b>shutdown</b></p>
<p>The <b>shutdown</b> command causes <b>chronyd</b> to exit. This is equivalent to sending the process the SIGTERM signal.</p> <h3>Client commands</h3>
<p><b>dns</b> <i>option</i></p>
<p>The <b>dns</b> command configures how hostnames and IP addresses are resolved in <b>chronyc</b>. IP addresses can be resolved to hostnames when printing results of <b>sources</b>, <b>sourcestats</b>, <b>tracking</b> and <b>clients</b> commands. Hostnames are resolved in commands that take an address as argument.</p><p>There are five options:</p>
<p><b>dns -n</b></p>
<p>Disables resolving IP addresses to hostnames. Raw IP addresses will be displayed.</p>
<p><b>dns +n</b></p>
<p>Enables resolving IP addresses to hostnames. This is the default unless <b>chronyc</b> was started with <b>-n</b> option.</p>
<p><b>dns -4</b></p>
<p>Resolves hostnames only to IPv4 addresses.</p>
<p><b>dns -6</b></p>
<p>Resolves hostnames only to IPv6 addresses.</p>
<p><b>dns -46</b></p>
<p>Resolves hostnames to both address families. This is the default behaviour unless <b>chronyc</b> was started with the <b>-4</b> or <b>-6</b> option.</p> <p><b>timeout</b> <i>timeout</i></p>
<p>The <b>timeout</b> command sets the initial timeout for <b>chronyc</b> requests in milliseconds. If no response is received from <b>chronyd</b>, the timeout is doubled and the request is resent. The maximum number of retries is configured with the <b>retries</b> command.</p><p>By default, the timeout is 1000 milliseconds.</p> <p><b>retries</b> <i>retries</i></p>
<p>The <b>retries</b> command sets the maximum number of retries for <b>chronyc</b> requests before giving up. The response timeout is controlled by the <b>timeout</b> command.</p><p>The default is 2.</p> <p><b>keygen</b> [<i>id</i> [<i>type</i> [<i>bits</i>]]]</p>
<p>The <b>keygen</b> command generates a key that can be added to the key file (specified with the <b>keyfile</b> directive) to allow NTP authentication between server and client, or peers. The key is generated from the <i>/dev/urandom</i> device and it is printed to standard output.</p><p>The command has three optional arguments. The first argument is the key number (by default 1), which will be specified with the <b>key</b> option of the <b>server</b> or <b>peer</b> directives in the configuration file. The second argument is the name of the hash function or cipher (by default SHA1, or MD5 if SHA1 is not available). The third argument is the length of the key in bits if a hash function was selected, between 80 and 4096 bits (by default 160 bits).</p>
<p>An example is:</p>
 <pre>keygen 73 SHA1 256</pre> <p>which generates a 256-bit SHA1 key with number 73. The printed line should then be securely transferred and added to the key files on both server and client, or peers. A different key should be generated for each client or peer.</p>
<p>An example using the AES128 cipher is:</p>
 <pre>keygen 151 AES128</pre> <p><b>exit</b>, <b>quit</b></p>
<p>The <b>exit</b> and <b>quit</b> commands exit from <b>chronyc</b> and return the user to the shell.</p>
<p><b>help</b></p>
<p>The <b>help</b> command displays a summary of the commands and their arguments.</p> <h2>SEE ALSO</h2>
<p><b>chrony.conf(5)</b>, <b><a href="/docs/linux/man/8-chronyd/">chronyd</a>(8)</b></p> <h2>BUGS</h2>
<p>For instructions on how to report bugs, please visit <i></i> &lt;https://chrony-project.org/&gt;.</p> <h2>AUTHORS</h2>
<p>chrony was written by Richard Curnow, Miroslav Lichvar, and others.</p>
