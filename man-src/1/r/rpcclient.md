---

title: "rpcclient(1)"
name: "rpcclient"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpcclient/"
description: "rpcclient – tool for executing client side MS-RPC functions"
---

<p>rpcclient – tool for executing client side MS-RPC functions</p> <h2>SYNOPSIS</h2>
<pre><code>rpcclient [-c|--command=COMMANDS] [-I|--dest-ip=IP] [-p|--port=PORT] [-?|--help] [--usage] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout] [--configfile=CONFIGFILE] [--option=name=value] [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full] [-R|--name-resolve=NAME-RESOLVE-ORDER] [-O|--socket-options=SOCKETOPTIONS] [-m|--max-protocol=MAXPROTOCOL] [-n|--netbiosname=NETBIOSNAME] [--netbios-scope=SCOPE] [-W|--workgroup=WORKGROUP] [--realm=REALM] [-U|--user=[DOMAIN/]USERNAME[%PASSWORD]] [-N|--no-pass] [--password=STRING] [--pw-nt-hash] [-A|--authentication-file=FILE] [-P|--machine-pass] [--simple-bind-dn=DN] [--use-kerberos=desired|required|off] [--use-krb5-ccache=CCACHE] [--use-winbind-ccache] [--client-protection=sign|encrypt|off] [-V|--version] {BINDING-STRING|HOST}</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>rpcclient is a utility initially developed to test MS-RPC functionality in Samba itself. It has undergone several stages of development and stability. Many system administrators have now written scripts around it to manage Windows NT clients from their UNIX workstation.</p> <h2>OPTIONS</h2>
<p>BINDING-STRING|HOST</p>
<p>When connecting to a dcerpc service you need to specify a binding string.</p><p>The format is:</p>
<p>TRANSPORT:host[options]</p>
<p>where TRANSPORT is either ncacn_np (named pipes) for SMB or ncacn_ip_tcp for DCERPC over TCP/IP.</p>
<p>&quot;host&quot; is an IP or hostname or netbios name. If the binding string identifies the server side of an endpoint, &quot;host&quot; may be an empty string. See below for more details.</p>
<p>&quot;options&quot; can include a SMB pipe name if using the ncacn_np transport or a TCP port number if using the ncacn_ip_tcp transport, otherwise they will be auto-determined.</p>
<p>Examples:</p> 
<p>•<i>ncacn_ip_tcp:samba.example.com[1024]</i></p>

<p>•<i>ncacn_ip_tcp:samba.example.com[sign,seal,krb5]</i></p>

<p>•<i>ncacn_ip_tcp:samba.example.com[sign,spnego]</i></p>

<p>•<i>ncacn_np:samba.example.com</i></p>

<p>•<i>ncacn_np:samba.example.com[samr]</i></p>

<p>•<i>ncacn_np:samba.example.com[samr,sign,print]</i></p>

<p>•<i>ncalrpc:/path/to/unix/socket</i></p>

<p>•<i>//SAMBA</i></p>

<p>The supported transports are:</p>

<p>•<i>ncacn_np</i> - Connect using named pipes</p>

<p>•<i>ncacn_ip_tcp</i> - Connect over TCP/IP</p>

<p>•<i>ncalrpc</i> - Connect over local RPC (unix sockets)</p>

<p>The supported options are:</p>

<p>•<i>sign</i> - Use RPC integrity authentication level</p>

<p>•<i>seal</i> - Enable RPC privacy (encryption) authentication level</p>

<p>•<i>connect</i> - Use RPC connect level authentication (auth, but no sign or seal)</p>

<p>•<i>packet</i> - Use RPC packet authentication level</p>

<p>•<i>spnego</i> - Use SPNEGO instead of NTLMSSP authentication</p>

<p>•<i>ntlm</i> - Use plain NTLM instead of SPNEGO or NTLMSSP</p>

<p>•<i>krb5</i> - Use Kerberos instead of NTLMSSP authentication</p>

<p>•<i>schannel</i> - Create a schannel connection</p>

<p>•<i>smb1</i> - Use SMB1 for named pipes</p>

<p>•<i>smb2</i> - Use SMB2/3 for named pipes</p>

