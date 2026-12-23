---

title: "wbinfo(1)"
name: "wbinfo"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wbinfo/"
description: "wbinfo – Query information from winbind daemon"
---

<p>wbinfo – Query information from winbind daemon</p> <h2>SYNOPSIS</h2>
<pre><code>wbinfo [-a user%password] [--all-domains]
    [--allocate-gid] [--allocate-uid] [-c] [--ccache-save]
    [--change-user-password] [-D domain] [--dc-info domain]
    [--domain domain] [--dsgetdcname domain] [-g]
    [--getdcname domain] [--get-auth-user] [-G gid]
    [--gid-info gid] [--group-info group] [--help|-?]
    [-i user] [-I ip] [-K user%password]
    [--krb5ccname cctype] [--lanman] [--logoff] [--logoff-uid uid]
    [--logoff-user username] [--lookup-sids] [-m] [-n name]
    [-N netbios-name] [--ntlmv1] [--ntlmv2] [--online-status]
    [--own-domain] [-p] [-P|--ping-dc] [--pam-logon user%password]
    [-r user] [-R|--lookup-rids] [--remove-gid-mapping gid,sid]
    [--remove-uid-mapping uid,sid] [-s sid] [--separator]
    [--set-auth-user user%password] [--set-gid-mapping gid,sid]
    [--set-uid-mapping uid,sid] [-S sid]
    [--sid-aliases sid] [--sid-to-fullname sid]
    [--sids-to-unix-ids sidlist] [-t] [-u] [--uid-info uid]
    [--usage] [--user-domgroups sid] [--user-sidinfo sid]
    [--user-sids sid] [-U uid] [-V] [--verbose]
  [-Y sid]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The wbinfo program queries and returns information created and used by the <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) daemon.</p>
