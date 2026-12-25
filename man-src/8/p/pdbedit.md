---
title: "pdbedit(8)"
name: "pdbedit"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pdbedit/"
description: "pdbedit – manage the SAM database (Database of Samba Users)"
---

<p>pdbedit – manage the SAM database (Database of Samba Users)</p> <h2>SYNOPSIS</h2>
<pre><code>pdbedit [-L|--list] [-v|--verbose] [-w|--smbpasswd-style]
    [-u|--user=USER] [-N|--account-desc=STRING] [-f|--fullname=STRING]
    [-h|--homedir=STRING] [-D|--drive=STRING] [-S|--script=STRING]
    [-p|--profile=STRING] [-I|--domain=STRING] [-U|--user SID=STRING]
    [-M|--machine SID=STRING] [-a|--create] [-r|--modify] [-m|--machine]
    [-x|--delete] [-b|--backend=STRING] [-i|--import=STRING]
    [-e|--export=STRING] [-g|--group] [-y|--policies] [--policies-reset]
    [-P|--account-policy=STRING] [-C|--value=LONG] [-c|--account-control=STRING]
    [--force-initialized-passwords] [-z|--bad-password-count-reset]
    [-Z|--logon-hours-reset] [--time-format=STRING] [-t|--password-from-stdin]
    [-K|--kickoff-time=STRING] [--set-nt-hash=STRING] [-?|--help] [--usage]
    [-d|--debuglevel=DEBUGLEVEL] [--debug-stdout] [--configfile=CONFIGFILE]
    [--option=name=value] [-l|--log-basename=LOGFILEBASE] [--leak-report]
    [--leak-report-full]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The pdbedit program is used to manage the users accounts stored in the sam database and can only be run by root.</p>
<p>The pdbedit tool uses the passdb modular interface and is independent from the kind of users database used (currently there are smbpasswd, ldap, nis+ and tdb based and more can be added without changing the tool).</p>
<p>There are five main ways to use pdbedit: adding a user account, removing a user account, modifying a user account, listing user accounts, importing users accounts.</p> <h2>OPTIONS</h2>
<p>-L|--list</p>
<p>This option lists all the user accounts present in the users database. This option prints a list of user/uid pairs separated by the ':' character.</p><p>Example: pdbedit -L</p>
 <pre>sorce:500:Simo Sorce
samba:45:Test User</pre> <p>-v|--verbose</p>
<p>This option enables the verbose listing format. It causes pdbedit to list the users in the database, printing out the account fields in a descriptive format. Used together with -w also shows passwords hashes.</p><p>Example: pdbedit -L -v</p>
 <pre>---------------
username:       sorce
user ID/Group:  500/500
user RID/GRID:  2000/2001
Full Name:      Simo Sorce
Home Directory: \\BERSERKER\sorce
HomeDir Drive:  H:
Logon Script:   \\BERSERKER\netlogon\sorce.bat
Profile Path:   \\BERSERKER\profile
---------------
username:       samba
user ID/Group:  45/45
user RID/GRID:  1090/1091
Full Name:      Test User
Home Directory: \\BERSERKER\samba
HomeDir Drive:  
Logon Script:   
Profile Path:   \\BERSERKER\profile</pre> <p>-w|--smbpasswd-style</p>
<p>This option sets the &quot;smbpasswd&quot; listing format. It will make pdbedit list the users in the database, printing out the account fields in a format compatible with the smbpasswd file format. (see the <b><a href="/docs/linux/man/5-smbpasswd/">smbpasswd</a></b>(5) for details). Instead used together with (-v) displays the passwords hashes in verbose output.</p><p>Example: pdbedit -L -w</p>
 <pre>sorce:500:508818B733CE64BEAAD3B435B51404EE:
          D2A2418EFC466A8A0F6B1DBB5C3DB80C:
          [UX         ]:LCT-00000000:
samba:45:0F2B255F7B67A7A9AAD3B435B51404EE:
          BC281CE3F53B6A5146629CD4751D3490:
          [UX         ]:LCT-3BFA1E8D:</pre> <p>-u|--user username</p>