<p>•<i>validate</i> - Enable the NDR validator</p>

<p>•<i>print</i> - Enable debug output of packets</p>

<p>•<i>padcheck</i> - Check reply data for non-zero pad bytes</p>

<p>•<i>bigendian</i> - Use big endian for RPC</p>

<p>•<i>ndr64</i> - Use NDR64 for RPC</p>
 <p>-c|--command=&lt;command string&gt;</p>
<p>Execute semicolon separated commands (listed below)</p>
<p>-I|--dest-ip IP-address</p>
<p><i>IP address</i> is the address of the server to connect to. It should be specified in standard &quot;a.b.c.d&quot; notation.</p><p>Normally the client would attempt to locate a named SMB/CIFS server by looking it up via the NetBIOS name resolution mechanism described above in the <i>name resolve order</i> parameter above. Using this parameter will force the client to assume that the server is on the machine with the specified IP address and the NetBIOS name component of the resource being connected to will be ignored.</p>
<p>There is no default for this parameter. If not supplied, it will be determined automatically by the client as described above.</p> <p>-p|--port port</p>
<p>This number is the TCP port number that will be used when making connections to the server. The standard (well-known) TCP port number for an SMB/CIFS server is 139, which is the default.</p>
<p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 1 for client applications.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default all clients are logging to STDERR.</p>
<p>--configfile=&lt;configuration file&gt;</p>
<p>The file specified contains the configuration details required by the client. The information in this file can be general for client and server or only provide client specific like options such as <b>client smb encrypt</b>. See /etc/samba/smb.conf for more information. The default configuration file name is determined at compile time.</p>
<p>--option=&lt;name&gt;=&lt;value&gt;</p>
<p>Set the <b><a href="/docs/linux/man/5-smb-conf/">smb.conf</a></b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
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
<p>Set the realm for the domain.</p><p>Note that specifying this parameter here will override the <b>realm</b> parameter in the /etc/samba/smb.conf file.</p> <p>-U|--user=[DOMAIN\]USERNAME[%PASSWORD]</p>
<p>Sets the SMB username or username and password.</p><p>If %PASSWORD is not specified, the user will be prompted. The client will first check the <b>USER</b> environment variable (which is also permitted to also contain the password separated by a %), then the <b>LOGNAME</b> variable (which is not permitted to contain a password) and if either exists, the value is used. If these environmental variables are not found, the username found in a Kerberos Credentials cache may be used.</p>
<p>A third option is to use a credentials file which contains the plaintext of the username and password. This option is mainly provided for scripts where the admin does not wish to pass the credentials on the command line or via environment variables. If this method is used, make certain that the permissions on the file restrict access from unwanted users. See the <i>-A</i> for more details.</p>
<p>Be cautious about including passwords in scripts or passing user-supplied values onto the command line. For security it is better to let the Samba client tool ask for the password if needed, or obtain the password once with kinit.</p>
<p>While Samba will attempt to scrub the password from the process title (as seen in ps), this is after startup and so is subject to a race.</p> <p>-N|--no-pass</p>
<p>If specified, this parameter suppresses the normal password prompt from the client to the user. This is useful when accessing a service that does not require a password.</p><p>Unless a password is specified on the command line or this parameter is specified, the client will request a password.</p>
<p>If a password is specified on the command line and this option is also defined the password on the command line will be silently ignored and no password will be used.</p> <p>--password</p>
<p>Specify the password on the commandline.</p><p>Be cautious about including passwords in scripts or passing user-supplied values onto the command line. For security it is better to let the Samba client tool ask for the password if needed, or obtain the password once with kinit.</p>
<p>If --password is not specified, the tool will check the <b>PASSWD</b> environment variable, followed by <b>PASSWD_FD</b> which is expected to contain an open file descriptor (FD) number.</p>
<p>Finally it will check <b>PASSWD_FILE</b> (containing a file path to be opened). The file should only contain the password. Make certain that the permissions on the file restrict access from unwanted users!</p>
<p>While Samba will attempt to scrub the password from the process title (as seen in ps), this is after startup and so is subject to a race.</p> <p>--pw-nt-hash</p>
<p>The supplied password is the NT hash.</p>
<p>-A|--authentication-file=filename</p>
<p>This option allows you to specify a file from which to read the username and password used in the connection. The format of the file is:</p> <pre>				username = &lt;value&gt;
				password = &lt;value&gt;
				domain   = &lt;value&gt;
			</pre> <p>Make certain that the permissions on the file restrict access from unwanted users!</p> <p>-P|--machine-pass</p>
