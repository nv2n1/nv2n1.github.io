---

title: "logconv(1)"
name: "logconv"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logconv/"
description: "logconv.py – Analyzes Directory Server access log files"
---

<p>logconv.py – Analyzes Directory Server access log files</p>
 <h2>SYNOPSIS</h2>
<pre><code>logconv.py [-h] [-v] [-V] [-s SIZE_LIMIT] [-d ROOT_DN] [-B BIND_DN] [-X EXCLUDE_IP] [-S START_TIME] [-E END_TIME] [-m SEC_STATS_FILENAME] [-M MIN_STATS_FILENAME] [ access log(s)]</code></pre><h2>DESCRIPTION</h2>
<p>Analyzes Directory Server access log files for specific information defined on the command line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h, --help</b></b></dt> 
<dd>help/usage.</dd> 
<dt><b><b>-v, --version</b></b></dt> 
<dd>Display log analyzer version.</dd> 
<dt><b><b>-V, --verbose</b></b></dt> 
<dd>Enable verbose mode for detailed statistic processing.</dd> 
<dt><b><b>-s, --sizeLimit</b> SIZE_LIMIT</b></dt> 
<dd>Number of results to return per category. <br/> DEFAULT: 20</dd> 
<dt><b><b>-d, --rootDN</b> ROOT_DN</b></dt> 
<dd>Directory Managers DN. <br/> DEFAULT: &quot;cn=Directory Manager&quot;</dd> 
<dt><b><b>-B, --bind</b> BIND_DN</b></dt> 
<dd>Generates an activity report based specified bind DN. <br/> Options: &lt;ALL | ANONYMOUS | &quot;Actual bind DN&quot;&gt;</dd> 
<dt><b><b>-X, --excludeIP</b> EXCLUDE_IP</b></dt> 
<dd>IP address to exclude from analysis, could be used to exclude load balancers. <br/> To specify multiple IP addresses you could use: -X 192.168.1.1 -X 10.1.2.1</dd> 
<dt><b><b>-S, --startTime</b> START_TIME</b></dt> 
<dd>Time to begin analysing logfile from. <br/> Copy and paste a timestamp from the access logs: <br/> &quot;[04/Jun/2024:10:31:20.014629085 +0200]&quot; <br/> or <br/> Use common log format: <br/> &quot;[04/Jun/2024:10:31:20 +0200]&quot;'</dd> 
<dt><b><b>-E, --endTime</b> END_TIME</b></dt> 
<dd>Time to stop analysing logfile. <br/> Copy and paste a timestamp from the access logs: <br/> &quot;[04/Jun/2024:11:30:05.435779416 +0200]&quot; <br/> or <br/> Use common log format: <br/> &quot;[04/Jun/2024:11:30:05 +0200]&quot;</dd> 
<dt><b><b>-m, --reportFileSecs</b> SEC_STATS_FILENAME</b></dt> 
<dd>Capture operation stats at second intervals and write to csv file.</dd> 
<dt><b><b>-M, --reportFileMins</b> MIN_STATS_FILENAME</b></dt> 
<dd>Capture operation stats at minute intervals and write to csv file.</dd> 
<dt><b><b>-j, --recommends</b></b></dt> 
<dd>Provide some preformance recommendations post analysis.  </dd>
</dl> <h2>USAGE</h2>
<p>Examples:</p>
<dl> 
 
<dd>Analyze logs in verbose mode <br/> logconv.py <b>-V</b> /var/log/dirsrv/slapd-host/access*</dd> 
 
<dd>Limit results to 10 entries per category <br/> logconv.py --sizeLimit 10 /var/log/dirsrv/slapd-host/access*</dd> 
 
<dd>Specify a custom root DN <br/> logconv.py <b>--rootDN</b> &quot;cn=custom manager&quot; /var/log/dirsrv/slapd-host/access*</dd> 
 
<dd>Generate a report for anonymous binds <br/> logconv.py <b>-B</b> ANONYMOUS /var/log/dirsrv/slapd-host/access*</dd> 
 
<dd>Exclude specific IP address(s) from log analysis <br/> logconv.py <b>-X</b> 192.168.1.1 <b>--exclude_ip</b> 11.22.33.44 /var/log/dirsrv/slapd-host/access*</dd> 
 
<dd>Analyze logs within a specific time range <br/> logconv.py <b>-S</b> &quot;[04/Jun/2024:10:31:20.014629085 +0200]&quot; <b>--endTime</b> &quot;[04/Jun/2024:11:30:05 +0200]&quot; /var/log/dirsrv/slapd-host/access*</dd> 
 
<dd>Generate performance stats at second intervals <br/> logconv.py <b>-m</b> log-second-stats.csv /var/log/dirsrv/slapd-host/access*</dd> 
 
<dd>Generate performance stats at minute intervals <br/> logconv.py <b>-M</b> log-minute-stats.csv /var/log/dirsrv/slapd-host/access*</dd> 
 
<dd>Display recommendations post log analysis <br/> logconv.py <b>-j</b> /var/log/dirsrv/slapd-host/access*  </dd>
</dl> <h2>AUTHOR</h2>
<p>logconv.py was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Sun Microsystems, Inc. Used by permission. <br/> Copyright © 2025 Red Hat, Inc. <br/> This manual page was written by Michele Baldessari &lt;michele@pupazzo.org&gt;, for the Debian project (but may be used by others). <br/> This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.</p>
