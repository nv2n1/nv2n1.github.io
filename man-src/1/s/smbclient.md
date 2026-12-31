---

title: "smbclient(1)"
name: "smbclient"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smbclient/"
description: "smbclient – ftp-like client to access SMB/CIFS resources on servers"
---

<p>smbclient – ftp-like client to access SMB/CIFS resources on servers</p> <h2>SYNOPSIS</h2>
<pre><code>smbclient [-M|--message=HOST] [-I|--ip-address=IP] [-E|--stderr] [-L|--list=HOST] [-T|--tar=&lt;c|x&gt;IXFvgbNan] [-D|--directory=DIR] [-b|--send-buffer=BYTES] [-t|--timeout=SECONDS] [-p|--port=PORT] [-g|--grepable] [-q|--quiet] [-B|--browse] [-?|--help] [--usage] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout] [-s|--configfile=CONFIGFILE] [--option=name=value] [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full] [-R|--name-resolve=NAME-RESOLVE-ORDER] [-O|--socket-options=SOCKETOPTIONS] [-m|--max-protocol=MAXPROTOCOL] [-n|--netbiosname=NETBIOSNAME] [--netbios-scope=SCOPE] [-W|--workgroup=WORKGROUP] [--realm=REALM] [-U|--user=[DOMAIN/]USERNAME%[PASSWORD]] [-N|--no-pass] [--password=STRING] [--pw-nt-hash] [-A|--authentication-file=FILE] [-P|--machine-pass] [--simple-bind-dn=DN] [--use-kerberos=desired|required|off] [--use-krb5-ccache=CCACHE] [--use-winbind-ccache] [--client-protection=sign|encrypt|off] [-V|--version] [-c|--command=STRING]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>smbclient is a client that can 'talk' to an SMB/CIFS server. It offers an interface similar to that of the ftp program (see <b><a href="/docs/linux/man/1-ftp/">ftp</a></b>(1)). Operations include things like getting files from the server to the local machine, putting files from the local machine to the server, retrieving directory information from the server and so on.</p> <h2>OPTIONS</h2>
<p>servicename</p>
<p>servicename is the name of the service you want to use on the server. A service name takes the form //server/service where <i>server </i> is the NetBIOS name of the SMB/CIFS server offering the desired service and <i>service</i> is the name of the service offered. Thus to connect to the service &quot;printer&quot; on the SMB/CIFS server &quot;smbserver&quot;, you would use the servicename //smbserver/printer</p><p>Note that the server name required is NOT necessarily the IP (DNS) host name of the server ! The name required is a NetBIOS server name, which may or may not be the same as the IP hostname of the machine running the server.</p>
<p>The server name is looked up according to either the <i>-R|--name-resolve</i> parameter to smbclient or using the name resolve order parameter in the <b><a href="/docs/linux/man/5-smb-conf/">smb.conf</a></b>(5) file, allowing an administrator to change the order and methods by which server names are looked up.</p> <p>password</p>
<p>The password required to access the specified service on the specified server. If this parameter is supplied, the <i>-N</i> option (suppress password prompt) is assumed.</p><p>There is no default password. If no password is supplied on the command line (either by using this parameter or adding a password to the <i>-U</i> option (see below)) and the <i>-N</i> option is not specified, the client will prompt for a password, even if the desired service does not require one. (If no password is required, simply press ENTER to provide a null password.)</p>
<p>Note: Some servers (including OS/2 and Windows for Workgroups) insist on an uppercase password. Lowercase or mixed case passwords may be rejected by these servers.</p>
<p>Be cautious about including passwords in scripts.</p> <p>-M|--message NetBIOS name</p>
<p>This options allows you to send messages, using the &quot;WinPopup&quot; protocol, to another computer. Once a connection is established you then type your message, pressing ^D (control-D) to end.</p><p>If the receiving computer is running WinPopup the user will receive the message and probably a beep. If they are not running WinPopup the message will be lost, and no error message will occur.</p>
<p>The message is also automatically truncated if the message is over 1600 bytes, as this is the limit of the protocol.</p>
<p>One useful trick is to pipe the message through smbclient. For example: smbclient -M FRED &lt; mymessage.txt will send the message in the file mymessage.txt to the machine FRED.</p>
<p>You may also find the <i>-U</i> and <i>-I</i> options useful, as they allow you to control the FROM and TO parts of the message.</p>
<p>See the <i>message command</i> parameter in the <b><a href="/docs/linux/man/5-smb-conf/">smb.conf</a></b>(5) for a description of how to handle incoming WinPopup messages in Samba.</p>
<p><i>Note</i>: Copy WinPopup into the startup group on your WfWg PCs if you want them to always be able to receive messages.</p> <p>-p|--port port</p>
<p>This number is the TCP port number that will be used when making connections to the server. The standard (well-known) TCP port number for an SMB/CIFS server is 139, which is the default.</p>
<p>-g|--grepable</p>
<p>This parameter provides combined with <i>-L</i> easy parseable output that allows processing with utilities such as grep and cut.</p>
<p>-m|--max-protocol protocol</p>
<p>This allows the user to select the highest SMB protocol level that smbclient will use to connect to the server. By default this is set to highest available SMB3 protocol version. To connect using SMB2 or SMB1 protocol, use the strings SMB2 or NT1 respectively. Note that to connect to a Windows 2012 server with encrypted transport selecting a max-protocol of SMB3 is required.</p>
<p>-P|--machine-pass</p>
<p>Make queries to the external server using the machine account of the local server.</p>
<p>-I|--ip-address IP-address</p>
<p><i>IP address</i> is the address of the server to connect to. It should be specified in standard &quot;a.b.c.d&quot; notation.</p><p>Normally the client would attempt to locate a named SMB/CIFS server by looking it up via the NetBIOS name resolution mechanism described above in the <i>name resolve order</i> parameter above. Using this parameter will force the client to assume that the server is on the machine with the specified IP address and the NetBIOS name component of the resource being connected to will be ignored.</p>
<p>There is no default for this parameter. If not supplied, it will be determined automatically by the client as described above.</p> <p>-E|--stderr</p>
<p>This parameter causes the client to write messages to the standard error stream (stderr) rather than to the standard output stream.</p><p>By default, the client writes messages to standard output - typically the user's tty.</p> <p>-L|--list</p>
<p>This option allows you to look at what services are available on a server. You use it as smbclient -L host and a list should appear. The <i>-I </i> option may be useful if your NetBIOS names don't match your TCP/IP DNS host names or if you are trying to reach a host on another network.</p>
<p>-b|--send-buffer buffersize</p>
<p>When sending or receiving files, smbclient uses an internal buffer sized by the maximum number of allowed requests to the connected server. This command allows this size to be set to any range between 0 (which means use the default server controlled size) bytes and 16776960 (0xFFFF00) bytes. Using the server controlled size is the most efficient as smbclient will pipeline as many simultaneous reads or writes needed to keep the server as busy as possible. Setting this to any other size will slow down the transfer. This can also be set using the iosize command inside smbclient.</p>
<p>-B|--browse</p>
<p>Browse SMB servers using DNS.</p>
<p>-t|--timeout &lt;timeout-seconds&gt;</p>
<p>This allows the user to tune the default timeout used for each SMB request. The default setting is 20 seconds. Increase it if requests to the server sometimes time out. This can happen when SMB3 encryption is selected and smbclient is overwhelming the server with requests. This can also be set using the timeout command inside smbclient.</p>
<p>-T|--tar tar options</p>
<p>smbclient may be used to create <a href="/docs/linux/man/1-tar/">tar</a>(1) compatible backups of all the files on an SMB/CIFS share. The secondary tar flags that can be given to this option are:</p>

