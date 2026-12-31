---
title: "snmptrapd(8)"
name: "snmptrapd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-snmptrapd/"
description: "snmptrapd – Receive and log SNMP trap messages."
---

<p>snmptrapd – Receive and log SNMP trap messages.</p> <h2>SYNOPSIS</h2>
<pre><code>snmptrapd [OPTIONS] [LISTENING ADDRESSES]</code></pre><h2>DESCRIPTION</h2>
<p><b>snmptrapd</b> is an SNMP application that receives and logs SNMP TRAP and INFORM messages.</p>
<p>Note: the default is to listen on UDP port 162 on all IPv4 interfaces. Since 162 is a privileged port, <b>snmptrapd</b> must typically be run as root.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Ignore authenticationFailure traps.</dd> 
<dt><b>-A</b></dt> 
<dd>Append to the log file rather than truncating it. <p>Note that this needs to come <i>before</i> any -Lf options that it should apply to.</p> </dd> 
<dt><b>-c</b><i> FILE</i></dt> 
<dd>Read <i>FILE</i> as a configuration file (or a comma-separated list of configuration files).</dd> 
<dt><b>-C</b></dt> 
<dd>Do not read any configuration files except the one optionally specified by the <b>-c</b> option.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump (in hexadecimal) the sent and received SNMP packets.</dd> 
<dt><b>-D[TOKEN[,...]]</b></dt> 
<dd>Turn on debugging output for the given <i>TOKEN</i>(s). Try <i>ALL</i> for extremely verbose output.</dd> 
<dt><b>-f</b></dt> 
<dd>Do not fork() from the calling shell.</dd> 
<dt><b>-F</b><i> FORMAT</i></dt> 
<dd>When logging to standard output, use the format in the string <i>FORMAT</i>. See the section <b>FORMAT SPECIFICATIONS</b> below for more details.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a brief usage message and then exit.</dd> 
<dt><b>-H</b></dt> 
<dd>Display a list of configuration file directives understood by the trap daemon and then exit.</dd> 
<dt><b>-I <i>[-]INITLIST</i></b></dt> 
<dd>Specifies which modules should (or should not) be initialized when snmptrapd starts up. If the comma-separated <i>INITLIST</i> is preceded with a '-', it is the list of modules that should <i>not</i> be started. Otherwise this is the list of the <i>only</i> modules that should be started. <p>To get a list of compiled modules, run snmptrapd with the arguments <i>-Dmib_init -H</i> (assuming debugging support has been compiled in).</p> </dd> 
<dt><b>-L[efos]</b></dt> 
<dd>Specify where logging output should be directed (standard error or output, to a file or via syslog). See LOGGING OPTIONS in <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> for details.</dd> 
<dt><b>-m</b> <i>MIBLIST</i></dt> 
<dd>Specifies a colon separated list of MIB modules to load for this application. This overrides the environment variable MIBS. See <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> for details.</dd> 
<dt><b>-M</b> <i>DIRLIST</i></dt> 
<dd>Specifies a colon separated list of directories to search for MIBs. This overrides the environment variable MIBDIRS. See <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> for details.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not attempt to translate source addresses of incoming packets into hostnames.</dd> 
<dt><b>-p</b><i> FILE</i></dt> 
<dd>Save the process ID of the trap daemon in <i>FILE</i>.</dd> 
<dt><b>-O</b><i> [abeEfnqQsStTuUvxX]</i></dt> 
<dd>Specifies how MIB objects and other output should be displayed. See the section <b>OUTPUT OPTIONS</b> in the <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> manual page for details.</dd> 
<dt><b>-t</b></dt> 
<dd>Do not log traps to syslog. This disables logging to syslog. This is useful if you want the snmptrapd application to <b>only</b> run traphandle hooks and not to log any traps to any location.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version information for the trap daemon and then exit.</dd> 
<dt><b>-x <i>ADDRESS</i></b></dt> 
<dd>Connect to the AgentX master agent on the specified address, rather than the default &quot;/var/agentx/master&quot;. See <i><a href="/docs/linux/man/8-snmpd/">snmpd</a>(8)</i> for details of the format of such addresses.</dd> 
<dt><b>-X</b></dt> 
<dd>Do not connect to a AgentX master agent</dd> 
<dt><b>--</b><i>name</i><b>=&quot;value&quot;</b></dt> 
<dd>Allows one to specify any token (&quot;name&quot;) supported in the <i>snmptrapd.conf</i> file and sets its value to &quot;value&quot;. Overrides the corresponding token in the <i>snmptrapd.conf</i> file. See <i><a href="/docs/linux/man/5-snmptrapd-conf/">snmptrapd.conf</a>(5)</i> for the full list of tokens.</dd>
</dl> <h2>FORMAT SPECIFICATIONS</h2>
<p><b>snmptrapd</b> interprets format strings similarly to <i><a href="/docs/linux/man/3-printf/">printf</a>(3)</i>. It understands the following formatting sequences:</p> <dl> 
<dt><b>%%</b></dt> 
<dd>a literal %</dd> 
<dt><b>%a</b></dt> 
<dd>the contents of the agent-addr field of the PDU (v1 TRAPs only)</dd> 
<dt><b>%A</b></dt> 
<dd>the hostname corresponding to the contents of the agent-addr field of the PDU, if available, otherwise the contents of the agent-addr field of the PDU (v1 TRAPs only).</dd> 
<dt><b>%b</b></dt> 
<dd>PDU transport address (Note: this is not necessarily an IPv4 address). <br/> Something like &quot;[UDP: [172.16.10.12]:23456-&gt;[10.150.0.8]]&quot;</dd> 
<dt><b>%B</b></dt> 
<dd>PDU source hostname if available, otherwise PDU source address (see note above)</dd> 
<dt><b>%E</b></dt> 
<dd>SNMPv3 context engine id</dd> 
<dt><b>%h</b></dt> 
<dd>current hour on the local system</dd> 
<dt><b>%H</b></dt> 
<dd>the hour field from the <i>sysUpTime.0</i> varbind</dd> 
<dt><b>%j</b></dt> 
<dd>current minute on the local system</dd> 
<dt><b>%J</b></dt> 
<dd>the minute field from the <i>sysUpTime.0</i> varbind</dd> 
<dt><b>%k</b></dt> 
<dd>current second on the local system</dd> 
<dt><b>%K</b></dt> 
<dd>the seconds field from the <i>sysUpTime.0</i> varbind</dd> 
<dt><b>%l</b></dt> 
<dd>current day of month on the local system</dd> 
<dt><b>%L</b></dt> 
<dd>the day of month field from the <i>sysUpTime.0</i> varbind</dd> 
<dt><b>%m</b></dt> 
<dd>current (numeric) month on the local system</dd> 
<dt><b>%M</b></dt> 
<dd>the numeric month field from the <i>sysUpTime.0</i> varbind</dd> 
<dt><b>%N</b></dt> 
<dd>enterprise string</dd> 
<dt><b>%P</b></dt> 
<dd>security information from the PDU (community name for v1/v2c, user and context for v3)</dd> 
<dt><b>%q</b></dt> 
<dd>trap sub-type (numeric, in decimal)</dd> 
<dt><b>%s</b></dt> 
<dd>SNMP version number (0: v1, 1: v2c, 2: v3)</dd> 
<dt><b>%S</b></dt> 
<dd>SNMPv3 security model version number</dd> 
<dt><b>%t</b></dt> 
<dd>decimal number of seconds since the operating system epoch (as returned by <i><a href="/docs/linux/man/2-time/">time</a>(2)</i>)</dd> 
<dt><b>%T</b></dt> 
<dd>the value of the <i>sysUpTime.0</i> varbind in seconds</dd> 
<dt><b>%u</b></dt> 
<dd>SNMPv3 security name, or v1/v2c community name</dd> 
<dt><b>%v</b></dt> 
<dd>list of variable-bindings from the notification payload. These will be separated by a tab, or by a comma and a blank if the alternate form is requested See also %V</dd> 
<dt><b>%V</b></dt> 
<dd>specifies the variable-bindings separator. This takes a sequence of characters, up to the next % (to embed a % in the string, use \%)</dd> 
<dt><b>%w</b></dt> 
<dd>trap type (numeric, in decimal)</dd> 
<dt><b>%W</b></dt> 
<dd>trap description</dd> 
<dt><b>%y</b></dt> 
<dd>current year on the local system</dd> 
<dt><b>%Y</b></dt> 
<dd>the year field from the <i>sysUpTime.0</i> varbind</dd>
</dl> <p>In addition to these values, an optional field width and precision may also be specified , just as in <i><a href="/docs/linux/man/3-printf/">printf</a>(3)</i>, and a flag value. The following flags are supported:</p> <dl> 
<dt><b>-</b></dt> 
<dd>left justify</dd> 
<dt><b>0</b></dt> 
<dd>use leading zeros</dd> 
<dt><b>#</b></dt> 
<dd>use alternate form</dd>
</dl> <p>The &quot;use alternate form&quot; flag changes the behavior of various format string sequences:</p>
<dl> 
 
