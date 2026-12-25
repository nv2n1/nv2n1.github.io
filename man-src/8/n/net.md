---
title: "net(8)"
name: "net"
section: "8"
letter: "n"
url: "/docs/linux/man/8-net/"
description: "net – Tool for administration of Samba and remote CIFS servers."
---

<p>net – Tool for administration of Samba and remote CIFS servers.</p> <h2>SYNOPSIS</h2>
<pre><code>net {&lt;ads|rap|rpc&gt;} [-h|--help]
    [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout] [--configfile=CONFIGFILE]
    [--option=name=value] [-l|--log-basename=LOGFILEBASE] [--leak-report]
    [--leak-report-full] [-R|--name-resolve=NAME-RESOLVE-ORDER]
    [-O|--socket-options=SOCKETOPTIONS] [-m|--max-protocol=MAXPROTOCOL]
    [-n|--netbiosname=NETBIOSNAME] [--netbios-scope=SCOPE]
    [-W|--workgroup=WORKGROUP] [--realm=REALM]
    [-U|--user=[DOMAIN/]USERNAME[%PASSWORD]] [-N|--no-pass] [--password=STRING]
    [--pw-nt-hash] [-A|--authentication-file=FILE] [-P|--machine-pass]
    [--simple-bind-dn=DN] [--use-kerberos=desired|required|off]
    [--use-krb5-ccache=CCACHE] [--use-winbind-ccache]
    [--client-protection=sign|encrypt|off] [-V|--version]
    [-w|--target-workgroup workgroup] [-I|--ipaddress ip-address]
    [-p|--port port] [--myname] [-S|--server server] [--long]
    [-v|--verbose] [-f|--force] [--request-timeout seconds]
    [-t|--timeout seconds] [--dns-ttl TTL-IN-SECONDS] [-i|--stdin]
    [--witness-registration=REGISTRATION_UUID] [--witness-net-name=REGEX]
    [--witness-share-name=REGEX] [--witness-ip-address=REGEX]
    [--witness-client-computer-name=REGEX] [--witness-apply-to-all]
    [--witness-new-node=NODEID] [--witness-new-ip=IPADDRESS]
    [--witness-forced-response=JSON]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The Samba net utility is meant to work just like the net utility available for windows and DOS. The first argument should be used to specify the protocol to use when executing a certain command. ADS is used for ActiveDirectory, RAP is using for old (Win9x/NT3) clients and RPC can be used for NT4 and Windows 2000. If this argument is omitted, net will try to determine it automatically. Not all commands are available on all protocols.</p> <h2>OPTIONS</h2>
<p>-w|--target-workgroup target-workgroup</p>
<p>Sets target workgroup or domain. You have to specify either this option or the IP address or the name of a server.</p>
<p>-I|--ipaddress ip-address</p>
<p>IP address of target server to use. You have to specify either this option or a target workgroup or a target server.</p>
<p>-p|--port port</p>
<p>Port on the target server to connect to (usually 139 or 445). Defaults to trying 445 first, then 139.</p>
<p>-S|--server server</p>
<p>Name of target server. You should specify either this option or a target workgroup or a target IP address.</p>
<p>--long</p>
<p>When listing data, give more information on each item.</p>
<p>-v|--verbose</p>
<p>When listing data, give more verbose information on each item.</p>
<p>-f|--force</p>
<p>Enforcing a net command.</p>
<p>--request-timeout 30</p>
<p>Let client requests timeout after 30 seconds the default is 10 seconds.</p>
<p>-t|--timeout 30</p>
<p>Set timeout for client operations to 30 seconds.</p>
<p>-i|--stdin</p>
<p>Take input for net commands from standard input.</p>
<p>-T|--test</p>
<p>Only test command sequence, dry-run.</p>
<p>-F|--flags FLAGS</p>
<p>Pass down integer flags to a net subcommand.</p>
<p>-C|--comment COMMENT</p>
<p>Pass down a comment string to a net subcommand.</p>
<p>--myname MYNAME</p>
<p>Use MYNAME as a requester name for a net subcommand.</p>
<p>-c|--container CONTAINER</p>
<p>Use a specific AD container for net ads operations.</p>
<p>-M|--maxusers MAXUSERS</p>
<p>Fill in the maxusers field in net rpc share operations.</p>
<p>-r|--reboot</p>
<p>Reboot a remote machine after a command has been successfully executed (e.g. in remote join operations).</p>
<p>--force-full-repl</p>
<p>When calling &quot;net rpc vampire keytab&quot; this option enforces a full re-creation of the generated keytab file.</p>
<p>--single-obj-repl</p>
<p>When calling &quot;net rpc vampire keytab&quot; this option allows one to replicate just a single object to the generated keytab file.</p>
<p>--clean-old-entries</p>
<p>When calling &quot;net rpc vampire keytab&quot; this option allows one to cleanup old entries from the generated keytab file.</p>
<p>--db</p>
<p>Define dbfile for &quot;net idmap&quot; commands.</p>
<p>--lock</p>
<p>Activates locking of the dbfile for &quot;net idmap check&quot; command.</p>
<p>-a|--auto</p>
<p>Activates noninteractive mode in &quot;net idmap check&quot;.</p>
<p>--repair</p>
<p>Activates repair mode in &quot;net idmap check&quot;.</p>
<p>--acls</p>
<p>Includes ACLs to be copied in &quot;net rpc share migrate&quot;.</p>
<p>--attrs</p>
<p>Includes file attributes to be copied in &quot;net rpc share migrate&quot;.</p>
<p>--timestamps</p>
<p>Includes timestamps to be copied in &quot;net rpc share migrate&quot;.</p>
<p>-X|--exclude DIRECTORY</p>
<p>Allows one to exclude directories when copying with &quot;net rpc share migrate&quot;.</p>
<p>--destination SERVERNAME</p>
<p>Defines the target servername of migration process (defaults to localhost).</p>
<p>-L|--local</p>
<p>Sets the type of group mapping to local (used in &quot;net groupmap set&quot;).</p>
<p>-D|--domain</p>
<p>Sets the type of group mapping to domain (used in &quot;net groupmap set&quot;).</p>
<p>-N|--ntname NTNAME</p>
<p>Sets the ntname of a group mapping (used in &quot;net groupmap set&quot;).</p>
<p>--rid RID</p>
<p>Sets the rid of a group mapping (used in &quot;net groupmap set&quot;).</p>
<p>--reg-version REG_VERSION</p>
<p>Assume database version {n|1,2,3} (used in &quot;net registry check&quot;).</p>
<p>-o|--output FILENAME</p>
<p>Output database file (used in &quot;net registry check&quot;).</p>
<p>--wipe</p>
<p>Create a new database from scratch (used in &quot;net registry check&quot;).</p>
<p>--precheck PRECHECK_DB_FILENAME</p>
<p>Defines filename for database prechecking (used in &quot;net registry import&quot;).</p>
<p>--no-dns-updates</p>
<p>Do not perform DNS updates as part of &quot;net ads join&quot;.</p>
<p>--keep-account</p>
<p>Prevent the machine account removal as part of &quot;net ads leave&quot;.</p>
<p>--json</p>
<p>Report results in JSON format for &quot;net ads info&quot; and &quot;net ads lookup&quot;.</p>
<p>--recursive</p>
<p>Traverse a directory hierarchy.</p>
<p>--continue</p>
<p>Continue traversing a directory hierarchy in case conversion of one file fails.</p>
<p>--follow-symlinks</p>
<p>Follow symlinks encountered while traversing a directory.</p>
<p>--dns-ttl TTL-IN-SECONDS</p>
<p>Specify the Time to Live (TTL) of DNS records. DNS records will be created or updated with the given TTL. The TTL is specified in seconds. Can be used with &quot;net ads dns register&quot; and &quot;net ads join&quot;. The default is 3600 seconds.</p>
<p>--witness-registration=REGISTRATION_UUID</p>
<p>This does a direct lookup for REGISTRATION_UUID instead of doing a database traversal.</p>
<p>--witness-net-name=REGEX</p>
<p>This specifies the 'server name' the client registered for monitoring.</p>
<p>--witness-share-name=REGEX</p>
<p>This specifies the 'share name' the client registered for monitoring. Note that the share name is optional in the registration, otherwise an empty string is matched.</p>
<p>--witness-ip-address=REGEX</p>
<p>This specifies the ip address the client registered for monitoring.</p>
<p>--witness-client-computer-name=REGEX</p>
<p>This specifies the client computer name the client specified in the registration. Note it is just a string chosen by the client itself.</p>
<p>--witness-apply-to-all</p>
<p>This selects all registrations.</p>
<p>--witness-new-node=NODEID</p>
<p>By specifying a NODEID all ip addresses currently available on the given node are included in the response. By specifying '-1' as NODEID all ip addresses of the cluster are included in the response.</p>
<p>--witness-new-ip=IPADDRESS</p>
<p>By specifying an IPADDRESS only the specified ip address is included in the response.</p>
<p>--witness-forced-response=JSON</p>
<p>This allows the generation of very complex witness_notifyResponse structures.</p>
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
<p>In case you need more fine grained control you can use: --option=clientsmbencrypt=OPTION, --option=clientipcsigning=OPTION, --option=clientsigning=OPTION.</p> <h2>COMMANDS</h2> <h3>CHANGESECRETPW</h3>
<p>This command allows the Samba machine account password to be set from an external application to a machine account password that has already been stored in Active Directory. DO NOT USE this command unless you know exactly what you are doing. The use of this command requires that the force flag (-f) be used also. There will be NO command prompt. Whatever information is piped into stdin, either by typing at the command line or otherwise, will be stored as the literal machine password. Do NOT use this without care and attention as it will overwrite a legitimate machine password without warning. YOU HAVE BEEN WARNED.</p> <h3>TIME</h3>
<p>The NET TIME command allows you to view the time on a remote server or synchronise the time on the local server with the time on the remote server.</p> <h3>TIME</h3>
<p>Without any options, the NET TIME command displays the time on the remote server. The remote server must be specified with the -S option.</p> <h3>TIME SYSTEM</h3>
<p>Displays the time on the remote server in a format ready for /bin/date. The remote server must be specified with the -S option.</p> <h3>TIME SET</h3>
<p>Tries to set the date and time of the local server to that on the remote server using /bin/date. The remote server must be specified with the -S option.</p> <h3>TIME ZONE</h3>
<p>Displays the timezone in hours from GMT on the remote server. The remote server must be specified with the -S option.</p> <h3>[RPC|ADS] JOIN [TYPE] [--no-dns-updates] [-U username[%password]] [dnshostname=FQDN] [createupn=UPN] [createcomputer=OU] [machinepass=PASS] [osName=string osVer=string] [options]</h3>
<p>Join a domain. If the account already exists on the server, and [TYPE] is MEMBER, the machine will attempt to join automatically. (Assuming that the machine has been created in server manager) Otherwise, a password will be prompted for, and a new account may be created.</p>
<p>[TYPE] may be PDC, BDC or MEMBER to specify the type of server joining the domain.</p>
<p>[FQDN] (ADS only) set the dnsHostName attribute during the join. The default format is netbiosname.dnsdomain.</p>
<p>[UPN] (ADS only) set the principalname attribute during the join. The default format is host/netbiosname@REALM.</p>
<p>[OU] (ADS only) Precreate the computer account in a specific OU. The OU string reads from top to bottom without RDNs, and is delimited by a '/'. Please note that '\' is used for escape by both the shell and ldap, so it may need to be doubled or quadrupled to pass through, and it is not used as a delimiter.</p>
<p>[PASS] (ADS only) Set a specific password on the computer account being created by the join.</p>
<p>[osName=string osVer=String] (ADS only) Set the operatingSystem and operatingSystemVersion attribute during the join. Both parameters must be specified for either to take effect.</p> <h3>[RPC] OLDJOIN [options]</h3>
<p>Join a domain. Use the OLDJOIN option to join the domain using the old style of domain joining - you need to create a trust account in server manager first.</p> <h3>[RPC|ADS] USER</h3> <h3>[RPC|ADS] USER</h3>
<p>List all users</p> <h3>[RPC|ADS] USER DELETE target</h3>
<p>Delete specified user</p> <h3>[RPC|ADS] USER INFO target</h3>
<p>List the domain groups of the specified user.</p> <h3>[RPC|ADS] USER RENAME oldname newname</h3>
<p>Rename specified user.</p> <h3>[RPC|ADS] USER ADD name [password] [-F user flags] [-C comment]</h3>
<p>Add specified user.</p> <h3>[RPC|ADS] GROUP</h3> <h3>[RPC|ADS] GROUP [misc options] [targets]</h3>
<p>List user groups.</p> <h3>[RPC|ADS] GROUP DELETE name [misc. options]</h3>
<p>Delete specified group.</p> <h3>[RPC|ADS] GROUP ADD name [-C comment]</h3>
<p>Create specified group.</p> <h3>[ADS] LOOKUP</h3>
<p>Lookup the closest Domain Controller in our domain and retrieve server information about it.</p> <h3>[RAP|RPC] SHARE</h3> <h3>[RAP|RPC] SHARE [misc. options] [targets]</h3>
<p>Enumerates all exported resources (network shares) on target server.</p> <h3>[RAP|RPC] SHARE ADD name=serverpath [-C comment] [-M maxusers] [targets]</h3>
<p>Adds a share from a server (makes the export active). Maxusers specifies the number of users that can be connected to the share simultaneously.</p> <h3>SHARE DELETE sharename</h3>
<p>Delete specified share.</p> <h3>[RPC|RAP] FILE</h3> <h3>[RPC|RAP] FILE</h3>
<p>List all open files on remote server.</p> <h3>[RPC|RAP] FILE CLOSE fileid</h3>
<p>Close file with specified <i>fileid</i> on remote server.</p> <h3>[RPC|RAP] FILE INFO fileid</h3>
<p>Print information on specified <i>fileid</i>. Currently listed are: file-id, username, locks, path, permissions.</p> <h3>[RAP|RPC] FILE USER user</h3>
<p>List files opened by specified <i>user</i>. Please note that net rap file user does not work against Samba servers.</p> <h3>SESSION</h3> <h3>RAP SESSION</h3>
<p>Without any other options, SESSION enumerates all active SMB/CIFS sessions on the target server.</p> <h3>RAP SESSION DELETE|CLOSE CLIENT_NAME</h3>
<p>Close the specified sessions.</p> <h3>RAP SESSION INFO CLIENT_NAME</h3>
<p>Give a list with all the open files in specified session.</p> <h3>RAP SERVER <i>DOMAIN</i></h3>
<p>List all servers in specified domain or workgroup. Defaults to local domain.</p> <h3>RAP DOMAIN</h3>
<p>Lists all domains and workgroups visible on the current network.</p> <h3>RAP PRINTQ</h3> <h3>RAP PRINTQ INFO QUEUE_NAME</h3>
<p>Lists the specified print queue and print jobs on the server. If the <i>QUEUE_NAME</i> is omitted, all queues are listed.</p> <h3>RAP PRINTQ DELETE JOBID</h3>
<p>Delete job with specified id.</p> <h3>RAP VALIDATE <i>user</i> [<i>password</i>]</h3>
<p>Validate whether the specified user can log in to the remote server. If the password is not specified on the commandline, it will be prompted.</p>

