---
title: "uurate(1)"
name: "uurate"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uurate/"
description: "uurate – Report Taylor UUCP statistics"
---

<p>uurate – Report Taylor UUCP statistics</p> <h2>SYNOPSIS</h2>
<p>uurate [ -acdefhipqtvx ] [ -s host ] [ -I config ][ logfile... ]</p><p>or simply,</p><p>uurate</p><p>for a traffic summary report.</p><h2>DESCRIPTION</h2>
<p>The <i>uurate</i> command provides tabular summary reports on the operation of the Taylor UUCP system. Data is taken from the currently active log files, standard input, or from a list of log files given on the command line. Output is in the form of tabular reports summarizing call, file transfer, and command execution (<i>uuxqt</i>) activity.</p>
<p>The log and stats files given to <i>uurate</i> must be in the ``Taylor'' or ``V2'' format. Also, note that call and file transfer activities are logged in separate files, nominally called <i>Log</i> and <i>Stats,</i> respectively. For reports to be meaningful, the <i>Log</i> and <i>Stats</i> files should be given to <i>uurate</i> together, and cover the same time period.</p>
<p>If neither the <b>-i</b> or <b>-I</b> option nor any <i>logfile</i> options are given, <i>uurate</i> defaults to taking its input from the current Taylor <i>Log</i> and <i>Stats</i> files. The names are either as defined at compilation time, in case there is no config file, or taken from the arguments of the keywords <i>logfile</i> and <i>statfile</i> when encountered in the config file. This is the normal mode of operation.</p>
<p>The reporting options described below can be used to select the set of reports desired. If no options are given, a summary report is displayed. If there is no relevant data for a particular report or host, that report or host will be suppressed.</p> <h2>OPTIONS</h2>
<p>The following options may be given to <i>uurate:</i></p>
<dl> 
<dt><b>-a</b></dt> 
<dd>All reports. Identical to <b>-cfexp.</b></dd> 
<dt><b>-c</b></dt> 
<dd>Report on call statistics. Requires data from a <i>Log</i> file.</dd> 
<dt><b>-d</b></dt> 
<dd>will print the default config file to be used.</dd> 
<dt><b>-e</b></dt> 
<dd>Report on efficiency (total connect time versus time spent transferring files). Requires data from both a <i>Log</i> and a <i>Stats</i> file, and they must span the same time period.</dd> 
<dt><b>-f</b></dt> 
<dd>Report on file transfer statistics. Requires data from a <i>Stats</i> file.</dd> 
<dt><b>-h</b></dt> 
<dd>will print a short help information.</dd> 
<dt><b>-i</b></dt> 
<dd>tells uurate to read any logfile information from standard input.</dd> 
<dt><b>-p</b></dt> 
<dd>report on protocol errors and packets sent/received</dd> 
<dt><b>-q</b></dt> 
<dd>do not print the Environment information,</dd> 
<dt><b>-t</b></dt> 
<dd>All reports. Identical to <b>-cfexp.</b> plus the <b>Compact summary.</b></dd> 
<dt><b>-v</b></dt> 
<dd>will print the version id string</dd> 
<dt><b>-x</b></dt> 
<dd>Report on remote execution requests (e.g., <i>rmail</i>). Requires data from a <i>Log</i> file.</dd> 
<dt><b>-s </b><i>host</i></dt> 
<dd>Restrict report output to <i>host.</i></dd> 
<dt><b>-I </b><i>config file</i></dt> 
<dd>an alternate config file may be passed by this option.</dd>
</dl> <h2>DESCRIPTION OF REPORTS</h2>
<p>There are four reports available: the call, file transfer, efficiency, and remote execution reports. Each may be selected by a command line option. All reports may be selected via the options <b>-a</b> or <b>-t.</b> If no report selection options are given, <i>uurate</i> displays a compact traffic summary report (see below).</p> <h3>Summary report</h3>
<p>If no report options are given, <i>uurate</i> displays a traffic summary report. This is particularly useful in daily <i>cron</i> jobs which report on errors and the like. Traffic statistics for each active system is reported on a single line. If more than one system was active, a 'totals' line is included at the end of the report.</p> <h3>Protocol packet report</h3>
<p>The protocol report gives statistics on min/max packet and window sizes used during transmission. Further on data is collected for packets transferred. The data is collected for each host/protocol type. The fields are described below:</p>

