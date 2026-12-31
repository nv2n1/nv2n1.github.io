---

title: "pmdaweblog(1)"
name: "pmdaweblog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaweblog/"
description: "pmdaweblog – performance metrics domain agent (PMDA) for Web server logs"
---

<p><b>pmdaweblog</b> - performance metrics domain agent (PMDA) for Web server logs</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/weblog/pmdaweblog [-Cp] [-D debug] [-d domain] [-h helpfile] [-i port] [-l logfile] [-n idlesec] [-S num] [-t delay] [-u socket] [-U username] configfile</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaweblog</b> is a Performance Metrics Domain Agent (<b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)) that scans Web server logs to extract metrics characterizing Web server activity. These performance metrics are then made available through the infrastructure of the Performance Co-Pilot (PCP).</p>
<p>The <i>configfile</i> specifies which Web servers are to be monitored, their associated access logs and error logs, and a regular-expression based scheme for extracting detailed information about each Web access. This file is maintained as part of the PMDA installation and/or de-installation by the scripts <b>Install</b> and <b>Remove</b> in the directory <b>$PCP_PMDAS_DIR/weblog</b>. For more details, refer to the section below covering installation.</p>
<p>Once started, <b>pmdaweblog</b> monitors a set of log files and in response to a request for information, will process any new information that has been appended to the log files, similar to a <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1). There is also periodic &quot;catch up&quot; to process new information from all log files, and a scheme to detect the rotation of log files.</p>
<p>Like all other PMDAs, <b>pmdaweblog</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) using command line options specified in <i>$PCP_PMCDCONF_PATH</i> - the <b>Install</b> script will prompt for appropriate values for the command line options, and update <i>$PCP_PMCDCONF_PATH</i>.</p>
<p>A brief description of the <b>pmdaweblog</b> command line options follows:</p>
<dl> 
<dt><b>-C</b></dt> 
<dd>Check the configuration and exit.</dd> 
<dt><b>-d</b><i> domain</i></dt> 
<dd>Specify the <i>domain</i> number. It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the <b>pmdaweblog</b> PMDA on all hosts.</dd>
</dl> <p>For most installations, the default <i>domain</i> as encapsulated in the file <b>$PCP_PMDAS_DIR/weblog/domain.h</b> will suffice. For alternate values, check <i>$PCP_PMCDCONF_PATH</i> for the <i>domain</i> values already in use on this host, and the file <b>$PCP_VAR_DIR/pmns/stdpmid</b> contains a repository of ``well known'' <i>domain</i> assignments that probably should be avoided.</p> <dl> 
<dt><b>-h</b><i> helpfile</i></dt> 
<dd>Get the help text from the supplied <i>helpfile</i> rather than from the default location.</dd> 
<dt><b>-i</b><i> port</i></dt> 
<dd>Communicate with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the specified Internet <i>port</i> (which may be a number or a name).</dd> 
<dt><b>-l</b><i> logfile</i></dt> 
<dd>Location of the log file. By default, a log file named <i>weblog.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdaweblog</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-n</b><i> idlesec</i></dt> 
<dd>If a Web server log file has not been modified for <i>idlesec</i> seconds, then the file will be closed and re-opened. This is the only way <b>pmdaweblog</b> can detect any asynchronous rotation of the logs by Web server administrative scripts. The default period is 20 seconds. This value may be changed dynamically using <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) to modify the value of the performance metric <b>web.config.check</b>.</dd> 
<dt><b>-p</b></dt> 
<dd>Communicate with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) via a pipe.</dd> 
<dt><b>-S</b><i> num</i></dt> 
<dd>Specify the maximum number of Web servers per <i>sproc</i>. It may be desirable (from a latency and load balancing perspective) or necessary (due to file descriptor limits) to delegate responsibility for scanning the Web server log files to several <i>sprocs</i>. <b>pmdaweblog</b> will ensure that each <i>sproc</i> handles the log files for at most <i>num</i> Web servers. The default value is 80 Web servers per <i>sproc</i>.</dd> 
<dt><b>-t</b><i> delay</i></dt> 
<dd>To avoid the need to scan a lot of information from the Web server logs in response to a single request for performance metrics, all log files will be checked at least once every <i>delay</i> seconds. The default is 15 seconds. This value may by changed dynamically using <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) to modify the value of the performance metric <b>web.config.catchup</b>.</dd> 
<dt><b>-u</b><i> socket</i></dt> 
<dd>Communicate with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) via the given Unix domain <i>socket</i>.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the unprivileged &quot;pcp&quot; account in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd>
</dl> <h2>INSTALLATION</h2>
<p>The PCP framework allows metrics to be collected on one host and monitored from another. These hosts are referred to as <i>collector</i> and <i>monitor</i> hosts, respectively. A host may be both a collector and a monitor.</p>
<p>Collector hosts require the installation of the agent, while monitoring hosts require no agent installation at all.</p>
<p>For collector hosts do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/weblog
# ./Install
</pre>
<p>The installation procedure prompts for a default or non-default installation. A default installation will search for known server configurations and automatically configure the PMDA for any server log files that are found. A non-default installation will step through each server, prompting the user for other server configurations and arguments to <b>pmdaweblog</b>. The end result of a collector installation is to build a configuration file that is passed to <b>pmdaweblog</b> via the <i>configfile</i> argument.</p>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/weblog
# ./Remove
</pre>
<p><b>pmdaweblog</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The <b>Install</b> and <b>Remove</b> scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>CONFIGURATION</h2>
<p>The configuration file for the weblog PMDA is an ASCII file that can be easily modified. Empty lines and lines beginning with '<b>#</b>' are ignored. All other lines must be either a regular expression or server specification.</p>
<p>Regular expressions, which are used on both the access and error log files, must be of the form:</p>
<p> <br/> <b>regex</b> <i>regexName regexp</i> <br/> <i>or</i></p>
<p> <br/> <b>regex_posix</b> <i>regexName ordering regexp_posix</i> <br/>
</p>
<p>The <i>regexName</i> is a word which uniquely identifies the regular expression. This is the reference used in the server specification. The <i>regexp</i> for access logs is in the format described for <b>regcmp</b>(3). The <i>regexp_posix</i> for access logs is in the format described for <b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3). The argument <i>ordering</i> is explained below. The <b>Posix</b> form should be available on all platforms.</p>
<p>The regular expression requires the specification of up to four arguments to be extracted from each line of a Web server access log, depending on the type of server. In the most common case there are two arguments representing the method and the size.</p>
<p>For the non- <b>Posix</b> version, argument <i>$0</i> should contain the method: <b>GET</b>, <b>HEAD ,</b> <b>POST</b> or <b>PUT</b>. The method <b>PUT</b> is treated as a synonym for <b>POST</b>, and anything else is categorized as <b>OTHER</b>.</p>
<p>The second argument, <i>$1</i>, should contain the size of the request. A size of ``<b>-</b>'' or `` '' is treated as unknown.</p>
<p>Argument <i>$3</i> should contain the status code returned to the client browser and argument <i>$4</i> should contain the status code returned to the server from a remote host. These latter two arguments are used for caching servers and must be specified as a pair (or <i>$3</i> will be ignored). For further information on status codes, refer to the web site <b>http://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html</b>.</p>
<p>Some legal non- <b>Posix</b> regex expression specifications for monitoring an access log are:</p>

