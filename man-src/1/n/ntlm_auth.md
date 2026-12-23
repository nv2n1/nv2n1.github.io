---

title: "ntlm_auth(1)"
name: "ntlm_auth"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ntlm_auth/"
description: "ntlm_auth – tool to allow external access to Winbind's NTLM authentication function"
---

<p>ntlm_auth – tool to allow external access to Winbind's NTLM authentication function</p> <h2>SYNOPSIS</h2>
<pre><code>ntlm_auth</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>ntlm_auth is a helper utility that authenticates users using NT/LM authentication. It returns 0 if the users is authenticated successfully and 1 if access was denied. ntlm_auth uses winbind to access the user and authentication data for a domain. This utility is only intended to be used by other programs (currently Squid and mod_ntlm_winbind).</p> <h2>OPERATIONAL REQUIREMENTS</h2>
<p>The <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8) daemon must be operational for many of these commands to function.</p>
<p>Some of these commands also require access to the directory winbindd_privileged in $LOCKDIR. This should be done either by running this command as root or providing group access to the winbindd_privileged directory. For security reasons, this directory should not be world-accessable.</p> <h2>OPTIONS</h2>
<p>--helper-protocol=PROTO</p>
<p>Operate as a stdio-based helper. Valid helper protocols are:</p><p>squid-2.4-basic</p>
<p>Server-side helper for use with Squid 2.4's basic (plaintext) authentication.</p>
<p>squid-2.5-basic</p>
<p>Server-side helper for use with Squid 2.5's basic (plaintext) authentication.</p>
<p>squid-2.5-ntlmssp</p>
<p>Server-side helper for use with Squid 2.5's NTLMSSP authentication.</p><p>Requires access to the directory winbindd_privileged in $LOCKDIR. The protocol used is described here: http://devel.squid-cache.org/ntlm/squid_helper_protocol.html. This protocol has been extended to allow the NTLMSSP Negotiate packet to be included as an argument to the YR command. (Thus avoiding loss of information in the protocol exchange).</p> <p>ntlmssp-client-1</p>
<p>Client-side helper for use with arbitrary external programs that may wish to use Samba's NTLMSSP authentication knowledge.</p><p>This helper is a client, and as such may be run by any user. The protocol used is effectively the reverse of the previous protocol. A YR command (without any arguments) starts the authentication exchange.</p> <p>gss-spnego</p>
<p>Server-side helper that implements GSS-SPNEGO. This uses a protocol that is almost the same as squid-2.5-ntlmssp, but has some subtle differences that are undocumented outside the source at this stage.</p><p>Requires access to the directory winbindd_privileged in $LOCKDIR.</p> <p>gss-spnego-client</p>
<p>Client-side helper that implements GSS-SPNEGO. This also uses a protocol similar to the above helpers, but is currently undocumented.</p>
<p>ntlm-server-1</p>
<p>Server-side helper protocol, intended for use by a RADIUS server or the 'winbind' plugin for pppd, for the provision of MSCHAP and MSCHAPv2 authentication.</p><p>This protocol consists of lines in the form: Parameter: value and Parameter:: Base64-encode value. The presence of a single period . indicates that one side has finished supplying data to the other. (Which in turn could cause the helper to authenticate the user).</p>
<p>Currently implemented parameters from the external program to the helper are:</p>
<p>Username</p>
<p>The username, expected to be in Samba's <b>unix charset</b>.</p><p>Examples:</p>
<p>Username: bob</p><p>Username:: Ym9i</p> <p>NT-Domain</p>
<p>The user's domain, expected to be in Samba's <b>unix charset</b>.</p><p>Examples:</p>
<p>NT-Domain: WORKGROUP</p><p>NT-Domain:: V09SS0dST1VQ</p> <p>Full-Username</p>
<p>The fully qualified username, expected to be in Samba's <b>unix charset</b> and qualified with the <b>winbind separator</b>.</p><p>Examples:</p>
<p>Full-Username: WORKGROUP\bob</p><p>Full-Username:: V09SS0dST1VQYm9i</p> <p>LANMAN-Challenge</p>
<p>The 8 byte LANMAN Challenge value, generated randomly by the server, or (in cases such as MSCHAPv2) generated in some way by both the server and the client.</p><p>Examples:</p>
<p>LANMAN-Challenge: 0102030405060708</p> <p>LANMAN-Response</p>
<p>The 24 byte LANMAN Response value, calculated from the user's password and the supplied LANMAN Challenge. Typically, this is provided over the network by a client wishing to authenticate.</p><p>Examples:</p>
<p>LANMAN-Response: 0102030405060708090A0B0C0D0E0F101112131415161718</p> <p>NT-Response</p>
<p>The &gt;= 24 byte NT Response calculated from the user's password and the supplied LANMAN Challenge. Typically, this is provided over the network by a client wishing to authenticate.</p><p>Examples:</p>
<p>NT-Response: 0102030405060708090A0B0C0D0E0F10111213141516171</p> <p>Password</p>
<p>The user's password. This would be provided by a network client, if the helper is being used in a legacy situation that exposes plaintext passwords in this way.</p><p>Examples:</p>
<p>Password: samba2</p><p>Password:: c2FtYmEy</p> <p>Request-User-Session-Key</p>
<p>Upon successful authentication, return the user session key associated with the login.</p><p>Examples:</p>
<p>Request-User-Session-Key: Yes</p> <p>Request-LanMan-Session-Key</p>
<p>Upon successful authentication, return the LANMAN session key associated with the login.</p><p>Examples:</p>
<p>Request-LanMan-Session-Key: Yes</p> 