<p>•<i>c</i> - Create a tar backup archive on the local system. Must be followed by the name of a tar file, tape device or &quot;-&quot; for standard output. If using standard output you must turn the log level to its lowest value -d0 to avoid corrupting your tar file. This flag is mutually exclusive with the <i>x</i> flag.</p>

<p>•<i>n</i> - In combination with the <i>c</i> flag, do not actually create the archive, instead perform a dry run that attempts everything that involved in creation other than writing the file.</p>

<p>•<i>x</i> - Extract (restore) a local tar file back to a share. Unless the -D option is given, the tar files will be restored from the top level of the share. Must be followed by the name of the tar file, device or &quot;-&quot; for standard input. Mutually exclusive with the <i>c</i> flag. Restored files have their creation times (mtime) set to the date saved in the tar file. Directories currently do not get their creation dates restored properly.</p>

<p>•<i>I</i> - Include files and directories. Is the default behavior when filenames are specified above. Causes files to be included in an extract or create (and therefore everything else to be excluded). See example below. Filename globbing works in one of two ways. See <i>r</i> below.</p>

<p>•<i>X</i> - Exclude files and directories. Causes files to be excluded from an extract or create. See example below. Filename globbing works in one of two ways. See <i>r</i> below.</p>

<p>•<i>F</i> - File containing a list of files and directories. The <i>F</i> causes the name following the tarfile to create to be read as a filename that contains a list of files and directories to be included in an extract or create (and therefore everything else to be excluded). See example below. Filename globbing works in one of two ways. See <i>r</i> below.</p>