<p>The <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) daemon must be configured and running for the wbinfo program to be able to return information.</p> <h2>OPTIONS</h2>
<p>-a|--authenticate <i>username%password</i></p>
<p>Attempt to authenticate a user via <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8). This checks both authentication methods and reports its results.</p>
<p><br/>
<b>Note</b>
<br/>
Do not be tempted to use this functionality for authentication in third-party applications. Instead use <b><a href="/docs/linux/man/1-ntlm_auth/">ntlm_auth</a></b>(1).</p> <p>--allocate-gid</p>
<p>Get a new GID out of idmap</p>
<p>--allocate-uid</p>
<p>Get a new UID out of idmap</p>
<p>--all-domains</p>
<p>List all domains (trusted and own domain).</p>
<p>-c|--change-secret</p>
<p>Change the trust account password. May be used in conjunction with <b>domain</b> in order to change interdomain trust account passwords.</p>
<p>--change-secret-at <i>domain-controller</i></p>
<p>Change the trust account password at a specific domain controller. Fails if the specified domain controller cannot be contacted.</p>
<p>--ccache-save <i>username%password</i></p>
<p>Store user and password for ccache.</p>
<p>--change-user-password <i>username</i></p>
<p>Change the password of a user. The old and new password will be prompted.</p>
<p>--dc-info <i>domain</i></p>
<p>Displays information about the current domain controller for a domain.</p>
<p>--domain <i>name</i></p>
<p>This parameter sets the domain on which any specified operations will performed. If special domain name '.' is used to represent the current domain to which <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) belongs. A '*' as the domain name means to enumerate over all domains (NOTE: This can take a long time and use a lot of memory).</p>
<p>-D|--domain-info <i>domain</i></p>
<p>Show most of the info we have about the specified domain.</p>
<p>--dsgetdcname <i>domain</i></p>
<p>Find a DC for a domain.</p>
<p>--gid-info <i>gid</i></p>
<p>Get group info from gid.</p>
<p>--group-info <i>group</i></p>
<p>Get group info from group name.</p>
<p>-g|--domain-groups</p>
<p>This option will list all groups available in the Windows NT domain for which the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) daemon is operating in. Groups in all trusted domains can be listed with the --domain='*' option. Note that this operation does not assign group ids to any groups that have not already been seen by <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8).</p>
<p>--get-auth-user</p>
<p>Print username and password used by <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) during session setup to a domain controller. Username and password can be set using <b>--set-auth-user</b>. Only available for root.</p>
<p>--getdcname <i>domain</i></p>
<p>Get the DC name for the specified domain.</p>
<p>-G|--gid-to-sid <i>gid</i></p>
<p>Try to convert a UNIX group id to a Windows NT SID. If the gid specified does not refer to one within the idmap gid range then the operation will fail.</p>
<p>-?</p>
<p>Print brief help overview.</p>
<p>-i|--user-info <i>user</i></p>
<p>Get user info.</p>
<p>-I|--WINS-by-ip <i>ip</i></p>
<p>The <i>-I</i> option queries <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) to send a node status request to get the NetBIOS name associated with the IP address specified by the <i>ip</i> parameter.</p>
<p>-K|--krb5auth <i>username%password</i></p>
<p>Attempt to authenticate a user via Kerberos.</p>
<p>--krb5ccname <i>KRB5CCNAME</i></p>
<p>Allows one to request a specific kerberos credential cache type used for authentication.</p>
<p>--lanman</p>
<p>Use lanman cryptography for user authentication.</p>
<p>--logoff</p>
<p>Logoff a user.</p>
<p>--logoff-uid <i>UID</i></p>
<p>Define user uid used during logoff request.</p>
<p>--logoff-user <i>USERNAME</i></p>
<p>Define username used during logoff request.</p>
<p>--lookup-sids <i>SID1,SID2...</i></p>
<p>Looks up SIDs. SIDs must be specified as ASCII strings in the traditional Microsoft format. For example, S-1-5-21-1455342024-3071081365-2475485837-500.</p>
<p>-m|--trusted-domains</p>
<p>Produce a list of domains trusted by the Windows NT server <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) contacts when resolving names. This list does not include the Windows NT domain the server is a Primary Domain Controller for.</p>
<p>-n|--name-to-sid <i>name</i></p>
<p>The <i>-n</i> option queries <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) for the SID associated with the name specified. Domain names can be specified before the user name by using the winbind separator character. For example CWDOM1/Administrator refers to the Administrator user in the domain CWDOM1. If no domain is specified then the domain used is the one specified in the <b>smb.conf</b>(5) <i>workgroup </i> parameter.</p>
<p>-N|--WINS-by-name <i>name</i></p>
<p>The <i>-N</i> option queries <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) to query the WINS server for the IP address associated with the NetBIOS name specified by the <i>name</i> parameter.</p>
<p>--ntlmv1</p>
<p>Use NTLMv1 cryptography for user authentication.</p>
<p>--ntlmv2</p>
<p>Use NTLMv2 cryptography for user authentication. NTLMv2 is the default method, this option is only maintained for compatibility.</p>
<p>--online-status <i>domain</i></p>
<p>Display whether winbind currently maintains an active connection or not. An optional domain argument limits the output to the online status of a given domain.</p>
<p>--own-domain</p>
<p>List own domain.</p>
<p>--pam-logon <i>username%password</i></p>
<p>Attempt to authenticate a user in the same way pam_winbind would do.</p>
<p>-p|--ping</p>
<p>Check whether <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) is still alive. Prints out either 'succeeded' or 'failed'.</p>
<p>-P|--ping-dc</p>
<p>Issue a no-effect command to our DC. This checks if our secure channel connection to our domain controller is still alive. It has much less impact than wbinfo -t.</p>
<p>-r|--user-groups <i>username</i></p>
<p>Try to obtain the list of UNIX group ids to which the user belongs. This only works for users defined on a Domain Controller.</p><p>There are two scenaries:</p> 
<p>1.User authenticated: When the user has been authenticated, the access token for the user is cached. The correct group memberships are then returned from the cached user token (which can be outdated).</p>

<p>2.User *NOT* authenticated: The information is queries from the domain controller using the machine account credentials which have limited permissions. The result is normally incomplete and can be also incorrect.</p>
 <p>-R|--lookup-rids <i>rid1, rid2, rid3...</i></p>
