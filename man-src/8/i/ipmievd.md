---
title: "ipmievd(8)"
name: "ipmievd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipmievd/"
description: "ipmievd – IPMI event daemon for sending events to syslog"
---

<p>ipmievd – IPMI event daemon for sending events to syslog</p> <h2>SYNOPSIS</h2>
<p>ipmievd [-c|-h|-d N|-v|-V] -I open &lt;open | sel&gt; [&lt;option&gt;]</p><p>ipmievd [-c|-h|-v|-V] -I lan -H &lt;hostname&gt; [-p &lt;port&gt;] [-U &lt;username&gt;] [-A &lt;authtype&gt;] [-L &lt;privlvl&gt;] [-a|-E|-P|-f &lt;password&gt;] [-o &lt;oemtype&gt;] [-O &lt;sel oem&gt;] sel [&lt;option&gt;]</p><p>ipmievd [-c|-h|-v|-V] -I lanplus -H &lt;hostname&gt; [-p &lt;port&gt;] [-U &lt;username&gt;] [-L &lt;privlvl&gt;] [-a|-E|-P|-f &lt;password&gt;] [-o &lt;oemtype&gt;] [-O &lt;sel oem&gt;] [-C &lt;ciphersuite&gt;] sel [&lt;option&gt;]</p><h2>DESCRIPTION</h2>
<p><b>ipmievd</b> is a daemon which will listen for events from the BMC that are being sent to the SEL and also log those messages to syslog. It is able to run in one of two modes: either using the Event Message Buffer and asynchronous event notification from the OpenIPMI kernel driver or actively polling the contents of the SEL for new events. Upon receipt of an event via either mechanism it will be logged to syslog with the <i>LOG_LOCAL4</i> facility.</p>
<p>It is based on the <b>ipmitool</b> utility and shares the same IPMI interface support and session setup options. Please see the <b>ipmitool</b> manpage for more information on supported IPMI interfaces.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Prompt for the remote server password.</dd> 
<dt><b>-A</b> &lt;<i>authtype</i>&gt;</dt> 
<dd>Specify an authentication type to use during IPMIv1.5 <i>lan</i> session activation. Supported types are NONE, PASSWORD, MD2, MD5, or OEM.</dd> 
<dt><b>-c</b></dt> 
<dd>Present output in CSV (comma separated variable) format. This is not available with all commands.</dd> 
<dt><b>-C</b> &lt;<i>ciphersuite</i>&gt;</dt> 
<dd>The remote server authentication, integrity, and encryption algorithms to use for IPMIv2 <i>lanplus</i> connections. See table 22-19 in the IPMIv2 specification. The default is 3 which specifies RAKP-HMAC-SHA1 authentication, HMAC-SHA1-96 integrity, and AES-CBC-128 encryption algorithms.</dd> 
<dt><b>-E</b></dt> 
<dd>The remote server password is specified by the environment variable <i>IPMI_PASSWORD</i>.</dd> 
<dt><b>-f</b> &lt;<i>password_file</i>&gt;</dt> 
<dd>Specifies a file containing the remote server password. If this option is absent, or if password_file is empty, the password will default to NULL.</dd> 
<dt><b>-h</b></dt> 
<dd>Get basic usage help from the command line.</dd> 
<dt><b>-H</b> &lt;<i>address</i>&gt;</dt> 
<dd>Remote server address, can be IP address or hostname. This option is required for <i>lan</i> and <i>lanplus</i> interfaces.</dd> 
<dt><b>-I</b> &lt;<i>interface</i>&gt;</dt> 
<dd>Selects IPMI interface to use. Supported interfaces that are compiled in are visible in the usage help output.</dd> 
<dt><b>-L</b> &lt;<i>privlvl</i>&gt;</dt> 
<dd>Force session privilege level. Can be CALLBACK, USER, OPERATOR, ADMIN. Default is ADMIN.</dd> 
<dt><b>-m</b> &lt;<i>local_address</i>&gt;</dt> 
<dd>Set the local IPMB address. The default is 0x20 and there should be no need to change it for normal operation.</dd> 
<dt><b>-o</b> &lt;<i>oemtype</i>&gt;</dt> 
<dd>Select OEM type to support. This usually involves minor hacks in place in the code to work around quirks in various BMCs from various manufacturers. Use <i>-o list</i> to see a list of current supported OEM types.</dd> 
<dt><b>-O</b> &lt;<i>sel oem</i>&gt;</dt> 
<dd>Open selected file and read OEM SEL event descriptions to be used during SEL listings. See examples in contrib dir for file format.</dd> 
<dt><b>-p</b> &lt;<i>port</i>&gt;</dt> 
<dd>Remote server UDP port to connect to. Default is 623.</dd> 
<dt><b>-P</b> &lt;<i>password</i>&gt;</dt> 
<dd>Remote server password is specified on the command line. If supported it will be obscured in the process list. <b>Note!</b> Specifying the password as a command line option is not recommended.</dd> 
<dt><b>-S</b> &lt;<i>sdr_cache_file</i>&gt;</dt> 
<dd>Use local file for remote SDR cache. Using a local SDR cache can drastically increase performance for commands that require knowledge of the entire SDR to perform their function.</dd> 
<dt><b>-t</b> &lt;<i>target_address</i>&gt;</dt> 
<dd>Bridge IPMI requests to the remote target address.</dd> 
<dt><b>-U</b> &lt;<i>username</i>&gt;</dt> 
<dd>Remote server username, default is NULL user.</dd> 
<dt><b>-d </b><i>N</i><b></b></dt> 
<dd>Use device number N to specify the /dev/ipmiN (or /dev/ipmi/N or /dev/ipmidev/N) device to use for in-band BMC communication. Used to target a specific BMC on a multi-node, multi-BMC system through the ipmi device driver interface. Default is 0.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbose output level. This option may be specified multiple times to increase the level of debug output. If given three times you will get hexdumps of all incoming and outgoing packets.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.  </dd>
</dl>
<p>If no password method is specified then ipmievd will prompt the user for a password. If no password is entered at the prompt, the remote server password will default to NULL.</p> <h2>COMMANDS</h2>
<dl> 
<dt><i>help</i></dt> 
<dd>This can be used to get command-line help. It may also be placed at the end of commands to get option usage help. <p>&gt; ipmievd help <br/> Commands: <br/> open Use OpenIPMI for asynchronous notification of events <br/> sel Poll SEL for notification of events</p>  </dd> 
<dt><i>open</i></dt> 
<dd>This command starts ipmievd with the OpenIPMI event watching mechanism which relies on the Event Message Buffer feature of IPMI. This requires a properly installed and configured OpenIPMI driver on Linux and is only valid to be run through the <i>open</i> interface. See the <b>ipmitool</b> manpage and associated documentation for more information on setting up the OpenIPMI driver. <p><b>Note</b>: Some BMC do not support the Event Message Buffer required for this command. Other BMCs claim to support it but do not actually deliver events to it. If this is the case please use the <i>sel</i> method.</p>  </dd>
</dl> <dl> 
<dt><i>daemon</i></dt> 
<dd>Launch process as a daemon and reparent to init process. All messages will be sent to syslog. This is the default action.</dd> 
<dt><i>nodaemon</i></dt> 
<dd>Do NOT become a daemon, instead log all messages to stderr.</dd> 
<dt><i>pidfile</i>=&lt;<b>filename</b>&gt;</dt> 
<dd>Save process ID to this file when in daemon mode. Defaults to /run/ipmievd.pid<i>N</i> (where <i>N</i> is the ipmi device number -- defaults to 0).</dd>
</dl> 
<dl> 
<dt><i>sel</i></dt> 
<dd>This command starts ipmievd with the SEL Polling event watching mechanism. This will poll the SEL periodically to determine if new events have been logged. This command should work with all BMCs and is capable of using the LAN interface as well to monitor a remote system and log its events to a local syslog.  </dd>
</dl> <dl> 
<dt><i>daemon</i></dt> 
<dd>Launch process as a daemon and reparent to init process. All messages will be sent to syslog. This is the default action.</dd> 
<dt><i>nodaemon</i></dt> 
<dd>Do NOT become a daemon, instead log all messages to stderr.</dd> 
<dt><i>pidfile</i>=&lt;<b>filename</b>&gt;</dt> 
<dd>Save process ID to this file when in daemon mode. Defaults to /run/ipmievd.pid<i>N</i> (where <i>N</i> is the ipmi device number -- defaults to 0).</dd> 
<dt><i>timeout</i>=&lt;<b>seconds</b>&gt;</dt> 
<dd>Time between checks for SEL polling method. Default is 10 seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><i>Example 1</i>: Daemon process watching OpenIPMI for events</dt> 
<dd> <p>&gt; ipmievd -I open open daemon</p> </dd> 
<dt><i>Example 2</i>: Local non-daemon process checking remote SEL every 30 seconds</dt> 
<dd> <p>&gt; ipmievd -I lan -H 1.2.3.4 -f passfile sel nodaemon timeout=30 <br/> Reading Sensors... <br/> Waiting for Events...</p>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/misc/enterprise-numbers.txt</b></dt> 
<dd>system IANA PEN registry taken from https://www.iana.org/assignments/enterprise-numbers.txt</dd> 
<dt><b>~/.local/usr/share/misc/enterprise-numbers.txt</b></dt> 
<dd>user's override for the system IANA PEN registry, this file if it exists is loaded instead of the system registry (see above).  </dd>
</dl> <h2>AUTHOR</h2>
<p>Duncan Laurie &lt;duncan@iceblink.org&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>IPMItool Homepage</dt> 
<dd>http://ipmitool.sourceforge.net</dd> 
<dt>Intelligent Platform Management Interface Specification</dt> 
<dd>http://www.intel.com/design/servers/ipmi</dd> 
<dt>OpenIPMI Homepage</dt> 
<dd>http://openipmi.sourceforge.net</dd>
</dl>
