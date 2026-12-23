---

title: "sharesec(1)"
name: "sharesec"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sharesec/"
description: "sharesec – Set or get share ACLs"
---

<p>sharesec – Set or get share ACLs</p> <h2>SYNOPSIS</h2>
<pre><code>sharesec {sharename} [-r, --remove=ACL]
    [-m, --modify=ACL] [-a, --add=ACL] [-R, --replace=ACLs]
    [-D, --delete] [-v, --view] [--view-all]
    [-M, --machine-sid] [-F, --force]
    [-d, --debuglevel=DEBUGLEVEL] [-s, --configfile=CONFIGFILE]
    [-l, --log-basename=LOGFILEBASE] [-S, --setsddl=STRING]
    [--viewsddl] [-?|--help] [--usage] [-d|--debuglevel=DEBUGLEVEL]
    [--debug-stdout] [--configfile=CONFIGFILE] [--option=name=value]
    [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The sharesec program manipulates share permissions on SMB file shares.</p> <h2>OPTIONS</h2>
<p>The following options are available to the sharesec program. The format of ACLs is described in the section ACL FORMAT</p>
<p>-a|--add=ACL</p>
<p>Add the ACEs specified to the ACL list.</p>
<p>-D|--delete</p>
<p>Delete the entire security descriptor.</p>
<p>-F|--force</p>
<p>Force storing the ACL.</p>
<p>-m|--modify=ACL</p>
<p>Modify existing ACEs.</p>
<p>-M|--machine-sid</p>
<p>Initialize the machine SID.</p>
<p>-r|--remove=ACL</p>
<p>Remove ACEs.</p>
<p>-R|--replace=ACLS</p>
<p>Overwrite an existing share permission ACL.</p>
<p>-v|--view</p>
<p>List a share acl</p>
<p>--view-all</p>
<p>List all share acls</p>
<p>-S|--setsddl=STRING</p>
<p>Set security descriptor by providing ACL in SDDL format.</p>
<p>--viewsddl</p>
<p>List a share acl in SDDL format.</p>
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
<p>Set the <b>smb.conf</b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
<p>-l|--log-basename=logdirectory</p>
<p>Base directory name for log/debug files. The extension <b>&quot;.progname&quot;</b> will be appended (e.g. log.smbclient, log.smbd, etc...). The log file is never removed by the client.</p>
<p>--leak-report</p>
<p>Enable talloc leak reporting on exit.</p>
<p>--leak-report-full</p>
<p>Enable full talloc leak reporting on exit.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p> <h2>ACL FORMAT</h2>
<p>The format of an ACL is one or more ACL entries separated by either commas or newlines. An ACL entry is one of the following:</p>
 <pre>	REVISION:&lt;revision number&gt;
	OWNER:&lt;sid or name&gt;
	GROUP:&lt;sid or name&gt;
	ACL:&lt;sid or name&gt;:&lt;type&gt;/&lt;flags&gt;/&lt;mask&gt;</pre> <p>The revision of the ACL specifies the internal Windows NT ACL revision for the security descriptor. If not specified it defaults to 1. Using values other than 1 may cause strange behaviour.</p>
<p>The owner and group specify the owner and group SIDs for the object. Share ACLs do not specify an owner or a group, so these fields are empty.</p>
<p>ACLs specify permissions granted to the SID. This SID can be specified in S-1-x-y-z format or as a name in which case it is resolved against the server on which the file or directory resides. The type, flags and mask values determine the type of access granted to the SID.</p>
<p>The type can be either ALLOWED or DENIED to allow/deny access to the SID. The flags values are generally zero for share ACLs.</p>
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

<p>•<i>FULL</i> - Equivalent to 'RWXDPO' permissions</p> <h2>EXIT STATUS</h2>
<p>The sharesec program sets the exit status depending on the success or otherwise of the operations performed. The exit status may be one of the following values.</p>
<p>If the operation succeeded, sharesec returns and exit status of 0. If sharesec couldn't connect to the specified server, or there was an error getting or setting the ACLs, an exit status of 1 is returned. If there was an error parsing any command line arguments, an exit status of 2 is returned.</p> <h2>EXAMPLES</h2>
<p>Add full access for SID <i>S-1-5-21-1866488690-1365729215-3963860297-17724</i> on <i>share</i>:</p>
 <pre>	host:~ # sharesec share -a S-1-5-21-1866488690-1365729215-3963860297-17724:ALLOWED/0/FULL</pre> <p>List all ACEs for <i>share</i>:</p>
 <pre>	host:~ # sharesec share -v
	REVISION:1
	CONTROL:SR|DP
	OWNER:
	GROUP:
	ACL:S-1-1-0:ALLOWED/0x0/FULL
	ACL:S-1-5-21-1866488690-1365729215-3963860297-17724:ALLOWED/0x0/FULL</pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