<p><br/>
<b>Note</b>
</p><p>Currently NOT implemented.</p>
 <h3>RAP GROUPMEMBER</h3> <h3>RAP GROUPMEMBER LIST GROUP</h3>
<p>List all members of the specified group.</p> <h3>RAP GROUPMEMBER DELETE GROUP USER</h3>
<p>Delete member from group.</p> <h3>RAP GROUPMEMBER ADD GROUP USER</h3>
<p>Add member to group.</p> <h3>RAP ADMIN <i>command</i></h3>
<p>Execute the specified <i>command</i> on the remote server. Only works with OS/2 servers.</p>

<p><br/>
<b>Note</b>
</p><p>Currently NOT implemented.</p>
 <h3>RAP SERVICE</h3> <h3>RAP SERVICE START NAME [arguments...]</h3>
<p>Start the specified service on the remote server. Not implemented yet.</p>

<p><br/>
<b>Note</b>
</p><p>Currently NOT implemented.</p>
 <h3>RAP SERVICE STOP</h3>
<p>Stop the specified service on the remote server.</p>

<p><br/>
<b>Note</b>
</p><p>Currently NOT implemented.</p>
 <h3>RAP PASSWORD <i>USER</i> <i>OLDPASS</i> <i>NEWPASS</i></h3>
<p>Change password of <i>USER</i> from <i>OLDPASS</i> to <i>NEWPASS</i>.</p> <h3>LOOKUP</h3> <h3>LOOKUP HOST HOSTNAME [TYPE]</h3>
<p>Lookup the IP address of the given host with the specified type (netbios suffix). The type defaults to 0x20 (workstation).</p> <h3>LOOKUP LDAP [DOMAIN]</h3>
<p>Give IP address of LDAP server of specified <i>DOMAIN</i>. Defaults to local domain.</p> <h3>LOOKUP KDC [REALM]</h3>
<p>Give IP address of KDC for the specified <i>REALM</i>. Defaults to local realm.</p> <h3>LOOKUP DC [DOMAIN]</h3>
<p>Give IP's of Domain Controllers for specified <i> DOMAIN</i>. Defaults to local domain.</p> <h3>LOOKUP MASTER DOMAIN</h3>
<p>Give IP of master browser for specified <i>DOMAIN</i> or workgroup. Defaults to local domain.</p> <h3>LOOKUP NAME [NAME]</h3>
<p>Lookup username's sid and type for specified <i>NAME</i></p> <h3>LOOKUP SID [SID]</h3>
<p>Give sid's name and type for specified <i>SID</i></p> <h3>LOOKUP DSGETDCNAME [NAME] [FLAGS] [SITENAME]</h3>
<p>Give Domain Controller information for specified domain <i>NAME</i></p> <h3>CACHE</h3>
<p>Samba uses a general caching interface called 'gencache'. It can be controlled using 'NET CACHE'.</p>
<p>All the timeout parameters support the suffixes:</p>
<p>s - Seconds</p>
<p>m - Minutes</p>
<p>h - Hours</p>
<p>d - Days</p>
<p>w - Weeks</p> <h3>CACHE ADD key data time-out</h3>
<p>Add specified key+data to the cache with the given timeout.</p> <h3>CACHE DEL key</h3>
<p>Delete key from the cache.</p> <h3>CACHE SET key data time-out</h3>
<p>Update data of existing cache entry.</p> <h3>CACHE SEARCH PATTERN</h3>
<p>Search for the specified pattern in the cache data.</p> <h3>CACHE LIST</h3>
<p>List all current items in the cache.</p> <h3>CACHE FLUSH</h3>
<p>Remove all the current items from the cache.</p> <h3>GETLOCALSID [DOMAIN]</h3>
<p>Prints the SID of the specified domain, or if the parameter is omitted, the SID of the local server.</p> <h3>SETLOCALSID S-1-5-21-x-y-z</h3>
<p>Sets SID for the local server to the specified SID.</p> <h3>GETDOMAINSID</h3>
<p>Prints the local machine SID and the SID of the current domain.</p> <h3>SETDOMAINSID</h3>
<p>Sets the SID of the current domain.</p> <h3>GROUPMAP</h3>
<p>Manage the mappings between Windows group SIDs and UNIX groups. Common options include:</p> 
<p>•unixgroup - Name of the UNIX group</p>