<pre># pattern for CERN, NCSA, Netscape etc Access Logs
regex CERN ] &quot;([A-Za-z][-A-Za-z]+)$0 .*&quot; [-0-9]+ ([-0-9]+)$1
# pattern for FTP Server access logs (normally in SYSLOG)
regex SYSLOG_FTP ftpd[.*]: ([gp][-A-Za-z]+)$0( )$1
</pre>
<p>There is 1 special types of access logs with the <i>RegexName</i> <i>SQUID.</i> This formats extract 4 parameters but since the <b>Squid</b> log file uses text-based status codes, it is handled as a special case.</p>
<p>In the examples below, <i>NS_PROXY</i> parses the Netscape/W3C <i>Common Extended Log Format</i> and <i>SQUID</i> parses the default Squid Object Cache format log file.</p>

<pre># pattern for Netscape Proxy Server Extended Logs
regex NS_PROXY ] &quot;([A-Za-z][-A-Za-z]+)$0 .*&quot; ([-0-9]+)$2 \
([-0-9]+)$1 ([-0-9]+)$3
# pattern for Squid Cache logs
regex SQUID [0-9]+.[0-9]+[ ]+[0-9]+ [a-zA-Z0-9.]+ \
([_A-Z]+)$3([0-9]+)$2 ([0-9]+)$1 ([A-Z]+)$0

</pre>
<p>The <i>regexp</i> for the error logs does not require any arguments, only a match. Some legal expressions are:</p>

<pre># pattern for CERN, NCSA, Netscape etc Error Logs
regex CERN_err .
# pattern for FTP Server error logs (normally in SYSLOG)
regex SYSLOG_FTP_err FTP LOGIN FAILED
</pre>
<p>If <b>POSIX</b> compliant regular expressions are used, additional information is required since the order of parameters cannot be specified in the regular expression. For backwards compatibility, the common case of two parameters the order may be specified as <i>method,size</i> or <i>size,method</i> In the general case, the ordering is specified by one of the following methods:</p>
<dl> 
<dt>n1,n2,n3,n4</dt> 
<dd>where nX is a digit between 1 and 4. Each comma-separated field represents (in order) the argument number for <i>method,size,client_status,server_status</i></dd> 
<dt>-</dt> 
<dd>Used for cases like the error logs where the content is ignored.</dd>
</dl>
<p>As for the non- <b>Posix</b> format, the <i>SQUID</i> RegexName is treated as a special case to match the non-numerical status codes.</p>
<p>Some legal <b>Posix</b> regex expression specifications for monitoring an access log are:</p>

