---

title: "smbcacls(1)"
name: "smbcacls"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smbcacls/"
description: "smbcacls – Set or get ACLs on an NT file or directory names"
---

<p>smbcacls – Set or get ACLs on an NT file or directory names</p> <h2>SYNOPSIS</h2>
<pre><code>smbcacls {//server/share} {/filename} [-D|--delete=ACL] [-M|--modify=ACL] [-a|--add=ACL] [-S|--set=ACLS] [-C|--chown=USERNAME] [-G|--chgrp=GROUPNAME] [-I|--inherit=STRING] [--recurse] [--propagate-inheritance] [--save=savefile] [--restore=restorefile] [--numeric] [--sddl] [--query-security-info=INT] [--set-security-info=INT] [-t|--test-args] [--domain-sid=SID] [-x|--maximum-access] [-?|--help] [--usage] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout] [--configfile=CONFIGFILE] [--option=name=value] [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full] [-R|--name-resolve=NAME-RESOLVE-ORDER] [-O|--socket-options=SOCKETOPTIONS] [-m|--max-protocol=MAXPROTOCOL] [-n|--netbiosname=NETBIOSNAME] [--netbios-scope=SCOPE] [-W|--workgroup=WORKGROUP] [--realm=REALM] [-U|--user=[DOMAIN/]USERNAME[%PASSWORD]] [-N|--no-pass] [--password=STRING] [--pw-nt-hash] [-A|--authentication-file=FILE] [-P|--machine-pass] [--simple-bind-dn=DN] [--use-kerberos=desired|required|off] [--use-krb5-ccache=CCACHE] [--use-winbind-ccache] [--client-protection=sign|encrypt|off] [-V|--version]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The smbcacls program manipulates NT Access Control Lists (ACLs) on SMB file shares. An ACL comprises zero or more Access Control Entries (ACEs), which define access restrictions for a specific user or group.</p> <h2>OPTIONS</h2>
<p>The following options are available to the smbcacls program. The format of ACLs is described in the section ACL FORMAT</p>
<p>-a|--add acl</p>
<p>Add the entries specified to the ACL. Existing access control entries are unchanged.</p>
<p>-M|--modify acl</p>
<p>Modify the mask value (permissions) for the ACEs specified on the command line. An error will be printed for each ACE specified that was not already present in the object's ACL.</p>
<p>-D|--delete acl</p>
<p>Delete any ACEs specified on the command line. An error will be printed for each ACE specified that was not already present in the object's ACL.</p>
<p>-S|--set acl</p>
<p>This command sets the ACL on the object with only what is specified on the command line. Any existing ACL is erased. Note that the ACL specified must contain at least a revision, type, owner and group for the call to succeed.</p>
<p>-C|--chown name</p>
<p>The owner of a file or directory can be changed to the name given using the <i>-C</i> option. The name can be a sid in the form S-1-x-y-z or a name resolved against the server specified in the first argument.</p><p>This command is a shortcut for -M OWNER:name.</p> <p>-G|--chgrp name</p>
<p>The group owner of a file or directory can be changed to the name given using the <i>-G</i> option. The name can be a sid in the form S-1-x-y-z or a name resolved against the server specified n the first argument.</p><p>This command is a shortcut for -M GROUP:name.</p> <p>-I|--inherit allow|remove|copy</p>
<p>Set or unset the windows &quot;Allow inheritable permissions&quot; check box using the <i>-I</i> option. To set the check box pass allow. To unset the check box pass either remove or copy. Remove will remove all inherited ACEs. Copy will copy all the inherited ACEs.</p>
<p>--propagate-inheritance</p>
<p>Add, modify, delete or set ACEs on an entire directory tree according to the inheritance flags. Refer to the INHERITANCE section for details.</p>
<p>--save savefile</p>
<p>stores the DACLs in sddl format of the specified file or folder for later use with restore. SACLS, owner or integrity labels are not stored.</p>
<p>--restore savefile</p>
<p>applies the stored DACLS to files in directory.</p>
<p>--recurse</p>
<p>indicates the operation is performed on directory and all files/directories below. (only applies to save option)</p>
<p>--numeric</p>
<p>This option displays all ACL information in numeric format. The default is to convert SIDs to names and ACE types and masks to a readable string format.</p>
<p>-m|--max-protocol PROTOCOL_NAME</p>
<p>This allows the user to select the highest SMB protocol level that smbcacls will use to connect to the server. By default this is set to NT1, which is the highest available SMB1 protocol. To connect using SMB2 or SMB3 protocol, use the strings SMB2 or SMB3 respectively. Note that to connect to a Windows 2012 server with encrypted transport selecting a max-protocol of SMB3 is required.</p>
<p>-t|--test-args</p>
<p>Don't actually do anything, only validate the correctness of the arguments.</p>
<p>--query-security-info FLAGS</p>
<p>The security-info flags for queries.</p>
<p>--set-security-info FLAGS</p>
<p>The security-info flags for queries.</p>
<p>--sddl</p>
<p>Output and input acls in sddl format.</p>
<p>--domain-sid SID</p>
<p>SID used for sddl processing.</p>
<p>-x|--maximum-access</p>
<p>When displaying an ACL additionally query the server for effective maximum permissions. Note that this is only supported with SMB protocol version 2 or higher.</p>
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
<p>In case you need more fine grained control you can use: --option=clientsmbencrypt=OPTION, --option=clientipcsigning=OPTION, --option=clientsigning=OPTION.</p> <h2>ACL FORMAT</h2>
<p>The format of an ACL is one or more entries separated by either commas or newlines. An ACL entry is one of the following:</p>
 <pre> 
REVISION:&lt;revision number&gt;
OWNER:&lt;sid or name&gt;
GROUP:&lt;sid or name&gt;
ACL:&lt;sid or name&gt;:&lt;type&gt;/&lt;flags&gt;/&lt;mask&gt;</pre> <p>Control bits related to automatic inheritance</p> 
<p>•<i>OD</i> - &quot;Owner Defaulted&quot; - Indicates that the SID of the owner of the security descriptor was provided by a default mechanism.</p>

<p>•<i>GD</i> - &quot;Group Defaulted&quot; - Indicates that the SID of the security descriptor group was provided by a default mechanism.</p>

<p>•<i>DP</i> - &quot;DACL Present&quot; - Indicates a security descriptor that has a discretionary access control list (DACL).</p>

<p>•<i>DD</i> - &quot;DACL Defaulted&quot; - Indicates a security descriptor with a default DACL.</p>

<p>•<i>SP</i> - &quot;SACL Present&quot; - Indicates a security descriptor that has a system access control list (SACL).</p>

<p>•<i>SD</i> - &quot;SACL Defaulted&quot; - A default mechanism, rather than the original provider of the security descriptor, provided the SACL.</p>

<p>•<i>DT</i> - &quot;DACL Trusted&quot;</p>

<p>•<i>SS</i> - &quot;Server Security&quot;</p>

<p>•<i>DR</i> - &quot;DACL Inheritance Required&quot; - Indicates a required security descriptor in which the DACL is set up to support automatic propagation of inheritable access control entries (ACEs) to existing child objects.</p>

<p>•<i>SR</i> - &quot;SACL Inheritance Required&quot; - Indicates a required security descriptor in which the SACL is set up to support automatic propagation of inheritable ACEs to existing child objects.</p>

<p>•<i>DI</i> - &quot;DACL Auto Inherited&quot; - Indicates a security descriptor in which the DACL is set up to support automatic propagation of inheritable access control entries (ACEs) to existing child objects.</p>

<p>•<i>SI</i> - &quot;SACL Auto Inherited&quot; - Indicates a security descriptor in which the SACL is set up to support automatic propagation of inheritable ACEs to existing child objects.</p>

<p>•<i>PD</i> - &quot;DACL Protected&quot; - Prevents the DACL of the security descriptor from being modified by inheritable ACEs.</p>

<p>•<i>PS</i> - &quot;SACL Protected&quot; - Prevents the SACL of the security descriptor from being modified by inheritable ACEs.</p>

<p>•<i>RM</i> - &quot;RM Control Valid&quot; - Indicates that the resource manager control is valid.</p>

<p>•<i>SR</i> - &quot;Self Relative&quot; - Indicates a self-relative security descriptor.</p>
 <p>The revision of the ACL specifies the internal Windows NT ACL revision for the security descriptor. If not specified it defaults to 1. Using values other than 1 may cause strange behaviour.</p>
<p>The owner and group specify the owner and group sids for the object. If a SID in the format S-1-x-y-z is specified this is used, otherwise the name specified is resolved using the server on which the file or directory resides.</p>
<p>ACEs are specified with an &quot;ACL:&quot; prefix, and define permissions granted to an SID. The SID again can be specified in S-1-x-y-z format or as a name in which case it is resolved against the server on which the file or directory resides. The type, flags and mask values determine the type of access granted to the SID.</p>
<p>The type can be either ALLOWED or DENIED to allow/deny access to the SID.</p>
<p>The flags field defines how the ACE should be considered when performing inheritance. smbcacls uses these flags when run with <i>--propagate-inheritance</i>.</p>
<p>Flags can be specified as decimal or hexadecimal values, or with the respective (XX) aliases, separated by a vertical bar &quot;|&quot;.</p> 
<p>•<i>(OI)</i> Object Inherit 0x1</p>

<p>•<i>(CI)</i> Container Inherit 0x2</p>

<p>•<i>(NP)</i> No Propagate Inherit 0x4</p>

<p>•<i>(IO)</i> Inherit Only 0x8</p>

<p>•<i>(I)</i> ACE was inherited 0x10</p>
 <p>The mask is a value which expresses the access right granted to the SID. It can be given as a decimal or hexadecimal value, or by using one of the following text strings which map to the NT file permissions of the same name.</p> 
<p>•<i>R</i> - Allow read access</p>

<p>•<i>W</i> - Allow write access</p>

<p>•<i>X</i> - Execute permission on the object</p>

<p>•<i>D</i> - Delete the object</p>

<p>•<i>P</i> - Change permissions</p>

<p>•<i>O</i> - Take ownership</p>
 <p>The following combined permissions can be specified:</p> 
<p>•<i>READ</i> - Equivalent to 'RX' permissions</p>

<p>•<i>CHANGE</i> - Equivalent to 'RXWD' permissions</p>

<p>•<i>FULL</i> - Equivalent to 'RWXDPO' permissions</p> <h2>INHERITANCE</h2>
<p>Per-ACE inheritance flags can be set in the ACE flags field. By default, inheritable ACEs e.g. those marked for object inheritance (OI) or container inheritance (CI), are not propagated to sub-files or folders. However, with the <i>--propagate-inheritance</i> argument specified, such ACEs are automatically propagated according to some inheritance rules.</p> 
<p>•Inheritable (OI)(OI) ACE flags can only be applied to folders.</p>

<p>•Any inheritable ACEs applied to sub-files or folders are marked with the inherited (I) flag. Inheritable ACE(s) are applied to folders unless the no propagation (NP) flag is set.</p>

<p>•When an ACE with the (OI) flag alone set is propagated to a child folder the inheritance only flag (IO) is also applied. This indicates the permissions associated with the ACE don't apply to the folder itself (only to it's child files). When applying the ACE to a child file the ACE is inherited as normal.</p>