<p>This option specifies the username to be used for the operation requested (listing, adding, removing). It is <i>required</i> in add, remove and modify operations and <i>optional</i> in list operations.</p>
<p>-f|--fullname fullname</p>
<p>This option can be used while adding or modifying a user account. It will specify the user's full name.</p><p>Example: -f &quot;Simo Sorce&quot;</p> <p>-h|--homedir homedir</p>
<p>This option can be used while adding or modifying a user account. It will specify the user's home directory network path.</p><p>Example: -h &quot;\\\\BERSERKER\\sorce&quot;</p> <p>-D|--drive drive</p>
<p>This option can be used while adding or modifying a user account. It will specify the windows drive letter to be used to map the home directory.</p><p>Example: -D &quot;H:&quot;</p> <p>-S|--script script</p>
<p>This option can be used while adding or modifying a user account. It will specify the user's logon script path.</p><p>Example: -S &quot;\\\\BERSERKER\\netlogon\\sorce.bat&quot;</p> <p>--set-nt-hash</p>
<p>This option can be used while modifying a user account. It will set the user's password using the nt-hash value given as hexadecimal string. Useful to synchronize passwords.</p><p>Example: --set-nt-hash 8846F7EAEE8FB117AD06BDD830B7586C</p> <p>-p|--profile profile</p>
<p>This option can be used while adding or modifying a user account. It will specify the user's profile directory.</p><p>Example: -p &quot;\\\\BERSERKER\\netlogon&quot;</p> <p>-M|'--machine SID' SID|rid</p>
<p>This option can be used while adding or modifying a machine account. It will specify the machines' new primary group SID (Security Identifier) or rid.</p><p>Example: -M S-1-5-21-2447931902-1787058256-3961074038-1201</p> <p>-U|'--user SID' SID|rid</p>
<p>This option can be used while adding or modifying a user account. It will specify the users' new SID (Security Identifier) or rid.</p><p>Example: -U S-1-5-21-2447931902-1787058256-3961074038-5004</p>
<p>Example: '--user SID' S-1-5-21-2447931902-1787058256-3961074038-5004</p>
<p>Example: -U 5004</p>
<p>Example: '--user SID' 5004</p> <p>-c|--account-control account-control</p>
<p>This option can be used while adding or modifying a user account. It will specify the users' account control property. Possible flags are listed below.</p> 
<p>•N: No password required</p>

<p>•D: Account disabled</p>

<p>•H: Home directory required</p>

<p>•T: Temporary duplicate of other account</p>

<p>•U: Regular user account</p>

<p>•M: MNS logon user account</p>

<p>•W: Workstation Trust Account</p>

<p>•S: Server Trust Account</p>

<p>•L: Automatic Locking</p>

<p>•X: Password does not expire</p>

<p>•I: Domain Trust Account</p>
 <p>Example: -c &quot;[X ]&quot;</p> <p>-K|--kickoff-time</p>
<p>This option is used to modify the kickoff time for a certain user. Use &quot;never&quot; as argument to set the kickoff time to unlimited.</p><p>Example: pdbedit -K never user</p> <p>-a|--create</p>
<p>This option is used to add a user into the database. This command needs a user name specified with the -u switch. When adding a new user, pdbedit will also ask for the password to be used.</p><p>Example: pdbedit -a -u sorce</p>
 <pre>new password:
retype new password</pre> 

<p><br/>
<b>Note</b>
<br/>
pdbedit does not call the unix password synchronization script if <b>unix password sync</b> has been set. It only updates the data in the Samba user database.</p><p>If you wish to add a user and synchronise the password that immediately, use smbpasswd's <b>-a</b> option.</p>
 <p>-t|--password-from-stdin</p>