<p><br/>
<b>Warning</b>
<br/>
Implementers should take care to base64 encode any data (such as usernames/passwords) that may contain malicious user data, such as a newline. They may also need to decode strings from the helper, which likewise may have been base64 encoded.</p> <p>--username=USERNAME</p>
<p>Specify username of user to authenticate</p>
<p>--domain=DOMAIN</p>
<p>Specify domain of user to authenticate</p>
<p>--workstation=WORKSTATION</p>
<p>Specify the workstation the user authenticated from</p>
<p>--challenge=STRING</p>
<p>NTLM challenge (in HEXADECIMAL)</p>
<p>--lm-response=RESPONSE</p>
<p>LM Response to the challenge (in HEXADECIMAL)</p>
<p>--nt-response=RESPONSE</p>
<p>NT or NTLMv2 Response to the challenge (in HEXADECIMAL)</p>
<p>--password=PASSWORD</p>
<p>User's plaintext password</p><p>If not specified on the command line, this is prompted for when required.</p>
<p>For the NTLMSSP based server roles, this parameter specifies the expected password, allowing testing without winbindd operational.</p> <p>--request-lm-key</p>
<p>Retrieve LM session key</p>
<p>--request-nt-key</p>
<p>Request NT key</p>
<p>--diagnostics</p>
<p>Perform Diagnostics on the authentication chain. Uses the password from --password or prompts for one.</p>
<p>--require-membership-of={SID|Name}</p>
<p>Require that a user be a member of specified group (either name or SID) for authentication to succeed.</p>
<p>--pam-winbind-conf=FILENAME</p>
<p>Define the path to the pam_winbind.conf file.</p>
<p>--target-hostname=HOSTNAME</p>
<p>Define the target hostname.</p>
<p>--target-service=SERVICE</p>
<p>Define the target service.</p>
<p>--use-cached-creds</p>
<p>Whether to use credentials cached by winbindd.</p>
<p>--allow-mschapv2</p>
<p>Explicitly allow MSCHAPv2.</p>
<p>--offline-logon</p>
<p>Allow offline logons for plain text auth.</p>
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
<p>-V|--version</p>
<p>Prints the program version number.</p> <h2>EXAMPLE SETUP</h2>
<p>To setup ntlm_auth for use by squid 2.5, with both basic and NTLMSSP authentication, the following should be placed in the squid.conf file.</p>
 <pre>auth_param ntlm program ntlm_auth --helper-protocol=squid-2.5-ntlmssp
auth_param basic program ntlm_auth --helper-protocol=squid-2.5-basic
auth_param basic children 5
auth_param basic realm Squid proxy-caching web server
auth_param basic credentialsttl 2 hours</pre> 
<p><br/>
<b>Note</b>
</p><p>This example assumes that ntlm_auth has been installed into your path, and that the group permissions on winbindd_privileged are as described above.</p>
 <p>To setup ntlm_auth for use by squid 2.5 with group limitation in addition to the above example, the following should be added to the squid.conf file.</p>
 <pre>auth_param ntlm program ntlm_auth --helper-protocol=squid-2.5-ntlmssp --require-membership-of='WORKGROUP\Domain Users'
auth_param basic program ntlm_auth --helper-protocol=squid-2.5-basic --require-membership-of='WORKGROUP\Domain Users'</pre> <h2>TROUBLESHOOTING</h2>
<p>If you're experiencing problems with authenticating Internet Explorer running under MS Windows 9X or Millennium Edition against ntlm_auth's NTLMSSP authentication helper (--helper-protocol=squid-2.5-ntlmssp), then please read the Microsoft Knowledge Base article #239869 and follow instructions described there.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The ntlm_auth manpage was written by Jelmer Vernooij and Andrew Bartlett.</p>