<p>•When an ace with the (CI) flag alone set is propagated to a child file there is no effect, when propagated to a child folder it is inherited as normal.</p>

<p>•When an ACE that has both (OI) &amp; (CI) flags set the ACE is inherited as normal by both folders and files.</p>
 <p>(OI)(READ) added to parent folder</p>
 <pre>+-parent/        (OI)(READ)
| +-file.1       (I)(READ)
| +-nested/      (OI)(IO)(I)(READ)
  |   +-file.2   (I)(READ)</pre> <p>(CI)(READ) added to parent folder</p>
 <pre>+-parent/        (CI)(READ)
| +-file.1
| +-nested/      (CI)(I)(READ)
  |   +-file.2</pre> <p>(OI)(CI)(READ) added to parent folder</p>
 <pre>+-parent/        (OI)(CI)(READ)
| +-file.1       (I)(READ)
| +-nested/      (OI)(CI)(I)(READ)
  |   +-file.2   (I)(READ)</pre> <p>(OI)(NP)(READ) added to parent folder</p>
 <pre>+-oi_dir/        (OI)(NP)(READ)
| +-file.1       (I)(READ)
| +-nested/
|   +-file.2</pre> <p>(CI)(NP)(READ) added to parent folder</p>
 <pre>+-oi_dir/        (CI)(NP)(READ)
| +-file.1
| +-nested/      (I)(READ)
|   +-file.2</pre> <p>(OI)(CI)(NP)(READ) added to parent folder</p>
 <pre>+-parent/        (CI)(OI)(NP)(READ)
| +-file.1       (I)(READ)
| +-nested/      (I)(READ)
|   +-file.2</pre> <p>Files and folders with protected ACLs do not allow inheritable permissions (set with <i>-I</i>). Such objects will not receive ACEs flagged for inheritance with (CI) or (OI).</p> <h2>EXIT STATUS</h2>
<p>The smbcacls program sets the exit status depending on the success or otherwise of the operations performed. The exit status may be one of the following values.</p>
<p>If the operation succeeded, smbcacls returns and exit status of 0. If smbcacls couldn't connect to the specified server, or there was an error getting or setting the ACLs, an exit status of 1 is returned. If there was an error parsing any command line arguments, an exit status of 2 is returned.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>smbcacls was written by Andrew Tridgell and Tim Potter.</p>
<p>The conversion to DocBook for Samba 2.2 was done by Gerald Carter. The conversion to DocBook XML 4.2 for Samba 3.0 was done by Alexander Bokovoy.</p>
