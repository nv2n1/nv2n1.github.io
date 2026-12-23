---

title: "nmblookup(1)"
name: "nmblookup"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nmblookup/"
description: "nmblookup – NetBIOS over TCP/IP client used to lookup NetBIOS names"
---

<p>nmblookup – NetBIOS over TCP/IP client used to lookup NetBIOS names</p> <h2>SYNOPSIS</h2>
<pre><code>nmblookup [-M|--master-browser] [--recursion] [-S|--status]
    [-r|--root-port] [-A|--lookup-by-ip] [-B|--broadcast=BROADCAST-ADDRESS]
    [-U|--unicast=UNICAST-ADDRESS] [-T|--translate] [-f|--flags] [-?|--help]
    [--usage] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout]
    [--configfile=CONFIGFILE] [--option=name=value]
    [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full]
    [-R|--name-resolve=NAME-RESOLVE-ORDER] [-O|--socket-options=SOCKETOPTIONS]
    [-m|--max-protocol=MAXPROTOCOL] [-n|--netbiosname=NETBIOSNAME]
    [--netbios-scope=SCOPE] [-W|--workgroup=WORKGROUP] [--realm=REALM]
  {name}</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>nmblookup is used to query NetBIOS names and map them to IP addresses in a network using NetBIOS over TCP/IP queries. The options allow the name queries to be directed at a particular IP broadcast area or to a particular machine. All queries are done over UDP.</p> <h2>OPTIONS</h2>
<p>-M|--master-browser</p>
<p>Searches for a master browser by looking up the NetBIOS <i>name</i> with a type of <b>0x1d</b>. If <i> name</i> is &quot;-&quot; then it does a lookup on the special name <b>__MSBROWSE__</b>. Please note that in order to use the name &quot;-&quot;, you need to make sure &quot;-&quot; isn't parsed as an argument, e.g. use : <b>nmblookup -M -- -</b>.</p>
<p>--recursion</p>
<p>Set the recursion desired bit in the packet to do a recursive lookup. This is used when sending a name query to a machine running a WINS server and the user wishes to query the names in the WINS server. If this bit is unset the normal (broadcast responding) NetBIOS processing code on a machine is used instead. See RFC1001, RFC1002 for details.</p>
<p>-S|--status</p>
<p>Once the name query has returned an IP address then do a node status query as well. A node status query returns the NetBIOS names registered by a host.</p>
<p>-r|--root-port</p>
<p>Try and bind to UDP port 137 to send and receive UDP datagrams. The reason for this option is a bug in Windows 95 where it ignores the source port of the requesting packet and only replies to UDP port 137. Unfortunately, on most UNIX systems root privilege is needed to bind to this port, and in addition, if the <b><a href="/docs/linux/man/8-nmbd/">nmbd</a></b>(8) daemon is running on this machine it also binds to this port.</p>
<p>-A|--lookup-by-ip</p>
<p>Interpret <i>name</i> as an IP Address and do a node status query on this address.</p>
<p>-B|--broadcast &lt;broadcast address&gt;</p>
<p>Send the query to the given broadcast address. Without this option the default behavior of nmblookup is to send the query to the broadcast address of the network interfaces as either auto-detected or defined in the <i>interfaces</i> parameter of the <b>smb.conf</b>(5) file.</p>
<p>-U|--unicast &lt;unicast address&gt;</p>
<p>Do a unicast query to the specified address or host <i>unicast address</i>. This option (along with the <i>-R</i> option) is needed to query a WINS server.</p>
<p>-T|--translate</p>
<p>This causes any IP addresses found in the lookup to be looked up via a reverse DNS lookup into a DNS name, and printed out before each</p><p><i>IP address .... NetBIOS name</i></p>
<p>pair that is the normal output.</p> <p>-f|--flags</p>
<p>Show which flags apply to the name that has been looked up. Possible answers are zero or more of: Response, Authoritative, Truncated, Recursion_Desired, Recursion_Available, Broadcast.</p>
<p>name</p>
<p>This is the NetBIOS name being queried. Depending upon the previous options this may be a NetBIOS name or IP address. If a NetBIOS name then the different name types may be specified by appending '#&lt;type&gt;' to the name. This name may also be '*', which will return all registered names within a broadcast area.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 1 for client applications.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default all clients are logging to STDERR.</p>
<p>--configfile=&lt;configuration file&gt;</p>
<p>The file specified contains the configuration details required by the client. The information in this file can be general for client and server or only provide client specific like options such as <b>client smb encrypt</b>. See /etc/samba/smb.conf for more information. The default configuration file name is determined at compile time.</p>
<p>--option=&lt;name&gt;=&lt;value&gt;</p>
<p>Set the <b>smb.conf</b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
<p>-l|--log-basename=logdirectory</p>
<p>Base directory name for log/debug files. The extension <b>&quot;.progname&quot;</b> will be appended (e.g. log.smbclient, log.smbd, etc...). The log file is never removed by the client.</p>
<p>--leak-report</p>
<p>Enable talloc leak reporting on exit.</p>
<p>--leak-report-full</p>
<p>Enable full talloc leak reporting on exit.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p>
<p>-R|--name-resolve=NAME-RESOLVE-ORDER</p>
<p>This option is used to determine what naming services and in what order to resolve host names to IP addresses. The option takes a space-separated string of different name resolution options. The best is to wrap the whole --name-resolve=NAME-RESOLVE-ORDER into quotes.</p><p>The options are: &quot;lmhosts&quot;, &quot;host&quot;, &quot;wins&quot; and &quot;bcast&quot;. They cause names to be resolved as follows:</p> 
<p>•<b>lmhosts</b>: Lookup an IP address in the Samba lmhosts file. If the line in lmhosts has no name type attached to the NetBIOS name (see the <b><a href="/docs/linux/man/5-lmhosts/">lmhosts</a></b>(5) for details) then any name type matches for lookup.</p>