<p>Converts RIDs to names. Uses a comma separated list of rids.</p>
<p>--remove-gid-mapping <i>GID,SID</i></p>
<p>Removes an existing GID to SID mapping from the database.</p>
<p>--remove-uid-mapping <i>UID,SID</i></p>
<p>Removes an existing UID to SID mapping from the database.</p>
<p>-s|--sid-to-name <i>sid</i></p>
<p>Use <i>-s</i> to resolve a SID to a name. This is the inverse of the <i>-n </i> option above. SIDs must be specified as ASCII strings in the traditional Microsoft format. For example, S-1-5-21-1455342024-3071081365-2475485837-500.</p>
<p>--separator</p>
<p>Get the active winbind separator.</p>
<p>--set-auth-user <i>username%password</i></p>
<p>Store username and password used by <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) during session setup to a domain controller. This enables winbindd to operate in a Windows 2000 domain with Restrict Anonymous turned on (a.k.a. Permissions compatible with Windows 2000 servers only).</p>
<p>--set-gid-mapping <i>GID,SID</i></p>
<p>Create a GID to SID mapping in the database.</p>
<p>--set-uid-mapping <i>UID,SID</i></p>
<p>Create a UID to SID mapping in the database.</p>
<p>-S|--sid-to-uid <i>sid</i></p>
<p>Convert a SID to a UNIX user id. If the SID does not correspond to a UNIX user mapped by <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) then the operation will fail.</p>
<p>--sid-aliases <i>sid</i></p>
<p>Get SID aliases for a given SID.</p>
<p>--sid-to-fullname <i>sid</i></p>
<p>Converts a SID to a full username (DOMAIN\username).</p>
<p>--sids-to-unix-ids <i>sid1,sid2,sid3...</i></p>
<p>Resolve SIDs to Unix IDs. SIDs must be specified as ASCII strings in the traditional Microsoft format. For example, S-1-5-21-1455342024-3071081365-2475485837-500.</p>
<p>-t|--check-secret</p>
<p>Verify that the workstation trust account created when the Samba server is added to the Windows NT domain is working. May be used in conjunction with <b>domain</b> in order to verify interdomain trust accounts.</p>
<p>-u|--domain-users</p>
<p>This option will list all users available in the Windows NT domain for which the <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) daemon is operating in. Users in all trusted domains can be listed with the --domain='*' option. Note that this operation does not assign user ids to any users that have not already been seen by <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) .</p>
<p>--uid-info <i>uid</i></p>
<p>Get user info for the user connected to user id UID.</p>
<p>--usage</p>
<p>Print brief help overview.</p>
<p>--user-domgroups <i>sid</i></p>
<p>Get user domain groups.</p>
<p>--user-sidinfo <i>sid</i></p>
<p>Get user info by sid.</p>
<p>--user-sids <i>sid</i></p>
<p>Get user group SIDs for user.</p>
<p>-U|--uid-to-sid <i>uid</i></p>
<p>Try to convert a UNIX user id to a Windows NT SID. If the uid specified does not refer to one within the idmap range then the operation will fail.</p>
<p>--verbose</p>
<p>Print additional information about the query results.</p>
<p>-Y|--sid-to-gid <i>sid</i></p>
<p>Convert a SID to a UNIX group id. If the SID does not correspond to a UNIX group mapped by <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) then the operation will fail.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p>
<p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p> <h2>EXIT STATUS</h2>
<p>The wbinfo program returns 0 if the operation succeeded, or 1 if the operation failed. If the <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) daemon is not working wbinfo will always return failure.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) and <b><a href="/docs/linux/man/1-ntlm_auth/">ntlm_auth</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>wbinfo and winbindd were written by Tim Potter.</p>
<p>The conversion to DocBook for Samba 2.2 was done by Gerald Carter. The conversion to DocBook XML 4.2 for Samba 3.0 was done by Alexander Bokovoy.</p>