<p>•ntgroup - Name of the Windows NT group (must be resolvable to a SID</p>

<p>•rid - Unsigned 32-bit integer</p>

<p>•sid - Full SID in the form of &quot;S-1-...&quot;</p>

<p>•type - Type of the group; either 'domain', 'local', or 'builtin'</p>

<p>•comment - Freeform text description of the group</p>
 <h3>GROUPMAP ADD</h3>
<p>Add a new group mapping entry:</p>
 <pre>net groupmap add {rid=int|sid=string} unixgroup=string \
	[type={domain|local}] [ntgroup=string] [comment=string]</pre> 
 <h3>GROUPMAP DELETE</h3>
<p>Delete a group mapping entry. If more than one group name matches, the first entry found is deleted.</p>
<p>net groupmap delete {ntgroup=string|sid=SID}</p> <h3>GROUPMAP MODIFY</h3>
<p>Update an existing group entry.</p>
 <pre>net groupmap modify {ntgroup=string|sid=SID} [unixgroup=string] \
       [comment=string] [type={domain|local}]</pre> 
 <h3>GROUPMAP LIST</h3>
<p>List existing group mapping entries.</p>
<p>net groupmap list [verbose] [ntgroup=string] [sid=SID]</p> <h3>MAXRID</h3>
<p>Prints out the highest RID currently in use on the local server (by the active 'passdb backend').</p> <h3>RPC INFO</h3>
<p>Print information about the domain of the remote server, such as domain name, domain sid and number of users and groups.</p> <h3>[RPC|ADS] TESTJOIN</h3>
<p>Check whether participation in a domain is still valid.</p> <h3>[RPC|ADS] CHANGETRUSTPW</h3>
<p>Force change of domain trust password.</p> <h3>RPC TRUSTDOM</h3> <h3>RPC TRUSTDOM ADD DOMAIN</h3>
<p>Add a interdomain trust account for <i>DOMAIN</i>. This is in fact a Samba account named <i>DOMAIN$</i> with the account flag <b>'I'</b> (interdomain trust account). This is required for incoming trusts to work. It makes Samba be a trusted domain of the foreign (trusting) domain. Users of the Samba domain will be made available in the foreign domain. If the command is used against localhost it has the same effect as smbpasswd -a -i DOMAIN. Please note that both commands expect a appropriate UNIX account.</p> <h3>RPC TRUSTDOM DEL DOMAIN</h3>
<p>Remove interdomain trust account for <i>DOMAIN</i>. If it is used against localhost it has the same effect as smbpasswd -x DOMAIN$.</p> <h3>RPC TRUSTDOM ESTABLISH DOMAIN</h3>
<p>Establish a trust relationship to a trusted domain. Interdomain account must already be created on the remote PDC. This is required for outgoing trusts to work. It makes Samba be a trusting domain of a foreign (trusted) domain. Users of the foreign domain will be made available in our domain. You'll need winbind and a working idmap config to make them appear in your system.</p> <h3>RPC TRUSTDOM REVOKE DOMAIN</h3>
<p>Abandon relationship to trusted domain</p> <h3>RPC TRUSTDOM LIST</h3>
<p>List all interdomain trust relationships.</p> <h3>RPC TRUST</h3> <h3>RPC TRUST CREATE</h3>
<p>Create a trust object by calling lsaCreateTrustedDomainEx2. The can be done on a single server or on two servers at once with the possibility to use a random trust password.</p>
<p><b>Options:</b></p>
<p>otherserver</p>
<p>Domain controller of the second domain</p>
<p>otheruser</p>
<p>Admin user in the second domain</p>
<p>otherdomainsid</p>
<p>SID of the second domain</p>
<p>other_netbios_domain</p>
<p>NetBIOS (short) name of the second domain</p>
<p>otherdomain</p>
<p>DNS (full) name of the second domain</p>
<p>trustpw</p>
<p>Trust password</p>
<p><b>Examples:</b></p>
<p>Create a trust object on srv1.dom1.dom for the domain dom2</p>  <pre>net rpc trust create \
    otherdomainsid=S-x-x-xx-xxxxxxxxxx-xxxxxxxxxx-xxxxxxxxx \
    other_netbios_domain=dom2 \
    otherdomain=dom2.dom \
    trustpw=12345678 \
    -S srv1.dom1.dom</pre> <p>Create a trust relationship between dom1 and dom2</p>  <pre>net rpc trust create \
    otherserver=srv2.dom2.test \
    otheruser=dom2adm \
    -S srv1.dom1.dom</pre> <h3>RPC TRUST DELETE</h3>
<p>Delete a trust object by calling lsaDeleteTrustedDomain. The can be done on a single server or on two servers at once.</p>
<p><b>Options:</b></p>
<p>otherserver</p>
<p>Domain controller of the second domain</p>
<p>otheruser</p>
<p>Admin user in the second domain</p>
<p>otherdomainsid</p>
<p>SID of the second domain</p>
<p><b>Examples:</b></p>
<p>Delete a trust object on srv1.dom1.dom for the domain dom2</p>  <pre>net rpc trust delete \
    otherdomainsid=S-x-x-xx-xxxxxxxxxx-xxxxxxxxxx-xxxxxxxxx \
    -S srv1.dom1.dom</pre> <p>Delete a trust relationship between dom1 and dom2</p>  <pre>net rpc trust delete \
    otherserver=srv2.dom2.test \
    otheruser=dom2adm \
    -S srv1.dom1.dom</pre> <h3></h3> <h3>RPC RIGHTS</h3>
<p>This subcommand is used to view and manage Samba's rights assignments (also referred to as privileges). There are three options currently available: <i>list</i>, <i>grant</i>, and <i>revoke</i>. More details on Samba's privilege model and its use can be found in the Samba-HOWTO-Collection.</p> <h3>RPC ABORTSHUTDOWN</h3>
<p>Abort the shutdown of a remote server.</p> <h3>RPC SHUTDOWN [-t timeout] [-r] [-f] [-C message]</h3>
<p>Shut down the remote server.</p>
<p>-r</p>
<p>Reboot after shutdown.</p>
<p>-f</p>
<p>Force shutting down all applications.</p>
<p>-t timeout</p>
<p>Timeout before system will be shut down. An interactive user of the system can use this time to cancel the shutdown.</p>
<p>-C message</p>
<p>Display the specified message on the screen to announce the shutdown.</p> <h3>RPC SAMDUMP</h3>
<p>Print out sam database of remote server. You need to run this against the PDC, from a Samba machine joined as a BDC.</p> <h3>RPC VAMPIRE</h3>
<p>Export users, aliases and groups from remote server to local server. You need to run this against the PDC, from a Samba machine joined as a BDC. This vampire command cannot be used against an Active Directory, only against an NT4 Domain Controller.</p> <h3>RPC VAMPIRE KEYTAB</h3>
<p>Dump remote SAM database to local Kerberos keytab file.</p> <h3>RPC VAMPIRE LDIF</h3>
<p>Dump remote SAM database to local LDIF file or standard output.</p> <h3>RPC GETSID</h3>
<p>Fetch domain SID and store it in the local secrets.tdb.</p> <h3>ADS GPO</h3> <h3>ADS GPO APPLY &lt;USERNAME|MACHINENAME&gt;</h3>
<p>Apply GPOs for a username or machine name. Either username or machine name should be provided to the command, not both.</p> <h3>ADS GPO GETGPO [GPO]</h3>
<p>List specified GPO.</p> <h3>ADS GPO LINKADD [LINKDN] [GPODN]</h3>
<p>Link a container to a GPO. <i>LINKDN</i> Container to link to a GPO. <i>GPODN</i> GPO to link container to. DNs must be provided properly escaped. See RFC 4514 for details.</p> <h3>ADS GPO LINKGET [CONTAINER]</h3>
<p>Lists gPLink of a container.</p> <h3>ADS GPO LIST &lt;USERNAME|MACHINENAME&gt;</h3>
<p>Lists all GPOs for a username or machine name. Either username or machine name should be provided to the command, not both.</p> <h3>ADS GPO LISTALL</h3>
<p>Lists all GPOs on a DC.</p> <h3>ADS GPO REFRESH [USERNAME] [MACHINENAME]</h3>
<p>Lists all GPOs assigned to an account and download them. <i>USERNAME</i> User to refresh GPOs for. <i>MACHINENAME</i> Machine to refresh GPOs for.</p> <h3>ADS DNS</h3> <h3>ADS DNS REGISTER [FQDN [IP [IP.....]]]</h3>
<p>Add dns record to Active Directory. If FQDN is missing, <b>dns hostname</b> is used. If IP is missing, IPs from all network interfaces are added.</p> <h3>ADS DNS UNREGISTER &lt;FQDN&gt;</h3>
<p>Remove FQDN dns entry from Active Directory.</p> <h3>ADS LEAVE [--keep-account]</h3>
<p>Make the remote host leave the domain it is part of.</p> <h3>ADS STATUS</h3>
<p>Print out status of machine account of the local machine in ADS. Prints out quite some debug info. Aimed at developers, regular users should use NET ADS TESTJOIN.</p> <h3>ADS PRINTER</h3> <h3>ADS PRINTER INFO [PRINTER] [SERVER]</h3>
<p>Lookup info for <i>PRINTER</i> on <i>SERVER</i>. The printer name defaults to &quot;*&quot;, the server name defaults to the local host.</p> <h3>ADS PRINTER PUBLISH PRINTER</h3>
<p>Publish specified printer using ADS.</p> <h3>ADS PRINTER REMOVE PRINTER</h3>
<p>Remove specified printer from ADS directory.</p> <h3>ADS SEARCH <i>EXPRESSION</i> <i>ATTRIBUTES...</i></h3>
<p>Perform a raw LDAP search on a ADS server and dump the results. The expression is a standard LDAP search expression, and the attributes are a list of LDAP fields to show in the results.</p>
<p>Example: <b>net ads search '(objectCategory=group)' sAMAccountName</b></p> <h3>ADS DN <i>DN</i> <i>(attributes)</i></h3>
<p>Perform a raw LDAP search on a ADS server and dump the results. The DN standard LDAP DN, and the attributes are a list of LDAP fields to show in the result.</p>
<p>Example: <b>net ads dn 'CN=administrator,CN=Users,DC=my,DC=domain' SAMAccountName</b></p> <h3>ADS KEYTAB <i>CREATE</i></h3>
<p>Since Samba 4.21.0, keytab file is created as specified in <b>sync machine password to keytab</b> . The keytab can be created only when machine password is available in secrets.tdb, i.e. only for <b>kerberos method = secrets only</b> and <b>kerberos method = secrets and keytab</b>. With the smb.conf default values for <b>kerberos method = secrets only</b> and <b>sync machine password to keytab</b> (default is empty) the keytab is not generated at all. Keytab with a default name containing: SPNs synced from AD, account name COMPUTER$ and principal host/dns_hostname is created for <b>kerberos method = secrets and keytab</b> if <b>sync machine password to keytab</b> is missing.</p>
<p>Till Samba 4.20, these entries were created by default: the account name COMPUTER$, 'host' principal and SPNs synced from AD. Example below generates such keytab:</p>
 <pre><b>sync machine password to keytab = /etc/krb5.keytab:spn_prefixes=host:account_name:sync_spns:sync_kvno:machine_password</b></pre> <p>No changes are made to the computer AD account.</p> <h3>(Removed!) ADS KEYTAB <i>ADD</i> <i>(principal | machine | serviceclass | windows SPN)</i></h3>
<p>This command is no longer available in Samba 4.21.0 and newer. See <b>sync machine password to keytab</b> for replacement.</p>

<p>To replace e.g. call of</p>
 <pre>net ads keytab add wurst/brot@REALM</pre> 
<p>Add to smb.conf:</p>
 <pre>sync machine password to keytab = /path/to/keytab1:spns=wurst/brot@REALM:machine_password</pre> 
<p>and run:</p>
 <pre>net ads keytab create</pre> <p>Original description of this command:</p>
<p>Adds a new keytab entry, the entry can be either;</p>
<p>kerberos principal</p>
<p>A kerberos principal (identified by the presence of '@') is just added to the keytab file.</p>
<p>machinename</p>
<p>A machinename (identified by the trailing '$') is used to create a a kerberos principal 'machinename@realm' which is added to the keytab file.</p>
<p>serviceclass</p>
<p>A serviceclass (such as 'cifs', 'html' etc.) is used to create a pair of kerberos principals 'serviceclass/fully_qualified_dns_name@realm' &amp; 'serviceclass/netbios_name@realm' which are added to the keytab file.</p>
<p>Windows SPN</p>
<p>A Windows SPN is of the format 'serviceclass/host:port', it is used to create a kerberos principal 'serviceclass/host@realm' which will be written to the keytab file.</p>
<p>Unlike old versions no computer AD objects are modified by this command. To preserve the behaviour of older clients 'net ads keytab ad_update_ads' is available.</p> <h3>ADS KEYTAB <i>LIST</i> <i>[keytab]</i></h3>
<p>The command will list the contents of a keytab. If no keytab is specified it will display the default keytab configured by KRB5.</p> <h3>(Removed!) ADS KEYTAB <i>DELETE</i> <i>(principal | machine | serviceclass | windows SPN)</i></h3>
<p>This command is no longer available in Samba 4.21.0 and newer. See <b>sync machine password to keytab</b> for replacement.</p>
<p>To replace e.g. call of</p>
 <pre>net ads keytab delete wurst/brot@REALM</pre> <p>Delete from <b>sync machine password to keytab</b> principal &quot;wurst/brot@REALM&quot; and run:</p>
 <pre>net ads keytab create</pre>  <h3>(Removed!) ADS KEYTAB <i>ADD_UPDATE_ADS</i> <i>(principal | machine | serviceclass | windows SPN)</i></h3>
<p>This command is no longer available in Samba 4.21.0 and newer. See <b>sync machine password to keytab</b> for replacement.</p>

<p>To replace e.g. call of</p>
 <pre>net ads keytab add_update_ads wurst/brot@REALM</pre> 
<p>Add to smb.conf:</p>
 <pre>sync machine password to keytab = /path/to/keytab2:sync_spns:machine_password</pre> 
<p>and run:</p>
 <pre>net ads setspn add wurst/brot@REALM
net ads keytab create</pre> <p>Original description of this command:</p>
<p>Adds a new keytab entry (see section for net ads keytab add). In addition to adding entries to the keytab file corresponding Windows SPNs are created from the entry passed to this command. These SPN(s) added to the AD computer account object associated with the client machine running this command for the following entry types;</p>
<p>serviceclass</p>
<p>A serviceclass (such as 'cifs', 'html' etc.) is used to create a pair of Windows SPN(s) 'param/full_qualified_dns' &amp; 'param/netbios_name' which are added to the AD computer account object for this client.</p>
<p>Windows SPN</p>
<p>A Windows SPN is of the format 'serviceclass/host:port', it is added as passed to the AD computer account object for this client.</p> <h3>ADS SETSPN LIST <i>[machine]</i></h3>
<p>Lists the Windows SPNs stored in the 'machine' Windows AD Computer object. If 'machine' is not specified then computer account for this client is used instead.</p>
<p>Example: <b>net ads setspn list --machine-pass</b></p> <h3>ADS SETSPN ADD <i>[machine] SPN</i></h3>
<p>Adds the specified Windows SPN to the 'machine' Windows AD Computer object. If 'machine' is not specified then computer account for this client is used instead.</p>
<p>Example: <b>net ads setspn add computername host/computername.example.com -U Administrator%Passw0rd</b></p> <h3>ADS SETSPN DELETE <i>[machine] SPN</i></h3>
<p>DELETE the specified Window SPN from the 'machine' Windows AD Computer object. If 'machine' is not specified then computer account for this client is used instead.</p>
<p>Example: <b>net ads setspn delete computername host/computername.example.com -U Administrator%Passw0rd</b></p> <h3>ADS WORKGROUP</h3>
<p>Print out workgroup name for specified kerberos realm.</p> <h3>ADS ENCTYPES</h3>
<p>List, modify or delete the value of the &quot;msDS-SupportedEncryptionTypes&quot; attribute of an account in AD.</p>
<p>This attribute allows one to control which Kerberos encryption types are used for the generation of initial and service tickets. The value consists of an integer bitmask with the following values:</p>
<p>0x00000001 DES-CBC-CRC</p>
<p>0x00000002 DES-CBC-MD5</p>
<p>0x00000004 RC4-HMAC</p>
<p>0x00000008 AES128-CTS-HMAC-SHA1-96</p>
<p>0x00000010 AES256-CTS-HMAC-SHA1-96</p>
<p>0x00000020 AES256-CTS-HMAC-SHA1-96-SK</p>
<p>0x00080000 RESOURCE-SID-COMPRESSION-DISABLED</p> <h3>ADS ENCTYPES LIST <i>&lt;ACCOUNTNAME&gt;</i></h3>
<p>List the value of the &quot;msDS-SupportedEncryptionTypes&quot; attribute of a given account. Computer account needs '$' at the end.</p>
<p>Example: <b>net ads enctypes list Computername$ --machine-pass</b></p> <h3>ADS ENCTYPES SET <i>&lt;ACCOUNTNAME&gt;</i> <i>[enctypes]</i></h3>
<p>Set the value of the &quot;msDS-SupportedEncryptionTypes&quot; attribute of the LDAP object of ACCOUNTNAME to a given value. If the value is omitted, the value is set to 28 which enables RC4-HMAC, AES128-CTS-HMAC-SHA1-96 and AES256-CTS-HMAC-SHA1-96 encryption types.</p>
<p>Example: <b>net ads enctypes set Computername$ 24 --machine-pass</b></p> <h3>ADS ENCTYPES DELETE <i>&lt;ACCOUNTNAME&gt;</i></h3>
<p>Deletes the &quot;msDS-SupportedEncryptionTypes&quot; attribute of the LDAP object of ACCOUNTNAME.</p>
<p>Example: <b>net ads enctypes delete Computername$ --machine-pass</b></p> <h3>ADS KERBEROS</h3>
<p>Issue Kerberos operations against an Active Directory KDC.</p> <h3>ADS KERBEROS KINIT</h3>
<p>Issue a kinit request for a given user. The following methods can be used to specify where to store the ticket granting ticket (TGT) (in order of precedence):</p> 
<p>•option <b>--use-krb5-ccache</b></p>

<p>•<i>KRB5CCNAME</i> environment variable</p>

<p>•<i>default_ccache_name</i> setting in krb5.conf</p>
 <p><b>Examples:</b></p>
<p>Use file based cache (FILE:/tmp/krb5cache)</p>  <pre>net ads kerberos kinit -P --use-krb5-ccache=/tmp/krb5cache</pre> <p>Use memory cache (MEMORY:net) to verify the authentication</p>  <pre>net ads kerberos kinit -P --use-krb5-ccache=MEMORY:net</pre> <h3>ADS KERBEROS RENEW</h3>
<p>Renew an already acquired ticket granting ticket (TGT).</p>
<p>Example: <b>net ads kerberos renew</b></p> <h3>ADS KERBEROS PAC</h3>
<p>Request a Kerberos PAC while authenticating to an Active Directory KDC.</p>
<p>The following commands are provided:</p>
<p>net ads kerberos pac dump - Dump a PAC to stdout.</p>
<p>net ads kerneros pac save - Save a PAC to a file.</p>
<p>All commands allow to define an impersonation principal to do a Kerberos Service for User (S4U2SELF) operation via the <i>impersonate=STRING</i> option. The impersonation principal can have multiple different formats:</p> 
<p>•<i>user@MY.REALM</i></p><p>This is the default format.</p> 
<p>•<i>user@MY.REALM@MY.REALM</i></p><p>The Kerberos Service for User (S4U2SELF) also supports Enterprise Principals.</p> 
<p>•<i>user@UPN.SUFFIX@MY.REALM</i></p><p>Enterprise Principal using a defined upn suffix.</p> 
<p>•<i>user@WORKGROUP@MY.REALM</i></p><p>Enterprise Principal with netbios domain name. This format is currently not supported by Samba AD.</p>  <p>By default net will request a service ticket for the local service of the joined machine. A different service can be defined via <i>local_service=STRING</i>.</p> <h3>ADS KERBEROS PAC DUMP [impersonate=string] [local_service=string] [pac_buffer_type=int]</h3>
<p>Request a Kerberos PAC while authenticating to an Active Directory KDC. The PAC will be printed on stdout.</p>
<p>When no specific pac_buffer is selected, all buffers will be printed. It is possible to select a specific one via <i>pac_buffer_type=INT</i> from this list:</p>
<p>1 PAC_TYPE_LOGON_INFO</p>
<p>2 PAC_TYPE_CREDENTIAL_INFO</p>
<p>6 PAC_TYPE_SRV_CHECKSUM</p>
<p>7 PAC_TYPE_KDC_CHECKSUM</p>
<p>10 PAC_TYPE_LOGON_NAME</p>
<p>11 PAC_TYPE_CONSTRAINED_DELEGATION</p>
<p>12 PAC_TYPE_UPN_DNS_INFO</p>
<p>13 PAC_TYPE_CLIENT_CLAIMS_INFO</p>
<p>14 PAC_TYPE_DEVICE_INFO</p>
<p>15 PAC_TYPE_DEVICE_CLAIMS_INFO</p>
<p>16 PAC_TYPE_TICKET_CHECKSUM</p>
<p>17 PAC_TYPE_ATTRIBUTES_INFO</p>
<p>18 PAC_TYPE_REQUESTER_SID</p>
<p>19 PAC_TYPE_FULL_CHECKSUM</p>
<p>Example: <b>net ads kerberos pac dump -P impersonate=anyuser@MY.REALM.COM</b></p> <h3>ADS KERBEROS PAC SAVE [impersonate=string] [local_service=string] [filename=string]</h3>
<p>Request a Kerberos PAC while authenticating to an Active Directory KDC. The PAC will be saved in a file.</p>
<p>The filename to store the PAC can be set via the <i>filename=STRING</i> option.</p>
<p>Example: <b>net ads kerberos pac save -U user%password filename=/tmp/pacstore</b></p> <h3>SAM CREATEBUILTINGROUP &lt;NAME&gt;</h3>
<p>(Re)Create a BUILTIN group. Only a wellknown set of BUILTIN groups can be created with this command. This is the list of currently recognized group names: Administrators, Users, Guests, Power Users, Account Operators, Server Operators, Print Operators, Backup Operators, Replicator, RAS Servers, Pre-Windows 2000 compatible Access. This command requires a running Winbindd with idmap allocation properly configured. The group gid will be allocated out of the winbindd range.</p> <h3>SAM CREATELOCALGROUP &lt;NAME&gt;</h3>
<p>Create a LOCAL group (also known as Alias). This command requires a running Winbindd with idmap allocation properly configured. The group gid will be allocated out of the winbindd range.</p> <h3>SAM DELETELOCALGROUP &lt;NAME&gt;</h3>
<p>Delete an existing LOCAL group (also known as Alias).</p> <h3>SAM MAPUNIXGROUP &lt;NAME&gt;</h3>
<p>Map an existing Unix group and make it a Domain Group, the domain group will have the same name.</p> <h3>SAM UNMAPUNIXGROUP &lt;NAME&gt;</h3>
<p>Remove an existing group mapping entry.</p> <h3>SAM ADDMEM &lt;GROUP&gt; &lt;MEMBER&gt;</h3>
<p>Add a member to a Local group. The group can be specified only by name, the member can be specified by name or SID.</p> <h3>SAM DELMEM &lt;GROUP&gt; &lt;MEMBER&gt;</h3>
<p>Remove a member from a Local group. The group and the member must be specified by name.</p> <h3>SAM LISTMEM &lt;GROUP&gt;</h3>
<p>List Local group members. The group must be specified by name.</p> <h3>SAM LIST &lt;users|groups|localgroups|builtin|workstations&gt; [verbose]</h3>
<p>List the specified set of accounts by name. If verbose is specified, the rid and description is also provided for each account.</p> <h3>SAM RIGHTS LIST</h3>
<p>List all available privileges.</p> <h3>SAM RIGHTS GRANT &lt;NAME&gt; &lt;PRIVILEGE&gt;</h3>
<p>Grant one or more privileges to a user.</p> <h3>SAM RIGHTS REVOKE &lt;NAME&gt; &lt;PRIVILEGE&gt;</h3>
<p>Revoke one or more privileges from a user.</p> <h3>SAM SHOW &lt;NAME&gt;</h3>
<p>Show the full DOMAIN\\NAME the SID and the type for the corresponding account.</p> <h3>SAM SET HOMEDIR &lt;NAME&gt; &lt;DIRECTORY&gt;</h3>
<p>Set the home directory for a user account.</p> <h3>SAM SET PROFILEPATH &lt;NAME&gt; &lt;PATH&gt;</h3>
<p>Set the profile path for a user account.</p> <h3>SAM SET COMMENT &lt;NAME&gt; &lt;COMMENT&gt;</h3>
<p>Set the comment for a user or group account.</p> <h3>SAM SET FULLNAME &lt;NAME&gt; &lt;FULL NAME&gt;</h3>
<p>Set the full name for a user account.</p> <h3>SAM SET LOGONSCRIPT &lt;NAME&gt; &lt;SCRIPT&gt;</h3>
<p>Set the logon script for a user account.</p> <h3>SAM SET HOMEDRIVE &lt;NAME&gt; &lt;DRIVE&gt;</h3>
<p>Set the home drive for a user account.</p> <h3>SAM SET WORKSTATIONS &lt;NAME&gt; &lt;WORKSTATIONS&gt;</h3>
<p>Set the workstations a user account is allowed to log in from.</p> <h3>SAM SET DISABLE &lt;NAME&gt;</h3>
<p>Set the &quot;disabled&quot; flag for a user account.</p> <h3>SAM SET PWNOTREQ &lt;NAME&gt;</h3>
<p>Set the &quot;password not required&quot; flag for a user account.</p> <h3>SAM SET AUTOLOCK &lt;NAME&gt;</h3>
<p>Set the &quot;autolock&quot; flag for a user account.</p> <h3>SAM SET PWNOEXP &lt;NAME&gt;</h3>
<p>Set the &quot;password do not expire&quot; flag for a user account.</p> <h3>SAM SET PWDMUSTCHANGENOW &lt;NAME&gt; [yes|no]</h3>
<p>Set or unset the &quot;password must change&quot; flag for a user account.</p> <h3>SAM POLICY LIST</h3>
<p>List the available account policies.</p> <h3>SAM POLICY SHOW &lt;account policy&gt;</h3>
<p>Show the account policy value.</p> <h3>SAM POLICY SET &lt;account policy&gt; &lt;value&gt;</h3>
<p>Set a value for the account policy. Valid values can be: &quot;forever&quot;, &quot;never&quot;, &quot;off&quot;, or a number.</p> <h3>SAM PROVISION</h3>
<p>Only available if ldapsam:editposix is set and winbindd is running. Properly populates the ldap tree with the basic accounts (Administrator) and groups (Domain Users, Domain Admins, Domain Guests) on the ldap tree.</p> <h3>IDMAP DUMP &lt;local tdb file name&gt;</h3>
<p>Dumps the mappings contained in the local tdb file specified. This command is useful to dump only the mappings produced by the idmap_tdb backend.</p> <h3>IDMAP RESTORE [input file]</h3>
<p>Restore the mappings from the specified file or stdin.</p> <h3>IDMAP SET SECRET &lt;DOMAIN&gt; &lt;secret&gt;</h3>
<p>Store a secret for the specified domain, used primarily for domains that use idmap_ldap as a backend. In this case the secret is used as the password for the user DN used to bind to the ldap server.</p> <h3>IDMAP SET RANGE &lt;RANGE&gt; &lt;SID&gt; [index] [--db=&lt;DB&gt;]</h3>
<p>Store a domain-range mapping for a given domain (and index) in autorid database.</p> <h3>IDMAP SET CONFIG &lt;config&gt; [--db=&lt;DB&gt;]</h3>
<p>Update CONFIG entry in autorid database.</p> <h3>IDMAP GET RANGE &lt;SID&gt; [index] [--db=&lt;DB&gt;]</h3>
<p>Get the range for a given domain and index from autorid database.</p> <h3>IDMAP GET RANGES [&lt;SID&gt;] [--db=&lt;DB&gt;]</h3>
<p>Get ranges for all domains or for one identified by given SID.</p> <h3>IDMAP GET CONFIG [--db=&lt;DB&gt;]</h3>
<p>Get CONFIG entry from autorid database.</p> <h3>IDMAP DELETE MAPPING [-f] [--db=&lt;DB&gt;] &lt;ID&gt;</h3>
<p>Delete a mapping sid &lt;-&gt; gid or sid &lt;-&gt; uid from the IDMAP database. The mapping is given by &lt;ID&gt; which may either be a sid: S-x-..., a gid: &quot;GID number&quot; or a uid: &quot;UID number&quot;. Use -f to delete an invalid partial mapping &lt;ID&gt; -&gt; xx</p>
<p>Use &quot;smbcontrol all idmap ...&quot; to notify running smbd instances. See the <b><a href="/docs/linux/man/1-smbcontrol/">smbcontrol</a></b>(1) manpage for details.</p> <h3>IDMAP DELETE RANGE [-f] [--db=&lt;TDB&gt;] &lt;RANGE&gt;|(&lt;SID&gt; [&lt;INDEX&gt;])</h3>
<p>Delete a domain range mapping identified by 'RANGE' or &quot;domain SID and INDEX&quot; from autorid database. Use -f to delete invalid mappings.</p> <h3>IDMAP DELETE RANGES [-f] [--db=&lt;TDB&gt;] &lt;SID&gt;</h3>
<p>Delete all domain range mappings for a domain identified by SID. Use -f to delete invalid mappings.</p> <h3>IDMAP CHECK [-v] [-r] [-a] [-T] [-f] [-l] [--db=&lt;DB&gt;]</h3>
<p>Check and repair the IDMAP database. If no option is given a read only check of the database is done. Among others an interactive or automatic repair mode may be chosen with one of the following options:</p>
<p>-r|--repair</p>
<p>Interactive repair mode, ask a lot of questions.</p>
<p>-a|--auto</p>
<p>Noninteractive repair mode, use default answers.</p>
<p>-v|--verbose</p>
<p>Produce more output.</p>
<p>-f|--force</p>
<p>Try to apply changes, even if they do not apply cleanly.</p>
<p>-T|--test</p>
<p>Dry run, show what changes would be made but don't touch anything.</p>
<p>-l|--lock</p>
<p>Lock the database while doing the check.</p>
<p>--db &lt;DB&gt;</p>
<p>Check the specified database.</p>

<p>It reports about the finding of the following errors:</p><p>Missing reverse mapping:</p>
<p>A record with mapping A-&gt;B where there is no B-&gt;A. Default action in repair mode is to &quot;fix&quot; this by adding the reverse mapping.</p>
<p>Invalid mapping:</p>
<p>A record with mapping A-&gt;B where B-&gt;C. Default action is to &quot;delete&quot; this record.</p>
<p>Missing or invalid HWM:</p>
<p>A high water mark is not at least equal to the largest ID in the database. Default action is to &quot;fix&quot; this by setting it to the largest ID found +1.</p>
<p>Invalid record:</p>
<p>Something we failed to parse. Default action is to &quot;edit&quot; it in interactive and &quot;delete&quot; it in automatic mode.</p> <h3>USERSHARE</h3>
<p>Starting with version 3.0.23, a Samba server now supports the ability for non-root users to add user defined shares to be exported using the &quot;net usershare&quot; commands.</p>
<p>To set this up, first set up your /etc/samba/smb.conf by adding to the [global] section: usershare path = /usr/local/samba/lib/usershares Next create the directory /usr/local/samba/lib/usershares, change the owner to root and set the group owner to the UNIX group who should have the ability to create usershares, for example a group called &quot;serverops&quot;. Set the permissions on /usr/local/samba/lib/usershares to 01770. (Owner and group all access, no access for others, plus the sticky bit, which means that a file in that directory can be renamed or deleted only by the owner of the file). Finally, tell smbd how many usershares you will allow by adding to the [global] section of /etc/samba/smb.conf a line such as : usershare max shares = 100. To allow 100 usershare definitions. Now, members of the UNIX group &quot;serverops&quot; can create user defined shares on demand using the commands below.</p>
<p>The usershare commands are:</p>
<p>net usershare add sharename path [comment [acl] [guest_ok=[y|n]]] - to add or change a user defined share.</p>
<p>net usershare delete sharename - to delete a user defined share.</p>
<p>net usershare info [--long] [wildcard sharename] - to print info about a user defined share.</p>
<p>net usershare list [--long] [wildcard sharename] - to list user defined shares.</p> <h3>USERSHARE ADD sharename path [comment] [acl] [guest_ok=[y|n]]</h3>
<p>Add or replace a new user defined share, with name &quot;sharename&quot;.</p>
<p>&quot;path&quot; specifies the absolute pathname on the system to be exported. Restrictions may be put on this, see the global /etc/samba/smb.conf parameters: &quot;usershare owner only&quot;, &quot;usershare prefix allow list&quot;, and &quot;usershare prefix deny list&quot;.</p>
<p>The optional &quot;comment&quot; parameter is the comment that will appear on the share when browsed to by a client.</p>
<p>The optional &quot;acl&quot; field specifies which users have read and write access to the entire share. Note that guest connections are not allowed unless the /etc/samba/smb.conf parameter &quot;usershare allow guests&quot; has been set. The definition of a user defined share acl is: &quot;user:permission&quot;, where user is a valid username on the system and permission can be &quot;F&quot;, &quot;R&quot;, or &quot;D&quot;. &quot;F&quot; stands for &quot;full permissions&quot;, ie. read and write permissions. &quot;D&quot; stands for &quot;deny&quot; for a user, ie. prevent this user from accessing this share. &quot;R&quot; stands for &quot;read only&quot;, ie. only allow read access to this share (no creation of new files or directories or writing to files).</p>
<p>The default if no &quot;acl&quot; is given is &quot;Everyone:R&quot;, which means any authenticated user has read-only access.</p>
<p>The optional &quot;guest_ok&quot; has the same effect as the parameter of the same name in /etc/samba/smb.conf, in that it allows guest access to this user defined share. This parameter is only allowed if the global parameter &quot;usershare allow guests&quot; has been set to true in the /etc/samba/smb.conf.</p>
<p>There is no separate command to modify an existing user defined share, just use the &quot;net usershare add [sharename]&quot; command using the same sharename as the one you wish to modify and specify the new options you wish. The Samba smbd daemon notices user defined share modifications at connect time so will see the change immediately, there is no need to restart smbd on adding, deleting or changing a user defined share.</p> <h3>USERSHARE DELETE sharename</h3>
<p>Deletes the user defined share by name. The Samba smbd daemon immediately notices this change, although it will not disconnect any users currently connected to the deleted share.</p> <h3>USERSHARE INFO [--long] [wildcard sharename]</h3>
<p>Get info on user defined shares owned by the current user matching the given pattern, or all users.</p>
<p>net usershare info on its own dumps out info on the user defined shares that were created by the current user, or restricts them to share names that match the given wildcard pattern ('*' matches one or more characters, '?' matches only one character). If the '--long' option is also given, it prints out info on user defined shares created by other users.</p>
<p>The information given about a share looks like: [foobar] path=/home/jeremy comment=testme usershare_acl=Everyone:F guest_ok=n And is a list of the current settings of the user defined share that can be modified by the &quot;net usershare add&quot; command.</p> <h3>USERSHARE LIST [--long] wildcard sharename</h3>
<p>List all the user defined shares owned by the current user matching the given pattern, or all users.</p>
<p>net usershare list on its own list out the names of the user defined shares that were created by the current user, or restricts the list to share names that match the given wildcard pattern ('*' matches one or more characters, '?' matches only one character). If the '--long' option is also given, it includes the names of user defined shares created by other users.</p> <h3>[RPC] CONF</h3>
<p>Starting with version 3.2.0, a Samba server can be configured by data stored in registry. This configuration data can be edited with the new &quot;net conf&quot; commands. There is also the possibility to configure a remote Samba server by enabling the RPC conf mode and specifying the address of the remote server.</p>
<p>The deployment of this configuration data can be activated in two levels from the <i>/etc/samba/smb.conf</i> file: Share definitions from registry are activated by setting <i>registry shares</i> to “yes” in the [global] section and global configuration options are activated by setting <b>include = registry</b> in the [global] section for a mixed configuration or by setting <b>config backend = registry</b> in the [global] section for a registry-only configuration. See the <b>smb.conf</b>(5) manpage for details.</p>
<p>The conf commands are:</p>
<p>net [rpc] conf list - Dump the complete configuration in smb.conf like format.</p>
<p>net [rpc] conf import - Import configuration from file in smb.conf format.</p>
<p>net [rpc] conf listshares - List the registry shares.</p>
<p>net [rpc] conf drop - Delete the complete configuration from registry.</p>
<p>net [rpc] conf showshare - Show the definition of a registry share.</p>
<p>net [rpc] conf addshare - Create a new registry share.</p>
<p>net [rpc] conf delshare - Delete a registry share.</p>
<p>net [rpc] conf setparm - Store a parameter.</p>
<p>net [rpc] conf getparm - Retrieve the value of a parameter.</p>
<p>net [rpc] conf delparm - Delete a parameter.</p>
<p>net [rpc] conf getincludes - Show the includes of a share definition.</p>
<p>net [rpc] conf setincludes - Set includes for a share.</p>
<p>net [rpc] conf delincludes - Delete includes from a share definition.</p> <h3>[RPC] CONF LIST</h3>
<p>Print the configuration data stored in the registry in a smb.conf-like format to standard output.</p> <h3>[RPC] CONF IMPORT [--test|-T] filename [section]</h3>
<p>This command imports configuration from a file in smb.conf format. If a section encountered in the input file is present in registry, its contents is replaced. Sections of registry configuration that have no counterpart in the input file are not affected. If you want to delete these, you will have to use the &quot;net conf drop&quot; or &quot;net conf delshare&quot; commands. Optionally, a section may be specified to restrict the effect of the import command to that specific section. A test mode is enabled by specifying the parameter &quot;-T&quot; on the commandline. In test mode, no changes are made to the registry, and the resulting configuration is printed to standard output instead.</p> <h3>[RPC] CONF LISTSHARES</h3>
<p>List the names of the shares defined in registry.</p> <h3>[RPC] CONF DROP</h3>
<p>Delete the complete configuration data from registry.</p> <h3>[RPC] CONF SHOWSHARE sharename</h3>
<p>Show the definition of the share or section specified. It is valid to specify &quot;global&quot; as sharename to retrieve the global configuration options from registry.</p> <h3>[RPC] CONF ADDSHARE sharename path [writeable={y|N} [guest_ok={y|N} [comment]]]</h3>
<p>Create a new share definition in registry. The sharename and path have to be given. The share name may <i>not</i> be &quot;global&quot;. Optionally, values for the very common options &quot;writeable&quot;, &quot;guest ok&quot; and a &quot;comment&quot; may be specified. The same result may be obtained by a sequence of &quot;net conf setparm&quot; commands.</p> <h3>[RPC] CONF DELSHARE sharename</h3>
<p>Delete a share definition from registry.</p> <h3>[RPC] CONF SETPARM section parameter value</h3>
<p>Store a parameter in registry. The section may be global or a sharename. The section is created if it does not exist yet.</p> <h3>[RPC] CONF GETPARM section parameter</h3>
<p>Show a parameter stored in registry.</p> <h3>[RPC] CONF DELPARM section parameter</h3>
<p>Delete a parameter stored in registry.</p> <h3>[RPC] CONF GETINCLUDES section</h3>
<p>Get the list of includes for the provided section (global or share).</p>
<p>Note that due to the nature of the registry database and the nature of include directives, the includes need special treatment: Parameters are stored in registry by the parameter name as valuename, so there is only ever one instance of a parameter per share. Also, a specific order like in a text file is not guaranteed. For all real parameters, this is perfectly ok, but the include directive is rather a meta parameter, for which, in the smb.conf text file, the place where it is specified between the other parameters is very important. This can not be achieved by the simple registry smbconf data model, so there is one ordered list of includes per share, and this list is evaluated after all the parameters of the share.</p>
<p>Further note that currently, only files can be included from registry configuration. In the future, there will be the ability to include configuration data from other registry keys.</p> <h3>[RPC] CONF SETINCLUDES section [filename]+</h3>
<p>Set the list of includes for the provided section (global or share) to the given list of one or more filenames. The filenames may contain the usual smb.conf macros like %I.</p> <h3>[RPC] CONF DELINCLUDES section</h3>
<p>Delete the list of includes from the provided section (global or share).</p> <h3>REGISTRY</h3>
<p>Manipulate Samba's registry.</p>
<p>The registry commands are:</p>
<p>net registry enumerate - Enumerate registry keys and values.</p>
<p>net registry enumerate_recursive - Enumerate registry key and its subkeys.</p>
<p>net registry createkey - Create a new registry key.</p>
<p>net registry deletekey - Delete a registry key.</p>
<p>net registry deletekey_recursive - Delete a registry key with subkeys.</p>
<p>net registry getvalue - Print a registry value.</p>
<p>net registry getvalueraw - Print a registry value (raw format).</p>
<p>net registry setvalue - Set a new registry value.</p>
<p>net registry increment - Increment a DWORD registry value under a lock.</p>
<p>net registry deletevalue - Delete a registry value.</p>
<p>net registry getsd - Get security descriptor.</p>
<p>net registry getsd_sdd1 - Get security descriptor in sddl format.</p>
<p>net registry setsd_sdd1 - Set security descriptor from sddl format string.</p>
<p>net registry import - Import a registration entries (.reg) file.</p>
<p>net registry export - Export a registration entries (.reg) file.</p>
<p>net registry convert - Convert a registration entries (.reg) file.</p>
<p>net registry check - Check and repair a registry database.</p> <h3>REGISTRY ENUMERATE key</h3>
<p>Enumerate subkeys and values of <i>key</i>.</p> <h3>REGISTRY ENUMERATE_RECURSIVE key</h3>
<p>Enumerate values of <i>key</i> and its subkeys.</p> <h3>REGISTRY CREATEKEY key</h3>
<p>Create a new <i>key</i> if not yet existing.</p> <h3>REGISTRY DELETEKEY key</h3>
<p>Delete the given <i>key</i> and its values from the registry, if it has no subkeys.</p> <h3>REGISTRY DELETEKEY_RECURSIVE key</h3>
<p>Delete the given <i>key</i> and all of its subkeys and values from the registry.</p> <h3>REGISTRY GETVALUE key name</h3>
<p>Output type and actual value of the value <i>name</i> of the given <i>key</i>.</p> <h3>REGISTRY GETVALUERAW key name</h3>
<p>Output the actual value of the value <i>name</i> of the given <i>key</i>.</p> <h3>REGISTRY SETVALUE key name type value ...</h3>
<p>Set the value <i>name</i> of an existing <i>key</i>. <i>type</i> may be one of <i>sz</i>, <i>multi_sz</i> or <i>dword</i>. In case of <i>multi_sz</i> <i>value</i> may be given multiple times.</p> <h3>REGISTRY INCREMENT key name [inc]</h3>
<p>Increment the DWORD value <i>name</i> of <i>key</i> by <i>inc</i> while holding a g_lock. <i>inc</i> defaults to 1.</p> <h3>REGISTRY DELETEVALUE key name</h3>
<p>Delete the value <i>name</i> of the given <i>key</i>.</p> <h3>REGISTRY GETSD key</h3>
<p>Get the security descriptor of the given <i>key</i>.</p> <h3>REGISTRY GETSD_SDDL key</h3>
<p>Get the security descriptor of the given <i>key</i> as a Security Descriptor Definition Language (SDDL) string.</p> <h3>REGISTRY SETSD_SDDL keysd</h3>
<p>Set the security descriptor of the given <i>key</i> from a Security Descriptor Definition Language (SDDL) string <i>sd</i>.</p> <h3>REGISTRY IMPORT file [--precheck &lt;check-file&gt;] [opt]</h3>
<p>Import a registration entries (.reg) <i>file</i>.</p>
<p>The following options are available:</p>
<p>--precheck <i>check-file</i></p>
<p>This is a mechanism to check the existence or non-existence of certain keys or values specified in a precheck file before applying the import file. The import file will only be applied if the precheck succeeds.</p><p>The check-file follows the normal registry file syntax with the following semantics:</p> 
<p>•&lt;value name&gt;=&lt;value&gt; checks whether the value exists and has the given value.</p>

<p>•&lt;value name&gt;=- checks whether the value does not exist.</p>

<p>•[key] checks whether the key exists.</p>

<p>•[-key] checks whether the key does not exist.</p>
 <h3>REGISTRY EXPORT keyfile[opt]</h3>
<p>Export a <i>key</i> to a registration entries (.reg) <i>file</i>.</p> <h3>REGISTRY CONVERT in out [[inopt] outopt]</h3>
<p>Convert a registration entries (.reg) file <i>in</i>.</p> <h3>REGISTRY CHECK [-ravTl] [-o &lt;ODB&gt;] [--wipe] [&lt;DB&gt;]</h3>
<p>Check and repair the registry database. If no option is given a read only check of the database is done. Among others an interactive or automatic repair mode may be chosen with one of the following options</p>
<p>-r|--repair</p>
<p>Interactive repair mode, ask a lot of questions.</p>
<p>-a|--auto</p>
<p>Noninteractive repair mode, use default answers.</p>
<p>-v|--verbose</p>
<p>Produce more output.</p>
<p>-T|--test</p>
<p>Dry run, show what changes would be made but don't touch anything.</p>
<p>-l|--lock</p>
<p>Lock the database while doing the check.</p>
<p>--reg-version={1,2,3}</p>
<p>Specify the format of the registry database. If not given it defaults to the value of the binary or, if an registry.tdb is explicitly stated at the commandline, to the value found in the INFO/version record.</p>
<p>[--db] &lt;DB&gt;</p>
<p>Check the specified database.</p>
<p>-o|--output &lt;ODB&gt;</p>
<p>Create a new registry database &lt;ODB&gt; instead of modifying the input. If &lt;ODB&gt; is already existing --wipe may be used to overwrite it.</p>
<p>--wipe</p>
<p>Replace the registry database instead of modifying the input or overwrite an existing output database.</p>

 <h3>EVENTLOG</h3>
<p>Starting with version 3.4.0 net can read, dump, import and export native win32 eventlog files (usually *.evt). evt files are used by the native Windows eventviewer tools.</p>
<p>The import and export of evt files can only succeed when <i>eventlog list</i> is used in <i>/etc/samba/smb.conf</i> file. See the <b>smb.conf</b>(5) manpage for details.</p>
<p>The eventlog commands are:</p>
<p>net eventlog dump - Dump a eventlog *.evt file on the screen.</p>
<p>net eventlog import - Import a eventlog *.evt into the samba internal tdb based representation of eventlogs.</p>
<p>net eventlog export - Export the samba internal tdb based representation of eventlogs into an eventlog *.evt file.</p> <h3>EVENTLOG DUMP filename</h3>
<p>Prints a eventlog *.evt file to standard output.</p> <h3>EVENTLOG IMPORT filename eventlog</h3>
<p>Imports a eventlog *.evt file defined by <i>filename</i> into the samba internal tdb representation of eventlog defined by <i>eventlog</i>. <i>eventlog</i> needs to part of the <i>eventlog list</i> defined in /etc/samba/smb.conf. See the <b>smb.conf</b>(5) manpage for details.</p> <h3>EVENTLOG EXPORT filename eventlog</h3>
<p>Exports the samba internal tdb representation of eventlog defined by <i>eventlog</i> to a eventlog *.evt file defined by <i>filename</i>. <i>eventlog</i> needs to part of the <i>eventlog list</i> defined in /etc/samba/smb.conf. See the <b>smb.conf</b>(5) manpage for details.</p> <h3>DOM</h3>
<p>Starting with version 3.2.0 Samba has support for remote join and unjoin APIs, both client and server-side. Windows supports remote join capabilities since Windows 2000.</p>
<p>In order for Samba to be joined or unjoined remotely an account must be used that is either member of the Domain Admins group, a member of the local Administrators group or a user that is granted the SeMachineAccountPrivilege privilege.</p>
<p>The client side support for remote join is implemented in the net dom commands which are:</p>
<p>net dom join - Join a remote computer into a domain.</p>
<p>net dom unjoin - Unjoin a remote computer from a domain.</p>
<p>net dom renamecomputer - Renames a remote computer joined to a domain.</p> <h3>DOM JOIN	domain=DOMAIN ou=OU account=ACCOUNT password=PASSWORD reboot</h3>
<p>Joins a computer into a domain. This command supports the following additional parameters:</p> 
<p>•<i>DOMAIN</i> can be a NetBIOS domain name (also known as short domain name) or a DNS domain name for Active Directory Domains. As in Windows, it is also possible to control which Domain Controller to use. This can be achieved by appending the DC name using the \ separator character. Example: MYDOM\MYDC. The <i>DOMAIN</i> parameter cannot be NULL.</p>

<p>•<i>OU</i> can be set to a RFC 1779 LDAP DN, like <i>ou=mymachines,cn=Users,dc=example,dc=com</i> in order to create the machine account in a non-default LDAP container. This optional parameter is only supported when joining Active Directory Domains.</p>

<p>•<i>ACCOUNT</i> defines a domain account that will be used to join the machine to the domain. This domain account needs to have sufficient privileges to join machines.</p>

<p>•<i>PASSWORD</i> defines the password for the domain account defined with <i>ACCOUNT</i>.</p>

<p>•<i>REBOOT</i> is an optional parameter that can be set to reboot the remote machine after successful join to the domain.</p>
 <p>Note that you also need to use standard net parameters to connect and authenticate to the remote machine that you want to join. These additional parameters include: -S computer and -U user.</p>
<p>Example: net dom join -S xp -U XP\\administrator%secret domain=MYDOM account=MYDOM\\administrator password=topsecret reboot.</p>
<p>This example would connect to a computer named XP as the local administrator using password secret, and join the computer into a domain called MYDOM using the MYDOM domain administrator account and password topsecret. After successful join, the computer would reboot.</p> <h3>DOM UNJOIN account=ACCOUNT password=PASSWORD reboot</h3>
<p>Unjoins a computer from a domain. This command supports the following additional parameters:</p> 
<p>•<i>ACCOUNT</i> defines a domain account that will be used to unjoin the machine from the domain. This domain account needs to have sufficient privileges to unjoin machines.</p>

<p>•<i>PASSWORD</i> defines the password for the domain account defined with <i>ACCOUNT</i>.</p>

<p>•<i>REBOOT</i> is an optional parameter that can be set to reboot the remote machine after successful unjoin from the domain.</p>
 <p>Note that you also need to use standard net parameters to connect and authenticate to the remote machine that you want to unjoin. These additional parameters include: -S computer and -U user.</p>
<p>Example: net dom unjoin -S xp -U XP\\administrator%secret account=MYDOM\\administrator password=topsecret reboot.</p>
<p>This example would connect to a computer named XP as the local administrator using password secret, and unjoin the computer from the domain using the MYDOM domain administrator account and password topsecret. After successful unjoin, the computer would reboot.</p> <h3>DOM RENAMECOMPUTER newname=NEWNAME account=ACCOUNT password=PASSWORD reboot</h3>
<p>Renames a computer that is joined to a domain. This command supports the following additional parameters:</p> 
<p>•<i>NEWNAME</i> defines the new name of the machine in the domain.</p>

<p>•<i>ACCOUNT</i> defines a domain account that will be used to rename the machine in the domain. This domain account needs to have sufficient privileges to rename machines.</p>

<p>•<i>PASSWORD</i> defines the password for the domain account defined with <i>ACCOUNT</i>.</p>

<p>•<i>REBOOT</i> is an optional parameter that can be set to reboot the remote machine after successful rename in the domain.</p>
 <p>Note that you also need to use standard net parameters to connect and authenticate to the remote machine that you want to rename in the domain. These additional parameters include: -S computer and -U user.</p>
<p>Example: net dom renamecomputer -S xp -U XP\\administrator%secret newname=XPNEW account=MYDOM\\administrator password=topsecret reboot.</p>
<p>This example would connect to a computer named XP as the local administrator using password secret, and rename the joined computer to XPNEW using the MYDOM domain administrator account and password topsecret. After successful rename, the computer would reboot.</p> <h3>G_LOCK</h3>
<p>Manage global locks.</p> <h3>G_LOCK DO lockname timeout command</h3>
<p>Execute a shell command under a global lock. This might be useful to define the order in which several shell commands will be executed. The locking information is stored in a file called g_lock.tdb. In setups with CTDB running, the locking information will be available on all cluster nodes.</p> 
<p>•<i>LOCKNAME</i> defines the name of the global lock.</p>

<p>•<i>TIMEOUT</i> defines the timeout.</p>

<p>•<i>COMMAND</i> defines the shell command to execute.</p> <h3>G_LOCK LOCKS</h3>
<p>Print a list of all currently existing locknames.</p> <h3>G_LOCK DUMP lockname</h3>
<p>Dump the locking table of a certain global lock.</p> <h3>TDB</h3>
<p>Print information from tdb records.</p> <h3>TDB LOCKING key [DUMP]</h3>
<p>List sharename, filename and number of share modes for a record from locking.tdb. With the optional DUMP options, dump the complete record.</p> 
<p>•<i>KEY</i> Key of the tdb record as hex string.</p> <h3>tdb smbXsrv wipedbs</h3>
<p>Clean stale entries from smbXsrv databases.</p>
<p>An alias for net serverid wipedbs.</p> <h3>vfs</h3>
<p>Access shared filesystem through the VFS.</p> <h3>vfs stream2abouble [--recursive] [--verbose] [--continue] [--follow-symlinks] share path</h3>
<p>Convert file streams to AppleDouble files.</p> 
<p>•<i>share</i> A Samba share.</p>
 
<p>•<i>path</i> A relative path of something in the Samba share. &quot;.&quot; can be used for the root directory of the share.</p>
 <p>Options:</p>
<p>--recursive</p>
<p>Traverse a directory hierarchy.</p>
<p>--verbose</p>
<p>Verbose output.</p>
<p>--continue</p>
<p>Continue traversing a directory hierarchy if a single conversion fails.</p>
<p>--follow-symlinks</p>
<p>Follow symlinks encountered while traversing a directory.</p> <h3>vfs getntacl share path</h3>
<p>Display the security descriptor of a file or directory.</p> 
<p>•<i>share</i> A Samba share.</p>
 
<p>•<i>path</i> A relative path of something in the Samba share. &quot;.&quot; can be used for the root directory of the share.</p> <h3>OFFLINEJOIN</h3>
<p>Starting with version 4.15 Samba has support for offline join APIs. Windows supports offline join capabilities since Windows 7 and Windows 2008 R2.</p>
<p>The following offline commands are implemented:</p>
<p>net offlinejoin provision - Provisions a machine account in AD.</p>
<p>net offlinejoin requestodj - Requests a domain offline join.</p> <h3>OFFLINEJOIN PROVISION domain=DOMAIN machine_name=MACHINE_NAME machine_account_ou=MACHINE_ACCOUNT_OU dcname=DCNAME defpwd reuse savefile=FILENAME printblob</h3>
<p>Provisions a machine account in AD. This command needs network connectivity to the domain controller to succeed. This command supports the following additional parameters:</p> 
<p>•<i>DOMAIN</i> can be a NetBIOS domain name (also known as short domain name) or a DNS domain name for Active Directory Domains. The <i>DOMAIN</i> parameter cannot be NULL.</p>

<p>•<i>MACHINE_NAME</i> defines the machine account name that will be provisioned in AD. The <i>MACHINE_NAME</i> parameter cannot be NULL.</p>

<p>•<i>MACHINE_ACCOUNT_OU</i> can be set to a RFC 1779 LDAP DN, like <i>ou=mymachines,cn=Users,dc=example,dc=com</i> in order to create the machine account in a non-default LDAP container. This optional parameter is only supported when joining Active Directory Domains.</p>

<p>•<i>DCNAME</i> defines a specific domain controller for creating the machine account in AD.</p>

<p>•<i>DEFPWD</i> is an optional parameter that can be set to enforce using the default machine account password. The use of this parameter is not recommended as the default machine account password can be easily guessed.</p>

<p>•<i>REUSE</i> is an optional parameter that can be set to enforce reusing an existing machine account in AD.</p>

<p>•<i>SAVEFILE</i> is an optional parameter to store the generated provisioning data on disk.</p>

<p>•<i>PRINTBLOB</i> is an optional parameter to print the generated provisioning data on stdout.</p>
 <p>Example: net offlinejoin provision -U administrator%secret domain=MYDOM machine_name=MYHOST savefile=provisioning.txt</p> <h3>OFFLINEJOIN REQUESTODJ loadfile=FILENAME</h3>
<p>Requests an offline domain join by providing file-based provisioning data. This command supports the following additional parameters:</p> 
<p>•<i>LOADFILE</i> is a required parameter to load the provisioning from a file.</p>
 <p>Example: net offlinejoin requestodj loadfile=provisioning.txt</p> <h3>WITNESS</h3>
<p>Starting with version 4.20 Samba has support for the SMB Witness service in a cluster.</p>
<p>The following witness commands are implemented:</p> <p>net witness list List witness registrations from rpcd_witness_registration.tdb.</p> <p>net witness client-move Generate client move notifications for witness registrations to a new ip or node.</p> <p>net witness share-move Generate share move notifications for witness registrations to a new ip or node.</p> <p>net witness force-unregister Force unregistrations for witness registrations.</p> <p>net witness force-response Force an AsyncNotify response based on json input (mostly for testing).</p> <h3>WITNESS LIST</h3>
<p>List witness registrations from rpcd_witness_registration.tdb</p>
<p>Note: Only supported with clustering=yes!</p>
<p>Machine readable output can be generated with the following option:</p>
<p>--json</p>
<p>The selection of registrations can be limited by the following options:</p>
<p>--witness-registration=REGISTRATION_UUID</p>
<p>This does a direct lookup for REGISTRATION_UUID instead of doing a database traversal.</p>
<p>The following options all take a POSIX Extended Regular Expression, which can further filter the selection of registrations. These options are applied as logical AND, but each REGEX allows specifying multiple strings using the pipe symbol.</p>
<p>--witness-net-name=REGEX</p>
<p>This specifies the 'server name' the client registered for monitoring.</p>
<p>--witness-share-name=REGEX</p>
<p>This specifies the 'share name' the client registered for monitoring. Note that the share name is optional in the registration, otherwise an empty string is matched.</p>
<p>--witness-ip-address=REGEX</p>
<p>This specifies the ip address the client registered for monitoring.</p>
<p>--witness-client-computer-name=REGEX</p>
<p>This specifies the client computer name the client specified in the registration. Note it is just a string chosen by the client itself.</p> <h3>WITNESS CLIENT-MOVE</h3>
<p>Generate client move notifications for witness registrations to a new ip or node</p>
<p>Note: Only supported with clustering=yes!</p>
<p>Machine readable output can be generated with the following option:</p>
<p>--json</p>
<p>The selection of registrations can be limited by the following options:</p>
<p>--witness-registration=REGISTRATION_UUID</p>
<p>This does a direct lookup for REGISTRATION_UUID instead of doing a database traversal.</p>
<p>The following options all take a POSIX Extended Regular Expression, which can further filter the selection of registrations. These options are applied as logical AND, but each REGEX allows specifying multiple strings using the pipe symbol.</p>
<p>--witness-net-name=REGEX</p>
<p>This specifies the 'server name' the client registered for monitoring.</p>
<p>--witness-share-name=REGEX</p>
<p>This specifies the 'share name' the client registered for monitoring. Note that the share name is optional in the registration, otherwise an empty string is matched.</p>
<p>--witness-ip-address=REGEX</p>
<p>This specifies the ip address the client registered for monitoring.</p>
<p>--witness-client-computer-name=REGEX</p>
<p>This specifies the client computer name the client specified in the registration. Note it is just a string chosen by the client itself.</p>
<p>If the update should be applied to all registrations it needs to be explicitly specified:</p>
<p>--witness-apply-to-all</p>
<p>This selects all registrations. Note: This is mutual exclusive to the above options.</p>
<p>The content of the CLIENT_MOVE notification contains ip addresses specified by (exactly one) of the following options:</p>
<p>--witness-new-node=NODEID</p>
<p>By specifying a NODEID all ip addresses currently available on the given node are included in the response. By specifying '-1' as NODEID all ip addresses of the cluster are included in the response.</p>
<p>--witness-new-ip=IPADDRESS</p>
<p>By specifying an IPADDRESS only the specified ip address is included in the response.</p> <h3>WITNESS SHARE-MOVE</h3>
<p>Generate share move notifications for witness registrations to a new ip or node</p>
<p>Note: Only supported with clustering=yes!</p>
<p>Machine readable output can be generated with the following option:</p>
<p>--json</p>
<p>The selection of registrations can be limited by the following options:</p>
<p>--witness-registration=REGISTRATION_UUID</p>
<p>This does a direct lookup for REGISTRATION_UUID instead of doing a database traversal.</p>
<p>The following options all take a POSIX Extended Regular Expression, which can further filter the selection of registrations. These options are applied as logical AND, but each REGEX allows specifying multiple strings using the pipe symbol.</p>
<p>--witness-net-name=REGEX</p>
<p>This specifies the 'server name' the client registered for monitoring.</p>
<p>--witness-share-name=REGEX</p>
<p>This specifies the 'share name' the client registered for monitoring. Note that the share name is optional in the registration, otherwise an empty string is matched.</p>
<p>--witness-ip-address=REGEX</p>
<p>This specifies the ip address the client registered for monitoring.</p>
<p>--witness-client-computer-name=REGEX</p>
<p>This specifies the client computer name the client specified in the registration. Note it is just a string chosen by the client itself.</p>
<p>If the update should be applied to all registrations it needs to be explicitly specified:</p>
<p>--witness-apply-to-all</p>
<p>This selects all registrations. Note: This is mutual exclusive to the above options.</p>
<p>Note: This only applies to registrations with a non empty share name!</p>
<p>The content of the SHARE_MOVE notification contains ip addresses specified by (exactly one) of the following options:</p>
<p>--witness-new-node=NODEID</p>
<p>By specifying a NODEID all ip addresses currently available on the given node are included in the response. By specifying '-1' as NODEID all ip addresses of the cluster are included in the response.</p>
<p>--witness-new-ip=IPADDRESS</p>
<p>By specifying an IPADDRESS only the specified ip address is included in the response.</p> <h3>WITNESS FORCE-UNREGISTER</h3>
<p>Force unregistrations for witness registrations</p>
<p>Note: Only supported with clustering=yes!</p>
<p>Machine readable output can be generated with the following option:</p>
<p>--json</p>
<p>The selection of registrations can be limited by the following options:</p>
<p>--witness-registration=REGISTRATION_UUID</p>
<p>This does a direct lookup for REGISTRATION_UUID instead of doing a database traversal.</p>
<p>The following options all take a POSIX Extended Regular Expression, which can further filter the selection of registrations. These options are applied as logical AND, but each REGEX allows specifying multiple strings using the pipe symbol.</p>
<p>--witness-net-name=REGEX</p>
<p>This specifies the 'server name' the client registered for monitoring.</p>
<p>--witness-share-name=REGEX</p>
<p>This specifies the 'share name' the client registered for monitoring. Note that the share name is optional in the registration, otherwise an empty string is matched.</p>
<p>--witness-ip-address=REGEX</p>
<p>This specifies the ip address the client registered for monitoring.</p>
<p>--witness-client-computer-name=REGEX</p>
<p>This specifies the client computer name the client specified in the registration. Note it is just a string chosen by the client itself.</p>
<p>If the update should be applied to all registrations it needs to be explicitly specified:</p>
<p>--witness-apply-to-all</p>
<p>This selects all registrations. Note: This is mutual exclusive to the above options.</p>
<p>The selected registrations are removed on the server and any pending AsyncNotify request will get a NOT_FOUND error.</p>
<p>Typically this triggers a clean re-registration on the client.</p> <h3>WITNESS FORCE-RESPONSE</h3>
<p>Force an AsyncNotify response based on json input (mostly for testing)</p>
<p>Note: Only supported with clustering=yes!</p>
<p>Machine readable output can be generated with the following option:</p>
<p>--json</p>
<p>The selection of registrations can be limited by the following options:</p>
<p>--witness-registration=REGISTRATION_UUID</p>
<p>This does a direct lookup for REGISTRATION_UUID instead of doing a database traversal.</p>
<p>The following options all take a POSIX Extended Regular Expression, which can further filter the selection of registrations. These options are applied as logical AND, but each REGEX allows specifying multiple strings using the pipe symbol.</p>
<p>--witness-net-name=REGEX</p>
<p>This specifies the 'server name' the client registered for monitoring.</p>
<p>--witness-share-name=REGEX</p>
<p>This specifies the 'share name' the client registered for monitoring. Note that the share name is optional in the registration, otherwise an empty string is matched.</p>
<p>--witness-ip-address=REGEX</p>
<p>This specifies the ip address the client registered for monitoring.</p>
<p>--witness-client-computer-name=REGEX</p>
<p>This specifies the client computer name the client specified in the registration. Note it is just a string chosen by the client itself.</p>
<p>If the update should be applied to all registrations it needs to be explicitly specified:</p>
<p>--witness-apply-to-all</p>
<p>This selects all registrations. Note: This is mutual exclusive to the above options.</p>
<p>Note this is designed for testing and debugging!</p>
<p>In short it is not designed to be used by administrators, but developers and automated tests.</p>
<p>By default an empty response with WERR_OK is generated, but basically any valid response can be specified by a specifying a JSON string:</p>
<p>--witness-forced-response=JSON</p>
<p>This allows the generation of very complex witness_notifyResponse structures.</p>
<p>As this is for developers, please read the code in order to understand all possible values of the JSON string format...</p>
<p>See 'net help witness force-response' for further details.</p> <h3>serverid</h3>
<p>Check existence of a serverid and clean stale entries from fileserver state databases.</p>
<p>The following commands are implemented:</p>
<p>net serverid exists Check existence of a serverid</p>
<p>net serverid wipedbs Clean stale entries from fileserver state databases</p> <h3>serverid exists &lt;serverid&gt;</h3>
<p>Checks if a serverid exits.</p> <h3>serverid wipedbs</h3>
<p>Clean stale entries from fileserver state databases</p>
<p>Options for wipedbs:</p>
<p>--test</p>
<p>Only check for stale entries and log them</p>
<p>--verbose</p>
<p>Produce verbose logging</p> <h3>HELP [COMMAND]</h3>
<p>Gives usage information for the specified command.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The net manpage was written by Jelmer Vernooij.</p>
