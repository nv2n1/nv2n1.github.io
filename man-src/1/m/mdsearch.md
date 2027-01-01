---
title: "mdsearch(1)"
name: "mdsearch"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdsearch/"
description: "mdsearch – Run Spotlight searches against an SMB server"
---

<p>mdsearch – Run Spotlight searches against an SMB server</p> <h2>SYNOPSIS</h2>
<pre><code>mdfine {server} {sharename} {query} [-p, --path=STRING] [-L, --live] [-?|--help] [--usage] [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout] [--configfile=CONFIGFILE] [--option=name=value] [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full] [-R|--name-resolve=NAME-RESOLVE-ORDER] [-O|--socket-options=SOCKETOPTIONS] [-m|--max-protocol=MAXPROTOCOL] [-n|--netbiosname=NETBIOSNAME] [--netbios-scope=SCOPE] [-W|--workgroup=WORKGROUP] [--realm=REALM] [-U|--user=[DOMAIN/]USERNAME[%PASSWORD]] [-N|--no-pass] [--password=STRING] [--pw-nt-hash] [-A|--authentication-file=FILE] [-P|--machine-pass] [--simple-bind-dn=DN] [--use-kerberos=desired|required|off] [--use-krb5-ccache=CCACHE] [--use-winbind-ccache] [--client-protection=sign|encrypt|off] [-V|--version]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b>samba</b>(1) suite.</p>
<p>mdsearch is a simple utility to run Spotlight searches against an SMB server that runs the Spotlight <i>mdssvc</i> RPC service.</p> <h2>OPTIONS</h2>
<p>server</p>
<p>The SMB server name or IP address to connect to.</p>
<p>sharename</p>
<p>The name of a share on the server.</p>
<p>query</p>
<p>The query expression syntax is a simplified form of filename globbing familiar to shell users. Queries have the following format:</p><p>attribute==&quot;value&quot;</p>
<p>For queries against a Samba server with Spotlight enabled using the Elasticsearch backend, the list of supported metadata attributes is given by the JSON attribute mapping file, typically installed at /usr/share/samba/mdssvc/elasticsearch_mappings.json</p> <p>-p PATH, --path=PATH</p>
<p>Server side path to search, defaults to <i>&quot;/&quot;</i></p>
<p>-L, --live</p>
<p>Query remains running.</p>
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
<p>-U|--user=[DOMAIN\]USERNAME[%PASSWORD]</p>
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
<p>In case you need more fine grained control you can use: --option=clientsmbencrypt=OPTION, --option=clientipcsigning=OPTION, --option=clientsigning=OPTION.</p> <h2>EXAMPLES</h2>
<p>Search all indexed metadata attributes, exact match:</p>
 <pre>      '*==&quot;Samba&quot;'</pre> <p>Search all indexed metadata attributes, prefix match:</p>
 <pre>      '*==&quot;Samba*&quot;'</pre> <p>Search by filename:</p>
 <pre>      'kMDItemFSName==&quot;Samba*&quot;'</pre> <p>Search by date:</p>
 <pre>      'kMDItemFSContentChangeDate&lt;$time.iso(2018-10-01T10:00:00Z)'</pre> <p>Search files's content:</p>
 <pre>      'kMDItemTextContent==&quot;Samba*&quot;'</pre> <p>Expressions:</p>
 <pre>      kMDItemFSName==&quot;Samba*&quot;||kMDItemTextContent==&quot;Tango*&quot;'</pre> <h2>SEE ALSO</h2>
<p>File Metadata Search Programming Guide https://developer.apple.com/library/archive/documentation/Carbon/Conceptual/SpotlightQuery/Concepts/Introduction.html</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The mdsearch manpage was written by Ralph Boehme.</p>