<dd>Time information will be displayed based on GMT (rather than the local timezone)</dd> 
 
<dd>The variable-bindings will be a comma-separated list (rather than a tab-separated one)</dd> 
 
<dd>The system uptime will be broken down into a human-meaningful format (rather than being a simple integer)</dd>
</dl> <h3>Examples:</h3>
<p>To get a message like &quot;14:03 TRAP3.1 from humpty.ucd.edu&quot; you could use something like this:</p>
 <pre>snmptrapd -P -F &quot;%02.2h:%02.2j TRAP%w.%q from %A\n&quot;</pre> <p>If you want the same thing but in GMT rather than local time, use</p>
 <pre>snmptrapd -P -F &quot;%#02.2h:%#02.2j TRAP%w.%q from %A\n&quot;</pre> <h2>LISTENING ADDRESSES</h2>
<p>By default, <b>snmptrapd</b> listens for incoming SNMP TRAP and INFORM packets on UDP port 162 on all IPv4 interfaces. However, it is possible to modify this behaviour by specifying one or more listening addresses as arguments to <b>snmptrapd</b>. See the <i><a href="/docs/linux/man/8-snmpd/">snmpd</a>(8)</i> manual page for more information about the format of listening addresses.</p> <h2>NOTIFICATION-LOG-MIB SUPPORT</h2>
<p>As of net-snmp 5.0, the snmptrapd application supports the NOTIFICATION-LOG-MIB. It does this by opening an AgentX subagent connection to the master snmpd agent and registering the notification log tables. As long as the snmpd application is started first, it will attach itself to it and thus you should be able to view the last recorded notifications via the nlmLogTable and nlmLogVariableTable. See the snmptrapd.conf file and the &quot;doNotRetainNotificationLogs&quot; token for turning off this support. See the NOTIFICATION-LOG-MIB for more details about the MIB itself.</p> <h2>EXTENSIBILITY AND CONFIGURATION</h2>
<p>See the <i><a href="/docs/linux/man/5-snmptrapd-conf/">snmptrapd.conf</a>(5)</i> manual page.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1), <a href="/docs/linux/man/8-snmpd/">snmpd</a>(8), <a href="/docs/linux/man/3-printf/">printf</a>(3), <a href="/docs/linux/man/5-snmptrapd-conf/">snmptrapd.conf</a>(5), syslog(8), <a href="/docs/linux/man/1-traptoemail/">traptoemail</a>(1), <a href="/docs/linux/man/5-variables/">variables</a>(5)</p>
