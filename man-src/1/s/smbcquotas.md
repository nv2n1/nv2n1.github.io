---

title: "smbcquotas(1)"
name: "smbcquotas"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smbcquotas/"
description: "smbcquotas – Set or get QUOTAs of NTFS 5 shares"
---

<p>smbcquotas – Set or get QUOTAs of NTFS 5 shares</p> <h2>SYNOPSIS</h2>
<pre><code>smbcquotas {//server/share} [-u|--quota-user=USER] [-L|--list] [-F|--fs] [-S|--set=SETSTRING] [-n|--numeric] [-v|--verbose] [-t|--test-args] [-?|--help] [--usage] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout] [--configfile=CONFIGFILE] [--option=name=value] [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full] [-R|--name-resolve=NAME-RESOLVE-ORDER] [-O|--socket-options=SOCKETOPTIONS] [-m|--max-protocol=MAXPROTOCOL] [-n|--netbiosname=NETBIOSNAME] [--netbios-scope=SCOPE] [-W|--workgroup=WORKGROUP] [--realm=REALM] [-U|--user=[DOMAIN/]USERNAME[%PASSWORD]] [-N|--no-pass] [--password=STRING] [--pw-nt-hash] [-A|--authentication-file=FILE] [-P|--machine-pass] [--simple-bind-dn=DN] [--use-kerberos=desired|required|off] [--use-krb5-ccache=CCACHE] [--use-winbind-ccache] [--client-protection=sign|encrypt|off] [-V|--version]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The smbcquotas program manipulates NT Quotas on SMB file shares.</p> <h2>OPTIONS</h2>
<p>The following options are available to the smbcquotas program.</p>
<p>-u|--quota-user user</p>
<p>Specifies the user of whom the quotas are get or set. By default the current user's username will be used.</p>
<p>-L|--list</p>
<p>Lists all quota records of the share.</p>
<p>-F|--fs</p>
<p>Show the share quota status and default limits.</p>
<p>-S|--set QUOTA_SET_COMMAND</p>
<p>This command sets/modifies quotas for a user or on the share, depending on the QUOTA_SET_COMMAND parameter which is described later.</p>
<p>-n|--numeric</p>
<p>This option displays all QUOTA information in numeric format. The default is to convert SIDs to names and QUOTA limits to a readable string format.</p>
<p>-t|--test-args</p>
<p>Don't actually do anything, only validate the correctness of the arguments.</p>
<p>-v|--verbose</p>
<p>Be verbose.</p>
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
<p>In case you need more fine grained control you can use: --option=clientsmbencrypt=OPTION, --option=clientipcsigning=OPTION, --option=clientsigning=OPTION.</p> <h2>QUOTA_SET_COMMAND</h2>
<p>The format of an the QUOTA_SET_COMMAND is an operation name followed by a set of parameters specific to that operation.</p>
<p>To set user quotas for the user specified by -u or for the current username:</p>
<p><b> UQLIM:&lt;username&gt;:&lt;softlimit&gt;/&lt;hardlimit&gt; </b></p>
<p>To set the default quotas for a share:</p>
<p><b> FSQLIM:&lt;softlimit&gt;/&lt;hardlimit&gt; </b></p>
<p>To change the share quota settings:</p>
<p><b> FSQFLAGS:QUOTA_ENABLED/DENY_DISK/LOG_SOFTLIMIT/LOG_HARD_LIMIT </b></p>
<p>All limits are specified as a number of bytes.</p> <h2>EXIT STATUS</h2>
<p>The smbcquotas program sets the exit status depending on the success or otherwise of the operations performed. The exit status may be one of the following values.</p>
<p>If the operation succeeded, smbcquotas returns an exit status of 0. If smbcquotas couldn't connect to the specified server, or when there was an error getting or setting the quota(s), an exit status of 1 is returned. If there was an error parsing any command line arguments, an exit status of 2 is returned.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>smbcquotas was written by Stefan Metzmacher.</p>