<p>•<b>host</b>: Do a standard host name to IP address resolution, using the system /etc/hosts, NIS, or DNS lookups. This method of name resolution is operating system dependent, for instance on IRIX or Solaris this may be controlled by the /etc/nsswitch.conf file). Note that this method is only used if the NetBIOS name type being queried is the 0x20 (server) name type, otherwise it is ignored.</p>

<p>•<b>wins</b>: Query a name with the IP address listed in the <i>wins server</i> parameter. If no WINS server has been specified this method will be ignored.</p>

<p>•<b>bcast</b>: Do a broadcast on each of the known local interfaces listed in the <i>interfaces</i> parameter. This is the least reliable of the name resolution methods as it depends on the target host being on a locally connected subnet.</p>

<p>If this parameter is not set then the name resolve order defined in the /etc/samba/smb.conf file parameter (<b>name resolve order</b>) will be used.</p><p>The default order is lmhosts, host, wins, bcast. Without this parameter or any entry in the <b>name resolve order</b> parameter of the /etc/samba/smb.conf file, the name resolution methods will be attempted in this order.</p> <p>-O|--socket-options=SOCKETOPTIONS</p>
<p>TCP socket options to set on the client socket. See the socket options parameter in the /etc/samba/smb.conf manual page for the list of valid options.</p>
<p>-m|--max-protocol=MAXPROTOCOL</p>
<p>The value of the parameter (a string) is the highest protocol level that will be supported by the client.</p><p>Note that specifying this parameter here will override the <b>client max protocol</b> parameter in the /etc/samba/smb.conf file.</p> <p>-n|--netbiosname=NETBIOSNAME</p>
<p>This option allows you to override the NetBIOS name that Samba uses for itself. This is identical to setting the <b>netbios name</b> parameter in the /etc/samba/smb.conf file. However, a command line setting will take precedence over settings in /etc/samba/smb.conf.</p>
<p>--netbios-scope=SCOPE</p>
<p>This specifies a NetBIOS scope that nmblookup will use to communicate with when generating NetBIOS names. For details on the use of NetBIOS scopes, see rfc1001.txt and rfc1002.txt. NetBIOS scopes are <i>very</i> rarely used, only set this parameter if you are the system administrator in charge of all the NetBIOS systems you communicate with.</p>
<p>-W|--workgroup=WORKGROUP</p>
<p>Set the SMB domain of the username. This overrides the default domain which is the domain defined in smb.conf. If the domain specified is the same as the servers NetBIOS name, it causes the client to log on using the servers local SAM (as opposed to the Domain SAM).</p><p>Note that specifying this parameter here will override the <b>workgroup</b> parameter in the /etc/samba/smb.conf file.</p> <p>-r|--realm=REALM</p>
<p>Set the realm for the domain.</p><p>Note that specifying this parameter here will override the <b>realm</b> parameter in the /etc/samba/smb.conf file.</p> <p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p> <h2>EXAMPLES</h2>
<p>nmblookup can be used to query a WINS server (in the same way nslookup is used to query DNS servers). To query a WINS server, nmblookup must be called like this:</p>
<p>nmblookup -U server -R 'name'</p>
<p>For example, running :</p>
<p>nmblookup -U samba.org -R 'IRIX#1B'</p>
<p>would query the WINS server samba.org for the domain master browser (1B name type) for the IRIX workgroup.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nmbd/">nmbd</a></b>(8), <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7), and <b>smb.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