<p>Use stored machine account password.</p>
<p>--simple-bind-dn=DN</p>
<p>DN to use for a simple bind.</p>
<p>--use-kerberos=desired|required|off</p>
<p>This parameter determines whether Samba client tools will try to authenticate using Kerberos. For Kerberos authentication you should use DNS names instead of IP addresses when connecting to a service. By default Samba client tools will try to use the default Kerberos credential cache (ccache). In case the ccache does not exist or -U|--user option was specified, clients will ask to enter a password and will obtain a Kerberos ticket (kinit) for you. If you want to use an alternative Kerberos credentical cache, use the --use-krb5-ccache option.</p><p>Note that specifying this parameter here will override the <b>client use kerberos</b> parameter in the /etc/samba/smb.conf file.</p> <p>--use-krb5-ccache=CCACHE</p>
<p>Specifies the credential cache location for Kerberos authentication.</p><p>This will enforce --use-kerberos=required.</p> <p>--use-winbind-ccache</p>
<p>Try to use the credential cache by winbind.</p>
<p>--client-protection=sign|encrypt|off</p>
<p>Sets the connection protection the client tool should use.</p><p>Note that specifying this parameter here will override the <b>client protection</b> parameter in the /etc/samba/smb.conf file.</p>
<p>In case you need more fine grained control you can use: --option=clientsmbencrypt=OPTION, --option=clientipcsigning=OPTION, --option=clientsigning=OPTION.</p> <h2>COMMANDS</h2> <h3>LSARPC</h3>
<p>lsaquery</p>
<p>Query info policy</p>
<p>lookupsids</p>
<p>Convert SIDs to names</p>
<p>lookupsids3</p>
<p>Convert SIDs to names</p>
<p>lookupsids_level</p>
<p>Convert SIDs to names</p>
<p>lookupnames</p>
<p>Convert names to SIDs</p>
<p>lookupnames4</p>
<p>Convert names to SIDs</p>
<p>lookupnames_level</p>
<p>Convert names to SIDs</p>
<p>enumtrust</p>
<p>Enumerate trusted domains</p>
<p>enumprivs</p>
<p>Enumerate privileges</p>
<p>getdispname</p>
<p>Get the privilege name</p>
<p>lsaenumsid</p>
<p>Enumerate the LSA SIDS</p>
<p>lsacreateaccount</p>
<p>Create a new lsa account</p>
<p>lsaenumprivsaccount</p>
<p>Enumerate the privileges of an SID</p>
<p>lsaenumacctrights</p>
<p>Enumerate the rights of an SID</p>
<p>lsaaddpriv</p>
<p>Assign a privilege to a SID</p>
<p>lsadelpriv</p>
<p>Revoke a privilege from a SID</p>
<p>lsaaddacctrights</p>
<p>Add rights to an account</p>
<p>lsaremoveacctrights</p>
<p>Remove rights from an account</p>
<p>lsalookupprivvalue</p>
<p>Get a privilege value given its name</p>
<p>lsaquerysecobj</p>
<p>Query LSA security object</p>
<p>lsaquerytrustdominfo</p>
<p>Query LSA trusted domains info (given a SID)</p>
<p>lsaquerytrustdominfobyname</p>
<p>Query LSA trusted domains info (given a name), only works for Windows &gt; 2k</p>
<p>lsaquerytrustdominfobysid</p>
<p>Query LSA trusted domains info (given a SID)</p>
<p>lsasettrustdominfo</p>
<p>Set LSA trusted domain info</p>
<p>getusername</p>
<p>Get username</p>
<p>createsecret</p>
<p>Create Secret</p>
<p>deletesecret</p>
<p>Delete Secret</p>
<p>querysecret</p>
<p>Query Secret</p>
<p>setsecret</p>
<p>Set Secret</p>
<p>retrieveprivatedata</p>
<p>Retrieve Private Data</p>
<p>storeprivatedata</p>
<p>Store Private Data</p>
<p>createtrustdom</p>
<p>Create Trusted Domain</p>
<p>deletetrustdom</p>
<p>Delete Trusted Domain</p> <h3>LSARPC-DS</h3>
<p>dsroledominfo</p>
<p>Get Primary Domain Information</p> <h3>DFS</h3>
<p>dfsversion</p>
<p>Query DFS support</p>
<p>dfsadd</p>
<p>Add a DFS share</p>
<p>dfsremove</p>
<p>Remove a DFS share</p>
<p>dfsgetinfo</p>
<p>Query DFS share info</p>
<p>dfsenum</p>
<p>Enumerate dfs shares</p>
<p>dfsenumex</p>
<p>Enumerate dfs shares</p> <h3>SHUTDOWN</h3>
<p>shutdowninit</p>
<p>syntax: shutdown [-m message]</p>
<p>shutdownabort</p>
<p>syntax: shutdownabort</p> <h3>SRVSVC</h3>
<p>srvinfo</p>
<p>Server query info</p>
<p>netshareenum</p>
<p>Enumerate shares</p>
<p>netshareenumall</p>
<p>Enumerate all shares</p>
<p>netsharegetinfo</p>
<p>Get Share Info</p>
<p>netsharesetinfo</p>
<p>Set Share Info</p>
<p>netsharesetdfsflags</p>
<p>Set DFS flags</p>
<p>netfileenum</p>
<p>Enumerate open files</p>
<p>netremotetod</p>
<p>Fetch remote time of day</p>
<p>netnamevalidate</p>
<p>Validate sharename</p>
<p>netfilegetsec</p>
<p>Get File security</p>
<p>netsessdel</p>
<p>Delete Session</p>
<p>netsessenum</p>
<p>Enumerate Sessions</p>
<p>netdiskenum</p>
<p>Enumerate Disks</p>
<p>netconnenum</p>
<p>Enumerate Connections</p>
<p>netshareadd</p>
<p>Add share</p>
<p>netsharedel</p>
<p>Delete share</p> <h3>SAMR</h3>
<p>queryuser</p>
<p>Query user info</p>
<p>querygroup</p>
<p>Query group info</p>
<p>queryusergroups</p>
<p>Query user groups</p>
<p>queryuseraliases</p>
<p>Query user aliases</p>
<p>querygroupmem</p>
<p>Query group membership</p>
<p>queryaliasmem</p>
<p>Query alias membership</p>
<p>queryaliasinfo</p>
<p>Query alias info</p>
<p>deletealias</p>
<p>Delete an alias</p>
<p>querydispinfo</p>
<p>Query display info</p>
<p>querydispinfo2</p>
<p>Query display info</p>
<p>querydispinfo3</p>
<p>Query display info</p>
<p>querydominfo</p>
<p>Query domain info</p>
<p>enumdomusers</p>
<p>Enumerate domain users</p>
<p>enumdomgroups</p>
<p>Enumerate domain groups</p>
<p>enumalsgroups</p>
<p>Enumerate alias groups</p>
<p>enumdomains</p>
<p>Enumerate domains</p>
<p>createdomuser</p>
<p>Create domain user</p>
<p>createdomgroup</p>
<p>Create domain group</p>
<p>createdomalias</p>
<p>Create domain alias</p>
<p>samlookupnames</p>
<p>Look up names</p>
<p>samlookuprids</p>
<p>Look up names</p>
<p>deletedomgroup</p>
<p>Delete domain group</p>
<p>deletedomuser</p>
<p>Delete domain user</p>
<p>samquerysecobj</p>
<p>Query SAMR security object</p>
<p>getdompwinfo</p>
<p>Retrieve domain password info</p>
<p>getusrdompwinfo</p>
<p>Retrieve user domain password info</p>
<p>lookupdomain</p>
<p>Lookup Domain Name</p>
<p>chgpasswd</p>
<p>Change user password</p>
<p>chgpasswd2</p>
<p>Change user password</p>
<p>chgpasswd3</p>
<p>Change user password (RC4 encrypted)</p>
<p>chgpasswd4</p>
<p>Change user password (AES encrypted)</p>
<p>getdispinfoidx</p>
<p>Get Display Information Index</p>
<p>setuserinfo</p>
<p>Set user info</p>
<p>setuserinfo2</p>
<p>Set user info2</p> <h3>SPOOLSS</h3>
<p>adddriver &lt;arch&gt; &lt;config&gt; [&lt;version&gt;]</p>
<p>Execute an AddPrinterDriver() RPC to install the printer driver information on the server. Note that the driver files should already exist in the directory returned by getdriverdir. Possible values for <i>arch</i> are the same as those for the getdriverdir command. The <i>config</i> parameter is defined as follows:</p> <pre>Long Driver Name:\
Driver File Name:\
Data File Name:\
Config File Name:\
Help File Name:\
Language Monitor Name:\
Default Data Type:\
Comma Separated list of Files</pre> <p>Any empty fields should be enter as the string &quot;NULL&quot;.</p>
<p>Samba does not need to support the concept of Print Monitors since these only apply to local printers whose driver can make use of a bi-directional link for communication. This field should be &quot;NULL&quot;. On a remote NT print server, the Print Monitor for a driver must already be installed prior to adding the driver or else the RPC will fail.</p>
<p>The <i>version</i> parameter lets you specify the printer driver version number. If omitted, the default driver version for the specified architecture will be used. This option can be used to upload Windows 2000 (version 3) printer drivers.</p> <p>addprinter &lt;printername&gt; &lt;sharename&gt; &lt;drivername&gt; &lt;port&gt;</p>
<p>Add a printer on the remote server. This printer will be automatically shared. Be aware that the printer driver must already be installed on the server (see adddriver) and the <i>port</i>must be a valid port name (see enumports.</p>
<p>deldriver &lt;driver&gt;</p>
<p>Delete the specified printer driver for all architectures. This does not delete the actual driver files from the server, only the entry from the server's list of drivers.</p>
<p>deldriverex &lt;driver&gt; [architecture] [version] [flags]</p>
<p>Delete the specified printer driver and optionally files associated with the driver. You can limit this action to a specific architecture and a specific version. If no architecture is given, all driver files of that driver will be deleted. <i>flags</i> correspond to numeric DPD_* values, i.e. a value of 3 requests (DPD_DELETE_UNUSED_FILES | DPD_DELETE_SPECIFIC_VERSION).</p>
<p>enumdata</p>
<p>Enumerate all printer setting data stored on the server. On Windows NT clients, these values are stored in the registry, while Samba servers store them in the printers TDB. This command corresponds to the MS Platform SDK GetPrinterData() function (* This command is currently unimplemented).</p>
<p>enumdataex</p>
<p>Enumerate printer data for a key</p>
<p>enumkey</p>
<p>Enumerate printer keys</p>
<p>enumjobs &lt;printer&gt;</p>
<p>List the jobs and status of a given printer. This command corresponds to the MS Platform SDK EnumJobs() function</p>
<p>getjob</p>
<p>Get print job</p>
<p>setjob</p>
<p>Set print job</p>
<p>enumports [level]</p>
<p>Executes an EnumPorts() call using the specified info level. Currently only info levels 1 and 2 are supported.</p>
<p>enumdrivers [level]</p>
<p>Execute an EnumPrinterDrivers() call. This lists the various installed printer drivers for all architectures. Refer to the MS Platform SDK documentation for more details of the various flags and calling options. Currently supported info levels are 1, 2, and 3.</p>
<p>enumprinters [level]</p>
<p>Execute an EnumPrinters() call. This lists the various installed and share printers. Refer to the MS Platform SDK documentation for more details of the various flags and calling options. Currently supported info levels are 1, 2 and 5.</p>
<p>getdata &lt;printername&gt; &lt;valuename;&gt;</p>
<p>Retrieve the data for a given printer setting. See the enumdata command for more information. This command corresponds to the GetPrinterData() MS Platform SDK function.</p>
<p>getdataex</p>
<p>Get printer driver data with keyname</p>
<p>getdriver &lt;printername&gt;</p>
<p>Retrieve the printer driver information (such as driver file, config file, dependent files, etc...) for the given printer. This command corresponds to the GetPrinterDriver() MS Platform SDK function. Currently info level 1, 2, and 3 are supported.</p>
<p>getdriverdir &lt;arch&gt;</p>
<p>Execute a GetPrinterDriverDirectory() RPC to retrieve the SMB share name and subdirectory for storing printer driver files for a given architecture. Possible values for <i>arch</i> are &quot;Windows 4.0&quot; (for Windows 95/98), &quot;Windows NT x86&quot;, &quot;Windows NT PowerPC&quot;, &quot;Windows Alpha_AXP&quot;, and &quot;Windows NT R4000&quot;.</p>
<p>getdriverpackagepath</p>
<p>Get print driver package download directory</p>
<p>getprinter &lt;printername&gt;</p>
<p>Retrieve the current printer information. This command corresponds to the GetPrinter() MS Platform SDK function.</p>
<p>openprinter &lt;printername&gt;</p>
<p>Execute an OpenPrinterEx() and ClosePrinter() RPC against a given printer.</p>
<p>openprinter_ex &lt;printername&gt;</p>
<p>Open printer handle</p>
<p>setdriver &lt;printername&gt; &lt;drivername&gt;</p>
<p>Execute a SetPrinter() command to update the printer driver associated with an installed printer. The printer driver must already be correctly installed on the print server.</p><p>See also the enumprinters and enumdrivers commands for obtaining a list of of installed printers and drivers.</p> <p>getprintprocdir</p>
<p>Get print processor directory</p>
<p>addform</p>
<p>Add form</p>
<p>setform</p>
<p>Set form</p>
<p>getform</p>
<p>Get form</p>
<p>deleteform</p>
<p>Delete form</p>
<p>enumforms</p>
<p>Enumerate form</p>
<p>setprinter</p>
<p>Set printer comment</p>
<p>setprinterdata</p>
<p>Set REG_SZ printer data</p>
<p>setprintername &lt;printername&gt; &lt;newprintername&gt;</p>
<p>Set printer name</p>
<p>rffpcnex</p>
<p>Rffpcnex test</p>
<p>printercmp</p>
<p>Printer comparison test</p>
<p>enumprocs</p>
<p>Enumerate Print Processors</p>
<p>enumprocdatatypes</p>
<p>Enumerate Print Processor Data Types</p>
<p>enummonitors</p>
<p>Enumerate Print Monitors</p>
<p>createprinteric</p>
<p>Create Printer IC</p>
<p>playgdiscriptonprinteric</p>
<p>Create Printer IC</p>
<p>getcoreprinterdrivers</p>
<p>Get CorePrinterDriver</p>
<p>enumpermachineconnections</p>
<p>Enumerate Per Machine Connections</p>
<p>addpermachineconnection</p>
<p>Add Per Machine Connection</p>
<p>delpermachineconnection</p>
<p>Delete Per Machine Connection</p> <h3>NETLOGON</h3>
<p>logonctrl2</p>
<p>Logon Control 2</p>
<p>getanydcname</p>
<p>Get trusted DC name</p>
<p>getdcname</p>
<p>Get trusted PDC name</p>
<p>dsr_getdcname</p>
<p>Get trusted DC name</p>
<p>dsr_getdcnameex</p>
<p>Get trusted DC name</p>
<p>dsr_getdcnameex2</p>
<p>Get trusted DC name</p>
<p>dsr_getsitename</p>
<p>Get sitename</p>
<p>dsr_getforesttrustinfo</p>
<p>Get Forest Trust Info</p>
<p>logonctrl</p>
<p>Logon Control</p>
<p>samlogon</p>
<p>Sam Logon</p>
<p>change_trust_pw</p>
<p>Change Trust Account Password</p>
<p>gettrustrid</p>
<p>Get trust rid</p>
<p>dsr_enumtrustdom</p>
<p>Enumerate trusted domains</p>
<p>dsenumdomtrusts</p>
<p>Enumerate all trusted domains in an AD forest</p>
<p>deregisterdnsrecords</p>
<p>Deregister DNS records</p>
<p>netrenumtrusteddomains</p>
<p>Enumerate trusted domains</p>
<p>netrenumtrusteddomainsex</p>
<p>Enumerate trusted domains</p>
<p>getdcsitecoverage</p>
<p>Get the Site-Coverage from a DC</p>
<p>capabilities</p>
<p>Return Capabilities</p>
<p>logongetdomaininfo</p>
<p>Return LogonGetDomainInfo</p> <h3>FSRVP</h3>
<p>fss_is_path_sup</p>
<p>Check whether a share supports shadow-copy</p>
<p>fss_get_sup_version</p>
<p>Get supported FSRVP version from server</p>
<p>fss_create_expose</p>
<p>Request shadow-copy creation and exposure</p>
<p>fss_delete</p>
<p>Request shadow-copy share deletion</p>
<p>fss_has_shadow_copy</p>
<p>Check for an associated share shadow-copy</p>
<p>fss_get_mapping</p>
<p>Get shadow-copy share mapping information</p>
<p>fss_recovery_complete</p>
<p>Flag read-write snapshot as recovery complete,</p> <h3>CLUSAPI</h3>
<p>clusapi_open_cluster</p>
<p>Open cluster</p>
<p>clusapi_get_cluster_name</p>
<p>Get cluster name</p>
<p>clusapi_get_cluster_version</p>
<p>Get cluster version</p>
<p>clusapi_get_quorum_resource</p>
<p>Get quorum resource</p>
<p>clusapi_create_enum</p>
<p>Create enum query</p>
<p>clusapi_create_enumex</p>
<p>Create enumex query</p>
<p>clusapi_open_resource</p>
<p>Open cluster resource</p>
<p>clusapi_online_resource</p>
<p>Set cluster resource online</p>
<p>clusapi_offline_resource</p>
<p>Set cluster resource offline</p>
<p>clusapi_get_resource_state</p>
<p>Get cluster resource state</p>
<p>clusapi_get_cluster_version2</p>
<p>Get cluster version2</p>
<p>clusapi_pause_node</p>
<p>Pause cluster node</p>
<p>clusapi_resume_node</p>
<p>Resume cluster node</p> <h3>DRSUAPI</h3>
<p>dscracknames</p>
<p>Crack Name</p>
<p>dsgetdcinfo</p>
<p>Get Domain Controller Info</p>
<p>dsgetncchanges</p>
<p>Get NC Changes</p>
<p>dswriteaccountspn</p>
<p>Write Account SPN</p> <h3>ECHO</h3>
<p>echoaddone</p>
<p>Add one to a number</p>
<p>echodata</p>
<p>Echo data</p>
<p>sinkdata</p>
<p>Sink data</p>
<p>sourcedata</p>
<p>Source data</p> <h3>EPMAPPER</h3>
<p>epmmap</p>
<p>Map a binding</p>
<p>epmlookup</p>
<p>Lookup bindings</p> <h3>EVENTLOG</h3>
<p>eventlog_readlog</p>
<p>Read Eventlog</p>
<p>eventlog_numrecord</p>
<p>Get number of records</p>
<p>eventlog_oldestrecord</p>
<p>Get oldest record</p>
<p>eventlog_reportevent</p>
<p>Report event</p>
<p>eventlog_reporteventsource</p>
<p>Report event and source</p>
<p>eventlog_registerevsource</p>
<p>Register event source</p>
<p>eventlog_backuplog</p>
<p>Backup Eventlog File</p>
<p>eventlog_loginfo</p>
<p>Get Eventlog Information</p> <h3>IRemoteWinspool</h3>
<p>winspool_AsyncOpenPrinter</p>
<p>Open printer handle</p>
<p>winspool_AsyncCorePrinterDriverInstalled</p>
<p>Query Core Printer Driver Installed</p> <h3>NTSVCS</h3>
<p>ntsvcs_getversion</p>
<p>Query NTSVCS version</p>
<p>ntsvcs_validatedevinst</p>
<p>Query NTSVCS device instance</p>
<p>ntsvcs_hwprofflags</p>
<p>Query NTSVCS HW prof flags</p>
<p>ntsvcs_hwprofinfo</p>
<p>Query NTSVCS HW prof info</p>
<p>ntsvcs_getdevregprop</p>
<p>Query NTSVCS device registry property</p>
<p>ntsvcs_getdevlistsize</p>
<p>Query NTSVCS device list size</p>
<p>ntsvcs_getdevlist</p>
<p>Query NTSVCS device list</p> <h3>MDSSVC</h3>
<p>fetch_properties</p>
<p>Fetch connection properties</p>
<p>fetch_attributes</p>
<p>Fetch attributes for a CNID</p> <h3>WINREG</h3>
<p>winreg_enumkey</p>
<p>Enumerate Keys</p>
<p>querymultiplevalues</p>
<p>Query multiple values</p>
<p>querymultiplevalues2</p>
<p>Query multiple values</p> <h3>WITNESS</h3>
<p>GetInterfaceList</p>
<p>List the interfaces to which witness client connections can be made</p>
<p>Register</p>
<p>Register for resource state change notifications of a NetName and IPAddress</p>
<p>UnRegister</p>
<p>Unregister for notifications from the server</p>
<p>AsyncNotify</p>
<p>Request notification of registered resource changes from the server</p>
<p>RegisterEx</p>
<p>Register for resource state change notifications of a NetName, ShareName and multiple IPAddresses</p> <h3>WKSSVC</h3>
<p>wkssvc_wkstagetinfo</p>
<p>Query WKSSVC Workstation Information</p>
<p>wkssvc_getjoininformation</p>
<p>Query WKSSVC Join Information</p>
<p>wkssvc_messagebuffersend</p>
<p>Send WKSSVC message</p>
<p>wkssvc_enumeratecomputernames</p>
<p>Enumerate WKSSVC computer names</p>
<p>wkssvc_enumerateusers</p>
<p>Enumerate WKSSVC users</p> <h3>GENERAL OPTIONS</h3>
<p>help</p>
<p>Get help on commands</p>
<p>?</p>
<p>Get help on commands</p>
<p>debuglevel</p>
<p>Set debug level</p>
<p>debug</p>
<p>Set debug level</p>
<p>list</p>
<p>List available commands on pipe</p>
<p>exit</p>
<p>Exit program</p>
<p>quit</p>
<p>Exit program</p>
<p>sign</p>
<p>Force RPC pipe connections to be signed</p>
<p>seal</p>
<p>Force RPC pipe connections to be sealed</p>
<p>packet</p>
<p>Force RPC pipe connections with packet authentication level</p>
<p>schannel</p>
<p>Force RPC pipe connections to be sealed with 'schannel'. Force RPC pipe connections to be sealed with 'schannel'. Assumes valid machine account to this domain controller.</p>
<p>schannelsign</p>
<p>Force RPC pipe connections to be signed (not sealed) with 'schannel'. Assumes valid machine account to this domain controller.</p>
<p>timeout</p>
<p>Set timeout (in milliseconds) for RPC operations</p>
<p>transport</p>
<p>Choose ncacn transport for RPC operations</p>
<p>none</p>
<p>Force RPC pipe connections to have no special properties</p> <h2>BUGS</h2>
<p>rpcclient is designed as a developer testing tool and may not be robust in certain areas (such as command line parsing). It has been known to generate a core dump upon failures when invalid parameters were passed to the interpreter.</p>
<p>From Luke Leighton's original rpcclient man page:</p>
<p><i>WARNING!</i> The MSRPC over SMB code has been developed from examining Network traces. No documentation is available from the original creators (Microsoft) on how MSRPC over SMB works, or how the individual MSRPC services work. Microsoft's implementation of these services has been demonstrated (and reported) to be... a bit flaky in places.</p>
<p>The development of Samba's implementation is also a bit rough, and as more of the services are understood, it can even result in versions of <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8) and <b><a href="/docs/linux/man/1-rpcclient/">rpcclient</a></b>(1) that are incompatible for some commands or services. Additionally, the developers are sending reports to Microsoft, and problems found or reported to Microsoft are fixed in Service Packs, which may result in incompatibilities.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The original rpcclient man page was written by Matthew Geddes, Luke Kenneth Casson Leighton, and rewritten by Gerald Carter. The conversion to DocBook for Samba 2.2 was done by Gerald Carter. The conversion to DocBook XML 4.2 for Samba 3.0 was done by Alexander Bokovoy.</p>