<p>•<i>b</i> - Blocksize. Must be followed by a valid (greater than zero) blocksize. Causes tar file to be written out in blocksize*TBLOCK (512 byte) blocks.</p>

<p>•<i>g</i> - Incremental. Only back up files that have the archive bit set. Useful only with the <i>c</i> flag.</p>

<p>•<i>v</i> - Verbose. Makes tar print out the files being processed. By default tar is not verbose. This is the same as tarmode verbose.</p>

<p>•<i>r</i> - Use wildcard matching to include or exclude. Deprecated.</p>

<p>•<i>N</i> - Newer than. Must be followed by the name of a file whose date is compared against files found on the share during a create. Only files newer than the file specified are backed up to the tar file. Useful only with the <i>c</i> flag.</p>

<p>•<i>a</i> - Set archive bit. Causes the archive bit to be reset when a file is backed up. Useful with the <i>g</i> and <i>c</i> flags.</p>

<p><i>Tar Long File Names</i></p><p>smbclient's tar option now supports long file names both on backup and restore. However, the full path name of the file must be less than 1024 bytes. Also, when a tar archive is created, smbclient's tar option places all files in the archive with relative names, not absolute names.</p>
<p><i>Tar Filenames</i></p>
<p>All file names can be given as DOS path names (with '\\' as the component separator) or as UNIX path names (with '/' as the component separator).</p>
<p><i>Examples</i></p>
<p>Restore from tar file backup.tar into myshare on mypc (no password on share).</p>
<p>smbclient //mypc/myshare &quot;&quot; -N -Tx backup.tar</p>
<p>Restore everything except users/docs</p>
<p>smbclient //mypc/myshare &quot;&quot; -N -TXx backup.tar users/docs</p>
<p>Create a tar file of the files beneath users/docs.</p>
<p>smbclient //mypc/myshare &quot;&quot; -N -Tc backup.tar users/docs</p>
<p>Create the same tar file as above, but now use a DOS path name.</p>
<p>smbclient //mypc/myshare &quot;&quot; -N -Tc backup.tar users\edocs</p>
<p>Create a tar file of the files listed in the file tarlist.</p>
<p>smbclient //mypc/myshare &quot;&quot; -N -TcF backup.tar tarlist</p>
<p>Create a tar file of all the files and directories in the share.</p>
<p>smbclient //mypc/myshare &quot;&quot; -N -Tc backup.tar *</p> <p>-D|--directory initial directory</p>
<p>Change to initial directory before starting. Probably only of any use with the tar -T option.</p>
<p>-c|--command command string</p>
<p>command string is a semicolon-separated list of commands to be executed instead of prompting from stdin. <i> -N</i> is implied by <i>-c</i>.</p><p>This is particularly useful in scripts and for printing stdin to the server, e.g. -c 'print -'.</p> <p>-?|--help</p>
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
<p>In case you need more fine grained control you can use: --option=clientsmbencrypt=OPTION, --option=clientipcsigning=OPTION, --option=clientsigning=OPTION.</p> <h2>OPERATIONS</h2>
<p>Once the client is running, the user is presented with a prompt :</p>
<p>smb:\&gt;</p>
<p>The backslash (&quot;\\&quot;) indicates the current working directory on the server, and will change if the current working directory is changed.</p>
<p>The prompt indicates that the client is ready and waiting to carry out a user command. Each command is a single word, optionally followed by parameters specific to that command. Command and parameters are space-delimited unless these notes specifically state otherwise. All commands are case-insensitive. Parameters to commands may or may not be case sensitive, depending on the command.</p>
<p>You can specify file names which have spaces in them by quoting the name with double quotes, for example &quot;a long file name&quot;.</p>
<p>Parameters shown in square brackets (e.g., &quot;[parameter]&quot;) are optional. If not given, the command will use suitable defaults. Parameters shown in angle brackets (e.g., &quot;&lt;parameter&gt;&quot;) are required.</p>
<p>Note that all commands operating on the server are actually performed by issuing a request to the server. Thus the behavior may vary from server to server, depending on how the server was implemented.</p>
<p>The commands available are given here in alphabetical order.</p>
<p>? [command]</p>
<p>If <i>command</i> is specified, the ? command will display a brief informative message about the specified command. If no command is specified, a list of available commands will be displayed.</p>
<p>! [shell command]</p>
<p>If <i>shell command</i> is specified, the ! command will execute a shell locally and run the specified shell command. If no command is specified, a local shell will be run.</p>
<p>allinfo file</p>
<p>The client will request that the server return all known information about a file or directory (including streams).</p>
<p>altname file</p>
<p>The client will request that the server return the &quot;alternate&quot; name (the 8.3 name) for a file or directory.</p>
<p>archive &lt;number&gt;</p>
<p>Sets the archive level when operating on files. 0 means ignore the archive bit, 1 means only operate on files with this bit set, 2 means only operate on files with this bit set and reset it after operation, 3 means operate on all files and reset it after operation. The default is 0.</p>
<p>backup</p>
<p>Toggle the state of the &quot;backup intent&quot; flag sent to the server on directory listings and file opens. If the &quot;backup intent&quot; flag is true, the server will try and bypass some file system checks if the user has been granted SE_BACKUP or SE_RESTORE privileges. This state is useful when performing a backup or restore operation.</p>
<p>blocksize &lt;number&gt;</p>
<p>Sets the blocksize parameter for a tar operation. The default is 20. Causes tar file to be written out in blocksize*TBLOCK (normally 512 byte) units.</p>
<p>cancel jobid0 [jobid1] ... [jobidN]</p>
<p>The client will request that the server cancel the printjobs identified by the given numeric print job ids.</p>
<p>case_sensitive</p>
<p>Toggles the setting of the flag in SMB packets that tells the server to treat filenames as case sensitive. Set to OFF by default (tells file server to treat filenames as case insensitive). Only currently affects Samba 3.0.5 and above file servers with the case sensitive parameter set to auto in the smb.conf.</p>
<p>cd &lt;directory name&gt;</p>
<p>If &quot;directory name&quot; is specified, the current working directory on the server will be changed to the directory specified. This operation will fail if for any reason the specified directory is inaccessible.</p><p>If no directory name is specified, the current working directory on the server will be reported.</p> <p>chmod file mode in octal</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. The client requests that the server change the UNIX permissions to the given octal mode, in standard UNIX format.</p>
<p>chown file uid gid</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. The client requests that the server change the UNIX user and group ownership to the given decimal values. Note there is currently no way to remotely look up the UNIX uid and gid values for a given name. This may be addressed in future versions of the CIFS UNIX extensions.</p>
<p>close &lt;fileid&gt;</p>
<p>Closes a file explicitly opened by the open command. Used for internal Samba testing purposes.</p>
<p>del &lt;mask&gt;</p>
<p>The client will request that the server attempt to delete all files matching <i>mask</i> from the current working directory on the server.</p>
<p>deltree &lt;mask&gt;</p>
<p>The client will request that the server attempt to delete all files and directories matching <i>mask</i> from the current working directory on the server. Note this will recursively delete files and directories within the directories selected even without the recurse command being set. If any of the delete requests fail the command will stop processing at that point, leaving files and directories not yet processed untouched. This is by design.</p>
<p>dir &lt;mask&gt;</p>
<p>A list of the files matching <i>mask</i> in the current working directory on the server will be retrieved from the server and displayed.</p>
<p>du &lt;filename&gt;</p>
<p>Does a directory listing and then prints out the current disk usage and free space on a share.</p>
<p>echo &lt;number&gt; &lt;data&gt;</p>
<p>Does an SMBecho request to ping the server. Used for internal Samba testing purposes.</p>
<p>exit</p>
<p>Terminate the connection with the server and exit from the program.</p>
<p>get &lt;remote file name&gt; [local file name]</p>
<p>Copy the file called remote file name from the server to the machine running the client. If specified, name the local copy local file name. Note that all transfers in smbclient are binary. See also the lowercase command.</p>
<p>getfacl &lt;filename&gt;</p>
<p>Requires the server support the UNIX extensions. Requests and prints the POSIX ACL on a file.</p>
<p>hardlink &lt;src&gt; &lt;dest&gt;</p>
<p>Creates a hardlink on the server using Windows CIFS semantics.</p>
<p>help [command]</p>
<p>See the ? command above.</p>
<p>history</p>
<p>Displays the command history.</p>
<p>iosize &lt;bytes&gt;</p>
<p>When sending or receiving files, smbclient uses an internal buffer sized by the maximum number of allowed requests to the connected server. This command allows this size to be set to any range between 0 (which means use the default server controlled size) bytes and 16776960 (0xFFFF00) bytes. Using the server controlled size is the most efficient as smbclient will pipeline as many simultaneous reads or writes needed to keep the server as busy as possible. Setting this to any other size will slow down the transfer.</p>
<p>lcd [directory name]</p>
<p>If <i>directory name</i> is specified, the current working directory on the local machine will be changed to the directory specified. This operation will fail if for any reason the specified directory is inaccessible.</p><p>If no directory name is specified, the name of the current working directory on the local machine will be reported.</p> <p>link target linkname</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. The client requests that the server create a hard link between the linkname and target files. The linkname file must not exist.</p>
<p>listconnect</p>
<p>Show the current connections held for DFS purposes.</p>
<p>lock &lt;filenum&gt; &lt;r|w&gt; &lt;hex-start&gt; &lt;hex-len&gt;</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. Tries to set a POSIX fcntl lock of the given type on the given range. Used for internal Samba testing purposes.</p>
<p>logon &lt;username&gt; &lt;password&gt;</p>
<p>Establishes a new vuid for this session by logging on again. Replaces the current vuid. Prints out the new vuid. Used for internal Samba testing purposes.</p>
<p>logoff</p>
<p>Logs the user off the server, closing the session. Used for internal Samba testing purposes.</p>
<p>lowercase</p>
<p>Toggle lowercasing of filenames for the get and mget commands.</p><p>When lowercasing is toggled ON, local filenames are converted to lowercase when using the get and mget commands. This is often useful when copying (say) MSDOS files from a server, because lowercase filenames are the norm on UNIX systems.</p> <p>ls &lt;mask&gt;</p>
<p>See the dir command above.</p>
<p>mask &lt;mask&gt;</p>
<p>This command allows the user to set up a mask which will be used during recursive operation of the mget and mput commands.</p><p>The masks specified to the mget and mput commands act as filters for directories rather than files when recursion is toggled ON.</p>
<p>The mask specified with the mask command is necessary to filter files within those directories. For example, if the mask specified in an mget command is &quot;source*&quot; and the mask specified with the mask command is &quot;*.c&quot; and recursion is toggled ON, the mget command will retrieve all files matching &quot;*.c&quot; in all directories below and including all directories matching &quot;source*&quot; in the current working directory.</p>
<p>Note that the value for mask defaults to blank (equivalent to &quot;*&quot;) and remains so until the mask command is used to change it. It retains the most recently specified value indefinitely. To avoid unexpected results it would be wise to change the value of mask back to &quot;*&quot; after using the mget or mput commands.</p> <p>md &lt;directory name&gt;</p>
<p>See the mkdir command.</p>
<p>mget &lt;mask&gt;</p>
<p>Copy all files matching <i>mask</i> from the server to the machine running the client.</p><p>Note that <i>mask</i> is interpreted differently during recursive operation and non-recursive operation - refer to the recurse and mask commands for more information. Note that all transfers in smbclient are binary. See also the lowercase command.</p> <p>mkdir &lt;directory name&gt;</p>
<p>Create a new directory on the server (user access privileges permitting) with the specified name.</p>
<p>more &lt;file name&gt;</p>
<p>Fetch a remote file and view it with the contents of your PAGER environment variable.</p>
<p>mput &lt;mask&gt;</p>
<p>Copy all files matching <i>mask</i> in the current working directory on the local machine to the current working directory on the server.</p><p>Note that <i>mask</i> is interpreted differently during recursive operation and non-recursive operation - refer to the recurse and mask commands for more information. Note that all transfers in smbclient are binary.</p> <p>notify &lt;dir name&gt;</p>
<p>Query a directory for change notifications. This command issues a recursive filechangenotify call for all possible changes. As changes come in will print one line per change. See https://msdn.microsoft.com/en-us/library/dn392331.aspx for a description of the action numbers that this command prints.</p><p>This command never ends, it waits for event indefinitely.</p> <p>posix</p>
<p>Query the remote server to see if it supports the CIFS UNIX extensions and prints out the list of capabilities supported. If so, turn on POSIX pathname processing and large file read/writes (if available),.</p>
<p>posix_encrypt &lt;domain&gt; &lt;username&gt; &lt;password&gt;</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. Attempt to negotiate SMB encryption on this connection. If smbclient connected with kerberos credentials (-k) the arguments to this command are ignored and the kerberos credentials are used to negotiate GSSAPI signing and sealing instead. See also the -e option to smbclient to force encryption on initial connection. This command is new with Samba 3.2.</p>
<p>posix_open &lt;filename&gt; &lt;octal mode&gt;</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. Opens a remote file using the CIFS UNIX extensions and prints a fileid. Used for internal Samba testing purposes.</p>
<p>posix_mkdir &lt;directoryname&gt; &lt;octal mode&gt;</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. Creates a remote directory using the CIFS UNIX extensions with the given mode.</p>
<p>posix_rmdir &lt;directoryname&gt;</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. Deletes a remote directory using the CIFS UNIX extensions.</p>
<p>posix_unlink &lt;filename&gt;</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. Deletes a remote file using the CIFS UNIX extensions.</p>
<p>posix_whoami</p>
<p>Query the remote server for the user token using the CIFS UNIX extensions WHOAMI call. Prints out the guest status, user, group, group list and sid list that the remote server is using on behalf of the logged on user.</p>
<p>print &lt;file name&gt;</p>
<p>Print the specified file from the local machine through a printable service on the server.</p>
<p>prompt</p>
<p>Toggle prompting for filenames during operation of the mget and mput commands.</p><p>When toggled ON, the user will be prompted to confirm the transfer of each file during these commands. When toggled OFF, all specified files will be transferred without prompting.</p> <p>put &lt;local file name&gt; [remote file name]</p>
<p>Copy the file called local file name from the machine running the client to the server. If specified, name the remote copy remote file name. Note that all transfers in smbclient are binary. See also the lowercase command.</p>
<p>queue</p>
<p>Displays the print queue, showing the job id, name, size and current status.</p>
<p>quit</p>
<p>See the exit command.</p>
<p>readlink symlinkname</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. Print the value of the symlink &quot;symlinkname&quot;.</p>
<p>rd &lt;directory name&gt;</p>
<p>See the rmdir command.</p>
<p>recurse</p>
<p>Toggle directory recursion for the commands mget and mput.</p><p>When toggled ON, these commands will process all directories in the source directory (i.e., the directory they are copying from ) and will recurse into any that match the mask specified to the command. Only files that match the mask specified using the mask command will be retrieved. See also the mask command.</p>
<p>When recursion is toggled OFF, only files from the current working directory on the source machine that match the mask specified to the mget or mput commands will be copied, and any mask specified using the mask command will be ignored.</p> <p>rename &lt;old filename&gt; &lt;new filename&gt; [-f]</p>
<p>Rename files in the current working directory on the server from <i>old filename</i> to <i>new filename</i>. The optional -f switch allows for superseding the destination file, if it exists. This is supported by NT1 protocol dialect and SMB2 protocol family.</p>
<p>rm &lt;mask&gt;</p>
<p>Remove all files matching <i>mask</i> from the current working directory on the server.</p>
<p>rmdir &lt;directory name&gt;</p>
<p>Remove the specified directory (user access privileges permitting) from the server.</p>
<p>scopy &lt;source filename&gt; &lt;destination filename&gt;</p>
<p>Attempt to copy a file on the server using the most efficient server-side copy calls. Falls back to using read then write if server doesn't support server-side copy.</p>
<p>setmode &lt;filename&gt; &lt;perm=[+|\-]rsha&gt;</p>
<p>A version of the DOS attrib command to set file permissions. For example:</p><p>setmode myfile +r</p>
<p>would make myfile read only.</p> <p>showconnect</p>
<p>Show the currently active connection held for DFS purposes.</p>
<p>stat file</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. The client requests the UNIX basic info level and prints out the same info that the Linux stat command would about the file. This includes the size, blocks used on disk, file type, permissions, inode number, number of links and finally the three timestamps (access, modify and change). If the file is a special file (symlink, character or block device, fifo or socket) then extra information may also be printed.</p>
<p>symlink target linkname</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. The client requests that the server create a symbolic hard link between the target and linkname files. The linkname file must not exist. Note that the server will not create a link to any path that lies outside the currently connected share. This is enforced by the Samba server.</p>
<p>tar &lt;c|x&gt;[IXbgNa]</p>
<p>Performs a tar operation - see the <i>-T</i> command line option above. Behavior may be affected by the tarmode command (see below). Using g (incremental) and N (newer) will affect tarmode settings. Note that using the &quot;-&quot; option with tar x may not work - use the command line option instead.</p>
<p>blocksize &lt;blocksize&gt;</p>
<p>Blocksize. Must be followed by a valid (greater than zero) blocksize. Causes tar file to be written out in <i>blocksize</i>*TBLOCK (512 byte) blocks.</p>
<p>tarmode &lt;full|inc|reset|noreset|system|nosystem|hidden|nohidden|verbose|noverbose&gt;</p>
<p>Changes tar's behavior with regard to DOS attributes. There are 4 modes which can be turned on or off.</p><p>Incremental mode (default off). When off (using full) tar will back up everything regardless of the <i>archive</i> bit setting. When on (using inc), tar will only back up files with the archive bit set.</p>
<p>Reset mode (default off). When on (using reset), tar will remove the archive bit on all files it backs up (implies read/write share). Use noreset to turn off.</p>
<p>System mode (default on). When off, tar will not backup system files. Use nosystem to turn off.</p>
<p>Hidden mode (default on). When off, tar will not backup hidden files. Use nohidden to turn off.</p> <p>timeout &lt;per-operation timeout in seconds&gt;</p>
<p>This allows the user to tune the default timeout used for each SMB request. The default setting is 20 seconds. Increase it if requests to the server sometimes time out. This can happen when SMB3 encryption is selected and smbclient is overwhelming the server with requests.</p>
<p>unlock &lt;filenum&gt; &lt;hex-start&gt; &lt;hex-len&gt;</p>
<p>This command depends on the server supporting the CIFS UNIX extensions and will fail if the server does not. Tries to unlock a POSIX fcntl lock on the given range. Used for internal Samba testing purposes.</p>
<p>volume</p>
<p>Prints the current volume name of the share.</p>
<p>vuid &lt;number&gt;</p>
<p>Changes the currently used vuid in the protocol to the given arbitrary number. Without an argument prints out the current vuid being used. Used for internal Samba testing purposes.</p>
<p>tcon &lt;sharename&gt;</p>
<p>Establishes a new tree connect (connection to a share). Replaces the current tree connect. Prints the new tid (tree id). Used for internal Samba testing purposes.</p>
<p>tdis</p>
<p>Close the current share connection (tree disconnect). Used for internal Samba testing purposes.</p>
<p>tid &lt;number&gt;</p>
<p>Changes the current tree id (tid) in the protocol to a new arbitrary number. Without an argument, it prints out the tid currently used. Used for internal Samba testing purposes.</p>
<p>utimes &lt;filename&gt; &lt;create time&gt; &lt;access time&gt; &lt;write time&gt; &lt; change time&gt;</p>
<p>Changes the timestamps on a file by name. Times should be specified in the format [YY]YY:MM:DD-HH:MM:SS or -1 for no change.</p> <h2>NOTES</h2>
<p>Some servers are fussy about the case of supplied usernames, passwords, share names (AKA service names) and machine names. If you fail to connect try giving all parameters in uppercase.</p>
<p>It is often necessary to use the -n option when connecting to some types of servers. For example OS/2 LanManager insists on a valid NetBIOS name being used, so you need to supply a valid name that would be known to the server.</p>
<p>smbclient supports long file names where the server supports the LANMAN2 protocol or above.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>See the --user and --password options for details on ways to specify a username and password via an environment variable.</p> <h2>INSTALLATION</h2>
<p>The location of the client program is a matter for individual system administrators. The following are thus suggestions only.</p>
<p>It is recommended that the smbclient software be installed in the /usr/local/samba/bin/ or /usr/samba/bin/ directory, this directory readable by all, writeable only by root. The client program itself should be executable by all. The client should <i>NOT</i> be setuid or setgid!</p>
<p>The client log files should be put in a directory readable and writeable only by the user.</p>
<p>To test the client, you will need to know the name of a running SMB/CIFS server. It is possible to run <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8) as an ordinary user - running that server as a daemon on a user-accessible port (typically any port number over 1024) would provide a suitable test server.</p> <h2>DIAGNOSTICS</h2>
<p>Most diagnostics issued by the client are logged in a specified log file. The log file name is specified at compile time, but may be overridden on the command line.</p>
<p>The number and nature of diagnostics available depends on the debug level used by the client. If you have problems, set the debug level to 3 and peruse the log files.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