<p>This option causes pdbedit to read the password from standard input, rather than from /dev/tty (like the <a href="/docs/linux/man/1-passwd/">passwd</a>(1) program does). The password has to be submitted twice and terminated by a newline each.</p>
<p>-r|--modify</p>
<p>This option is used to modify an existing user in the database. This command needs a user name specified with the -u switch. Other options can be specified to modify the properties of the specified user. This flag is kept for backwards compatibility, but it is no longer necessary to specify it.</p>
<p>-m|--machine</p>
<p>This option may only be used in conjunction with the <i>-a</i> option. It will make pdbedit to add a machine trust account instead of a user account (-u username will provide the machine name).</p><p>Example: pdbedit -a -m -u w2k-wks</p> <p>-x|--delete</p>
<p>This option causes pdbedit to delete an account from the database. It needs a username specified with the -u switch.</p><p>Example: pdbedit -x -u bob</p> <p>-i|--import passdb-backend</p>
<p>Use a different passdb backend to retrieve users than the one specified in smb.conf. Can be used to import data into your local user database.</p><p>This option will ease migration from one passdb backend to another.</p>
<p>Example: pdbedit -i smbpasswd:/etc/smbpasswd.old</p> <p>-e|--export passdb-backend</p>
<p>Exports all currently available users to the specified password database backend.</p><p>This option will ease migration from one passdb backend to another and will ease backing up.</p>
<p>Example: pdbedit -e smbpasswd:/root/samba-users.backup</p> <p>-g|--group</p>
<p>If you specify <i>-g</i>, then <i>-i in-backend -e out-backend</i> applies to the group mapping instead of the user database.</p><p>This option will ease migration from one passdb backend to another and will ease backing up.</p> <p>-b|--backend passdb-backend</p>
<p>Use a different default passdb backend.</p><p>Example: pdbedit -b xml:/root/pdb-backup.xml -l</p> <p>-P|--account-policy account-policy</p>
<p>Display an account policy</p><p>Valid policies are: minimum password age, reset count minutes, disconnect time, user must logon to change password, password history, lockout duration, min password length, maximum password age and bad lockout attempt.</p>
<p>Example: pdbedit -P &quot;bad lockout attempt&quot;</p>
 <pre>account policy value for bad lockout attempt is 0</pre> <p>-C|--value account-policy-value</p>
<p>Sets an account policy to a specified value. This option may only be used in conjunction with the <i>-P</i> option.</p><p>Example: pdbedit -P &quot;bad lockout attempt&quot; -C 3</p>
 <pre>account policy value for bad lockout attempt was 0
account policy value for bad lockout attempt is now 3</pre> <p>-y|--policies</p>
<p>If you specify <i>-y</i>, then <i>-i in-backend -e out-backend</i> applies to the account policies instead of the user database.</p><p>This option will allow one to migrate account policies from their default tdb-store into a passdb backend, e.g. an LDAP directory server.</p>
<p>Example: pdbedit -y -i tdbsam: -e ldapsam:ldap://my.ldap.host</p> <p>--force-initialized-passwords</p>
<p>This option forces all users to change their password upon next login.</p>
<p>-N|--account-desc description</p>
<p>This option can be used while adding or modifying a user account. It will specify the user's description field.</p><p>Example: -N &quot;test description&quot;</p> <p>-Z|--logon-hours-reset</p>
<p>This option can be used while adding or modifying a user account. It will reset the user's allowed logon hours. A user may login at any time afterwards.</p><p>Example: -Z</p> <p>-z|--bad-password-count-reset</p>
<p>This option can be used while adding or modifying a user account. It will reset the stored bad login counter from a specified user.</p><p>Example: -z</p> <p>--policies-reset</p>
<p>This option can be used to reset the general password policies stored for a domain to their default values.</p><p>Example: --policies-reset</p> <p>-I|--domain</p>
<p>This option can be used while adding or modifying a user account. It will specify the user's domain field.</p><p>Example: -I &quot;MYDOMAIN&quot;</p> <p>--time-format</p>
<p>This option is currently not being used.</p>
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
<p>Prints the program version number.</p> <h2>NOTES</h2>
<p>This command may be used only by root.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-smbpasswd/">smbpasswd</a></b>(5), <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7)</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The pdbedit manpage was written by Simo Sorce and Jelmer Vernooij.</p>