<pre># pattern for CERN, NCSA, Netscape, Apache etc Access Logs
regex_posix CERN method,size ][ \]+&quot;([A-Za-z][-A-Za-z]+) \
[^&quot;]*&quot; [-0-9]+ ([-0-9]+)
# pattern for CERN, NCSA, Netscape, Apache etc Access Logs
regex_posix CERN 1,2 ][ \]+&quot;([A-Za-z][-A-Za-z]+) \
[^&quot;]*&quot; [-0-9]+ ([-0-9]+)
# pattern for FTP Server access logs (normally in SYSLOG)
regex_posix SYSLOG_FTP method,size ftpd[.*]: \
([gp][-A-Za-z]+)( )
# pattern for Netscape Proxy Server Extended Logs
regex_posix NS_PROXY 1,3,2,4 ][ ]+&quot;([A-Za-z][-A-Za-z]+) \
[^&quot;]*&quot; ([-0-9]+) ([-0-9]+) ([-0-9]+)
# pattern for Squid Cache logs
regex_posix SQUID 4,3,2,1 [0-9]+.[0-9]+[ ]+[0-9]+ \
[a-zA-Z0-9.]+ ([_A-Z]+)([0-9]+) ([0-9]+) ([A-Z]+)
# pattern for CERN, NCSA, Netscape etc Error Logs
regex_posix CERN_err - .
# pattern for FTP Server error logs (normally in SYSLOG)
regex_posix SYSLOG_FTP_err - FTP LOGIN FAILED
</pre>

<p>A Web server can be specified using this syntax:</p>

<pre><b>server </b><i>serverName </i><b>on</b><i>|</i><b>off </b><i>accessRegex accessFile errorRegex errorFile</i>
</pre>
<p>The <i>serverName</i> must be unique for each server, and is the name given to the instance for the associated performance metrics. See <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) for a discussion of PCP instance domains. The <b>on</b> or <b>off</b> flag indicates whether the server is to be monitored when the PMDA is installed. This can altered dynamically using <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) for the metric <b>web.perserver.watched</b>, which has one instance for each Web server named in <i>configfile</i>.</p>
<p>Two files are monitored for each Web server, the access and the error log. Each file requires the name of a previously declared regular expression, and a file name. The log files specified for each server do not have to exist when the weblog PMDA is installed. The PMDA will continue to check for non-existent log files and open them when possible. Some legal server specifications are:</p>

<pre># Netscape Server on Port 80 at IP address 127.55.555.555
server 127.55.555.555:80 on CERN /logs/access CERN_err /logs/errors
# FTP Server.
server ftpd on SYSLOG_FTP /var/log/messages SYSLOG_FTP_err /var/log/messages
</pre> <h2>CAVEATS</h2>
<p>Specifying regular expressions with an incorrect number of arguments, anything other than 2 for access logs, and none for error logs, may cause the PMDA to behave incorrectly and even crash. This is due to limitations in the interface of <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3).</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/weblog</b></dt> 
<dd>installation directory for the weblog PMDA</dd> 
<dt><b>$PCP_PMDAS_DIR/weblog/Install</b></dt> 
<dd>installation script for the weblog PMDA</dd> 
<dt><b>$PCP_PMDAS_DIR/weblog/Remove</b></dt> 
<dd>de-installation script for the weblog PMDA</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/weblog.log</b></dt> 
<dd>default log file for error reporting</dd> 
<dt><i>$PCP_PMCDCONF_PATH</i></dt> 
<dd><b>pmcd</b> configuration file that specifies the command line options to be used when <b>pmdaweblog</b> is launched</dd> 
<dt><b>$PCP_LOG_DIR/NOTICES</b></dt> 
<dd>log of PMDA installations and removals</dd> 
<dt><b>$PCP_VAR_DIR/config/web/weblog.conf</b></dt> 
<dd>likely location of the weblog PMDA configuration file</dd> 
<dt><b>$PCP_DOC_DIR/pcpweb/index.html</b></dt> 
<dd>the online HTML documentation for PCPWEB</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdaweblog</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>initialization, <i>configfile</i> parsing and log file processing</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>timer operations, log file probing</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td>IPC with worker processes, log lines processed</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b>pmdawebping</b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1), <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1), <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1), <b>weblogvis</b>(1), <b>webvis</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) and <b>regcmp</b>(3).</p>