<pre><b>site	</b>UUCP node name of neighbor host system,
<b>typ	</b>Type of protocol used
<b>Min	</b>minimum packet/window size
<b>Max	</b>maximum packet/window size
<b>sent	</b>packets sent
<b>resent	</b>packets resent
<b>received	</b>packets received
</pre> <h3>Protocol error report</h3>
<p>The protocol report gives statistics on packet errors during transmission. The data is collected for each host/protocol type. The fields are described below:</p>

<pre><b>site	</b>UUCP node name of neighbor host system,
<b>typ	</b>Type of protocol used
<b>header	</b>number of errors in header
<b>checksum	</b>number of checksum errors
<b>order	</b>number of order errors
<b>resent	</b>number packets resent
<b>rem-reject	</b>packets that the remote site rejected
</pre> <h3>Call report</h3>
<p>The call report gives statistics on inbound and outbound calls for each active host system. The fields are described below:</p>

<pre><b>site	</b>UUCP node name of neighbor host system,
<b>succ.	</b>Successful calls attempted to/by that system,
<b>failed	</b>Failed calls to/by that system,
<b>total	</b>Total calls to/by that system,
<b>time	</b>Collected connect time (hh:mm:ss) for all calls,
</pre> <h3>File transfer reports</h3>
<p>The file transfer reports give statistics on inbound and outbound file transfers (regardless of which end initiated the transfer) for each active host system. There are two reports, one for files sent to the remote system and one for files received from the remote system. The fields in each report are described below:</p>

<pre><b>site	  </b>UUCP node name of neighbor host system
<b>files	  </b>Number of files transferred
<b>Bytes/1000	  </b>Total size of files transferred given in thousands
<b>xfr time	  </b>Total time (hh:mm:ss) spent on transfer the files,
<b>B/sec	  </b>Average transfer rate (bytes/sec).
</pre> <h3>Efficiency report</h3>
<p>The efficiency report describes the utilization of the links to each active remote system, giving the ratio of total connect time to the time spent actually transferring files. The fields are described below:</p>

<pre><b>site	 </b>UUCP node name of neighbor host system
<b>connected	 </b>Total connect time for that system (turn-around)
<b>xfr time	 </b>Total file transfer time for that system
<b>overhead	 </b>Connect time not used to transfer files,
<b>eff. %	 </b>Ratio of connect time to transfer time (xfer*100/conn)
</pre> <h3>Command executions report</h3>
<p>The remote execution report describes remotely requested command executions from each active host system, like <i>rmail</i> and <i>rnews</i>. Up to eight command names are displayed. If there are more, the rest will be put together in an `Misc.' column. The fields are described below:</p>

<pre><b>site	  </b>UUCP node name of neighbor host system,
<b>(command)	  </b>Number of requests of this command,
<b>Misc.	  </b>Number of other requests, if more than eight.
</pre> <h3>FILES</h3>
<p>The file names below may be changed at compilation time or by the configuration file, so these are only approximations. <br/>
</p>
<pre><i>/usr/spool/uucp/Log	</i>V2/Taylor format call/execution log,
<i>/usr/spool/uucp/Stats	</i>V2/Taylor format file transfer log.</pre> <h3>SEE ALSO</h3>
<p><i><a href="/docs/linux/man/8-uucico/">uucico</a></i>(8)</p> <h3>BUGS</h3>
<p>Does not understand other than V2/TAYLOR logging formats. Anyone care to volunteer to add the not mentioned?</p>
<p>Scanning the arguments of logfile and statfile keywords in config should handle lines continued with the backslash as well.</p>
<p>The <b>failfm</b> field in the call statistics table is always zero, unless something really serious happens, e.g. uucico got SIGQUIT or the whole system crashed.</p> <h3>AUTHOR</h3>
<p>Robert B. Denny (denny@alisa.com). <br/> Loosely based on the DECUS UUCP program <i>uurate</i> by Mark Pizzolato. <br/> Modified by Stephan Niemz (stephan@sunlab.ka.sub.org). <br/> Modified by Klaus Dahlenburg (kdburg@incoahe.hanse.de).</p>
