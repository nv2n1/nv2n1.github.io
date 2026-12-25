---
title: "samba-tool(8)"
name: "samba-tool"
section: "8"
letter: "s"
url: "/docs/linux/man/8-samba-tool/"
description: "samba-tool – Main Samba administration tool."
---

<p>samba-tool – Main Samba administration tool.</p> <h2>SYNOPSIS</h2>
<pre><code>samba-tool [-h] [-W myworkgroup] [-U user]
    [-d debuglevel] [-V]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p> <h2>OPTIONS</h2>
<p>Samba-tool consists of many sub-commands, each of which have their own set of options. The options listed in this section are common across several sub-commands.</p>
<p>-h|--help</p>
<p>Show a help message and exit.</p>
<p>-r|--realm=REALM</p>
<p>Set the realm for the domain.</p><p>Note that specifying this parameter here will override the <b>realm</b> parameter in the /etc/samba/smb.conf file.</p> <p>--simple-bind-dn=DN</p>
<p>DN to use for a simple bind.</p>
<p>--password</p>
<p>Specify the password on the commandline.</p><p>Be cautious about including passwords in scripts or passing user-supplied values onto the command line. For security it is better to let the Samba client tool ask for the password if needed, or obtain the password once with kinit.</p>
<p>If --password is not specified, the tool will check the <b>PASSWD</b> environment variable, followed by <b>PASSWD_FD</b> which is expected to contain an open file descriptor (FD) number.</p>
<p>Finally it will check <b>PASSWD_FILE</b> (containing a file path to be opened). The file should only contain the password. Make certain that the permissions on the file restrict access from unwanted users!</p>
<p>While Samba will attempt to scrub the password from the process title (as seen in ps), this is after startup and so is subject to a race.</p> <p>-U|--user=[DOMAIN\]USERNAME[%PASSWORD]</p>
<p>Sets the SMB username or username and password.</p><p>If %PASSWORD is not specified, the user will be prompted. The client will first check the <b>USER</b> environment variable (which is also permitted to also contain the password separated by a %), then the <b>LOGNAME</b> variable (which is not permitted to contain a password) and if either exists, the value is used. If these environmental variables are not found, the username found in a Kerberos Credentials cache may be used.</p>
<p>A third option is to use a credentials file which contains the plaintext of the username and password. This option is mainly provided for scripts where the admin does not wish to pass the credentials on the command line or via environment variables. If this method is used, make certain that the permissions on the file restrict access from unwanted users. See the <i>-A</i> for more details.</p>
<p>Be cautious about including passwords in scripts or passing user-supplied values onto the command line. For security it is better to let the Samba client tool ask for the password if needed, or obtain the password once with kinit.</p>
<p>While Samba will attempt to scrub the password from the process title (as seen in ps), this is after startup and so is subject to a race.</p> <p>-W|--workgroup=WORKGROUP</p>
<p>Set the SMB domain of the username. This overrides the default domain which is the domain defined in smb.conf. If the domain specified is the same as the servers NetBIOS name, it causes the client to log on using the servers local SAM (as opposed to the Domain SAM).</p><p>Note that specifying this parameter here will override the <b>workgroup</b> parameter in the /etc/samba/smb.conf file.</p> <p>-N|--no-pass</p>
<p>If specified, this parameter suppresses the normal password prompt from the client to the user. This is useful when accessing a service that does not require a password.</p><p>Unless a password is specified on the command line or this parameter is specified, the client will request a password.</p>
<p>If a password is specified on the command line and this option is also defined the password on the command line will be silently ignored and no password will be used.</p> <p>--use-kerberos=desired|required|off</p>
<p>This parameter determines whether Samba client tools will try to authenticate using Kerberos. For Kerberos authentication you should use DNS names instead of IP addresses when connecting to a service. By default Samba client tools will try to use the default Kerberos credential cache (ccache). In case the ccache does not exist or -U|--user option was specified, clients will ask to enter a password and will obtain a Kerberos ticket (kinit) for you. If you want to use an alternative Kerberos credentical cache, use the --use-krb5-ccache option.</p><p>Note that specifying this parameter here will override the <b>client use kerberos</b> parameter in the /etc/samba/smb.conf file.</p> <p>--use-krb5-ccache=CCACHE</p>
<p>Specifies the credential cache location for Kerberos authentication.</p><p>This will enforce --use-kerberos=required.</p> <p>-A|--authentication-file=filename</p>
<p>This option allows you to specify a file from which to read the username and password used in the connection. The format of the file is:</p> <pre>				username = &lt;value&gt;
				password = &lt;value&gt;
				domain   = &lt;value&gt;
			</pre> <p>Make certain that the permissions on the file restrict access from unwanted users!</p> <p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server.</p><p>The URL can either be a plain file path, or use one of the schemes listed here. If a plain path is used, it is treated as if 'tdb://' was used.</p>
<p>tdb://PATH</p>
<p>PATH is the location of a TDB database.</p>
<p>mdb://PATH</p>
<p>PATH is the location of an LMDB database.</p>
<p>ldb://PATH</p>
<p>PATH is the location of an LDB database, in either LMDB or TDB format. The formats will be tried one after another until one succeeds or all fail. It is safe to use this if you don't know the format of the file.</p>
<p>ldap://HOSTNAME, ldaps://HOSTNAME</p>
<p>The LDB backend is the named ldap server. ldaps:// wraps the connection in TLS.</p>
<p>ldapi://SOCKET</p>
<p>The backend server is a local ldap server using a unix domain socket.</p>
 <p>--color=always|never|auto</p>
<p>use colour if available (default: auto)</p>
<p>--ipaddress=IPADDRESS</p>
<p>IP address of the server</p>
<p>-s FILE, --configfile=FILE</p>
<p>Use this smb.conf configuration file.</p>
<p>--color=always|never|auto</p>
<p>Indicate whether samba-tool should use ANSI colour codes in its output. If 'auto' (the default), samba-tool will use colour when its output is directed toward a terminal, unless the NO_COLOR environment variable is set and non-empty.</p><p>The values 'yes' and 'force' are accepted as synonyms for 'always'; 'no' and 'none' for 'never'; and 'tty' and 'if-tty' for 'auto'.</p>
<p>Note that asking for colour doesn't mean samba-tool will necessarily be very colourful. Many commands are very monochrome, particularly when successful.</p> <p>-V, --version</p>
<p>Display the version number and exit.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 1 for client applications.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default all clients are logging to STDERR.</p> <h2>COMMANDS</h2> <h3>computer</h3>
<p>Manage computer accounts.</p> <h3>computer add computername [options]</h3>
<p>Add a new computer to the Active Directory Domain.</p>
<p>The new computer name specified on the command is the sAMAccountName, with or without the trailing dollar sign.</p>
<p>--computerou=COMPUTEROU</p>
<p>DN of alternative location (with or without domainDN counterpart) to default CN=Computers in which new computer object will be created. E.g. 'OU=OUname'.</p>
<p>--description=DESCRIPTION</p>
<p>The new computer's description.</p>
<p>--ip-address=IP_ADDRESS_LIST</p>
<p>IPv4 address for the computer's A record, or IPv6 address for AAAA record, can be provided multiple times.</p>
<p>--service-principal-name=SERVICE_PRINCIPAL_NAME_LIST</p>
<p>Computer's Service Principal Name, can be provided multiple times.</p>
<p>--prepare-oldjoin</p>
<p>Prepare enabled machine account for oldjoin mechanism.</p> <h3>computer create computername [options]</h3>
<p>Add a new computer. This is a synonym for the samba-tool computer add command and is available for compatibility reasons only. Please use samba-tool computer add instead.</p> <h3>computer delete computername [options]</h3>
<p>Delete an existing computer account.</p>
<p>The computer name specified on the command is the sAMAccountName, with or without the trailing dollar sign.</p> <h3>computer edit computername</h3>
<p>Edit a computer AD object.</p>
<p>The computer name specified on the command is the sAMAccountName, with or without the trailing dollar sign.</p>
<p>--editor=EDITOR</p>
<p>Specifies the editor to use instead of the system default, or 'vi' if no system default is set.</p> <h3>computer list</h3>
<p>List all computers.</p> <h3>computer move computername new_parent_dn [options]</h3>
<p>This command moves a computer account into the specified organizational unit or container.</p>
<p>The computername specified on the command is the sAMAccountName, with or without the trailing dollar sign.</p>
<p>The name of the organizational unit or container can be specified as a full DN or without the domainDN component.</p> <h3>computer show computername [options]</h3>
<p>Display a computer AD object.</p>
<p>The computer name specified on the command is the sAMAccountName, with or without the trailing dollar sign.</p>
<p>--attributes=USER_ATTRS</p>
<p>Comma separated list of attributes, which will be printed.</p> <h3>computer keytrust</h3>
<p>Manage Key Credential Links for a computer.</p>
<p>This can populate, describe or delete msDS-KeyCredentialLink attributes.</p> <h3>computer keytrust add computername public-key-or-certificate[options]</h3>
<p>Add a key-credential-link, which is a linked attribute that holds a public key in a binary field.</p>
<p>The second argument is a filename that should refer to a 2048 bit RSA key (or a certificate containing that key) in PEM or DER format. By default the encoding format will be detected automatically, but you can attempt to override this with <b>--encoding</b> option. Other types of public key are not supported, though the <b>--force</b> option can be used to add a non-2048 bit key.</p>
<p>--link-target=DN</p>
<p>link to this DN (default: the computer's DN)</p>
<p>--encoding=ENCODING</p>
<p>Key format, either <b>pem</b>, <b>der</b>, or <b>auto</b>. The default is <b>auto</b>, which is likely to detect the correct format in all circumstances.</p>
<p>--force</p>
<p>proceed with operations that seems ill-fated</p> <h3>computer keytrust delete computername [options]</h3>
<p>Delete a key-credential-link.</p>
<p>The link to be deleted can be selected in a number of ways. <b>--all</b> will delete all key credential links for the computer (often there will only be one). The <b>--link-target</b> option selects a key credential link based on the DN targeted by the link. The <b>--fingerprint</b> option selects a link to delete based on the key fingerprint. This is the SHA256 of the DER-encoded key material, expressed as hex-pairs separated by colons. See <b>computer keytrust view</b> to get a list of links and their fingerprints.</p>
<p>If more than one of <b>--link-target</b>, <b>--fingerprint</b>, and <b>--all</b> are used, links matched by any of them will be deleted.</p>
<p>The <b>--dry-run</b> option will prevent links from being deleted, and instead indicate what would happen if it was omitted.</p>
<p>--link-target=DN</p>
<p>Delete this key credential link (a DN)</p>
<p>--fingerprint=HH:HH:..</p>
<p>Delete the key credential link with this key fingerprint</p>
<p>--all</p>
<p>Delete all key credential links</p>
<p>-n, --dry-run</p>
<p>Do nothing but print what would happen</p> <h3>computer keytrust view computername [options]</h3>
<p>View a computer's key credential links. This can be used to find a link's fingerprint and target DN for . The <b>--verbose</b> includes more, probably useless, information.</p>
<p>-h, --help</p>
<p>show this help message and exit</p>
<p>-v, --verbose</p>
<p>Be verbose</p> <h3>computer generate-csr computername</h3>
<p>	subject_name 	private_key_filename 	output_filename [options]&quot;</p>
<p>Generate a PEMâ��encoded Certificate Signing Request for a computer.</p>
<p>--private-key-encoding</p>
<p>Specify which encoding the private key uses. Default is 'auto'.</p>
<p>--private-key-pass</p>
<p>Provide a password to decrypt the private key.</p> <h3>contact</h3>
<p>Manage contacts.</p> <h3>contact add [contactname] [options]</h3>
<p>Add a new contact to the Active Directory Domain.</p>
<p>The name of the new contact can be specified by the first argument 'contactname' or the --given-name, --initial and --surname arguments. If no 'contactname' is given, contact's name will be made up of the given arguments by combining the given-name, initials and surname. Each argument is optional. A dot ('.') will be appended to the initials automatically.</p>
<p>--ou=OU</p>
<p>DN of alternative location (with or without domainDN counterpart) in which the new contact will be created. E.g. 'OU=OUname'. Default is the domain base.</p>
<p>--description=DESCRIPTION</p>
<p>The new contact's description.</p>
<p>--surname=SURNAME</p>
<p>Contact's surname.</p>
<p>--given-name=GIVEN_NAME</p>
<p>Contact's given name.</p>
<p>--initials=INITIALS</p>
<p>Contact's initials.</p>
<p>--display-name=DISPLAY_NAME</p>
<p>Contact's display name.</p>
<p>--job-title=JOB_TITLE</p>
<p>Contact's job title.</p>
<p>--department=DEPARTMENT</p>
<p>Contact's department.</p>
<p>--company=COMPANY</p>
<p>Contact's company.</p>
<p>--mail-address=MAIL_ADDRESS</p>
<p>Contact's email address.</p>
<p>--internet-address=INTERNET_ADDRESS</p>
<p>Contact's home page.</p>
<p>--telephone-number=TELEPHONE_NUMBER</p>
<p>Contact's phone number.</p>
<p>--mobile-number=MOBILE_NUMBER</p>
<p>Contact's mobile phone number.</p>
<p>--physical-delivery-office=PHYSICAL_DELIVERY_OFFICE</p>
<p>Contact's office location.</p> <h3>contact create [contactname] [options]</h3>
<p>Add a new contact. This is a synonym for the samba-tool contact add command and is available for compatibility reasons only. Please use samba-tool contact add instead.</p> <h3>contact delete contactname [options]</h3>
<p>Delete an existing contact.</p>
<p>The contactname specified on the command is the common name or the distinguished name of the contact object. The distinguished name of the contact can be specified with or without the domainDN component.</p> <h3>contact edit contactname</h3>
<p>Modify a contact AD object.</p>
<p>The contactname specified on the command is the common name or the distinguished name of the contact object. The distinguished name of the contact can be specified with or without the domainDN component.</p>
<p>--editor=EDITOR</p>
<p>Specifies the editor to use instead of the system default, or 'vi' if no system default is set.</p> <h3>contact list [options]</h3>
<p>List all contacts.</p>
<p>--full-dn</p>
<p>Display contact's full DN instead of the name.</p> <h3>contact move contactname new_parent_dn [options]</h3>
<p>This command moves a contact into the specified organizational unit or container.</p>
<p>The contactname specified on the command is the common name or the distinguished name of the contact object. The distinguished name of the contact can be specified with or without the domainDN component.</p> <h3>contact show contactname [options]</h3>
<p>Display a contact AD object.</p>
<p>The contactname specified on the command is the common name or the distinguished name of the contact object. The distinguished name of the contact can be specified with or without the domainDN component.</p>
<p>--attributes=CONTACT_ATTRS</p>
<p>Comma separated list of attributes, which will be printed.</p> <h3>contact rename contactname [options]</h3>
<p>Rename a contact and related attributes.</p>
<p>This command allows to set the contact's name related attributes. The contact's CN will be renamed automatically. The contact's new CN will be made up by combining the given-name, initials and surname. A dot ('.') will be appended to the initials automatically, if required. Use the --force-new-cn option to specify the new CN manually and --reset-cn to reset this change.</p>
<p>Use an empty attribute value to remove the specified attribute.</p>
<p>The contact name specified on the command is the CN.</p>
<p>--surname=SURNAME</p>
<p>New surname.</p>
<p>--given-name=GIVEN_NAME</p>
<p>New given name.</p>
<p>--initials=INITIALS</p>
<p>New initials.</p>
<p>--force-new-cn=NEW_CN</p>
<p>Specify a new CN (RDN) instead of using a combination of the given name, initials and surname.</p>
<p>--reset-cn</p>
<p>Set the CN to the default combination of given name, initials and surname.</p>
<p>--display-name=DISPLAY_NAME</p>
<p>New display name.</p>
<p>--mail-address=MAIL_ADDRESS</p>
<p>New email address.</p> <h3>dbcheck</h3>
<p>Check the local AD database for errors.</p> <h3>delegation</h3>
<p>Manage Delegations.</p> <h3>delegation add-principal accountname principal [options]</h3>
<p>Add a principal to msDS-AllowedToActOnBehalfOfOtherIdentity that may delegate to an account.</p> <h3>delegation del-principal accountname principal [options]</h3>
<p>Delete a principal from msDS-AllowedToActOnBehalfOfOtherIdentity so that it may no longer delegate to an account.</p> <h3>delegation add-service accountname principal [options]</h3>
<p>Add a service principal as msDS-AllowedToDelegateTo.</p> <h3>delegation del-service accountname principal [options]</h3>
<p>Delete a service principal as msDS-AllowedToDelegateTo.</p> <h3>delegation for-any-protocol accountname [(on|off)] [options]</h3>
<p>Set/unset UF_TRUSTED_TO_AUTHENTICATE_FOR_DELEGATION (S4U2Proxy) for an account.</p> <h3>delegation for-any-service accountname [(on|off)] [options]</h3>
<p>Set/unset UF_TRUSTED_FOR_DELEGATION for an account.</p> <h3>delegation show accountname [options]</h3>
<p>Show the delegation setting of an account.</p> <h3>dns</h3>
<p>Manage Domain Name Service (DNS).</p> <h3>dns add server zone name A|AAAA|PTR|CNAME|NS|MX|SRV|TXT data</h3>
<p>Add a DNS record.</p>
<p>--allow-existing</p>
<p>Do not treat an existing record of this name and type as an error. This has no functional change (the new DNS record is not added) but the message and samba-tool return code will not indicate error.</p> <h3>dns cleanup server name</h3>
<p>Clean up DNS records for a host, so that DNS queries no longer return results. Usually this works by marking the records as deleted in the database.</p>
<p>Example: <b>samba-tool dns cleanup dc1 computer.samdom.test.site</b></p> <h3>dns delete server zone name A|AAAA|PTR|CNAME|NS|MX|SRV|TXT data</h3>
<p>Delete a DNS record.</p> <h3>dns query server zone name A|AAAA|PTR|CNAME|NS|MX|SRV|TXT|ALL [options] data</h3>
<p>Query a name.</p> <h3>dns roothints server [name] [options]</h3>
<p>Query root hints.</p> <h3>dns serverinfo server [options]</h3>
<p>Query server information.</p> <h3>dns update server zone name A|AAAA|PTR|CNAME|NS|MX|SRV|TXT olddata newdata</h3>
<p>Update a DNS record.</p> <h3>dns zonecreate server zone [options]</h3>
<p>Create a zone.</p> <h3>dns zonedelete server zone [options]</h3>
<p>Delete a zone.</p> <h3>dns zoneinfo server zone [options]</h3>
<p>Query zone information.</p> <h3>dns zonelist server [options]</h3>
<p>List zones.</p> <h3>dns zoneoptions server zone [options]</h3>
<p>Manipulate aging options. This is useful in zones using dynamic DNS.</p>
<p>There are options to change records from static to dynamic based on regular expressions or age, which is useful in some cases where the values got mixed up in old versions of Samba.</p>
<p>-n, --dry-run</p>
<p>Do not actually change anything, but show what would happen.</p>
<p>--client-version=w2k|dotnet|longhorn</p>
<p>Windows client protocol version. The default is <b>longhorn</b>, which is probably what you want.</p>
<p>--mark-old-records-static=YYYY-MM-DD</p>
<p>Mark records older than the specified date as static.</p>
<p>--mark-records-static-regex=REGEXP</p>
<p>Mark records that match the given perl-compatible regular expression as static.</p>
<p>--mark-records-dynamic-regex=REGEXP</p>
<p>Mark records that match the given perl-compatible regular expression as dynamic.</p>
<p>--aging=0|1</p>
<p>--aging=1 to enable aging for this zone.</p><p>--aging=0 to disable aging for this zone.</p> <p>--norefreshinterval=HOURS</p>
<p>avoid further refreshes for this long after a dynamic update. Set to zero to use the default.</p>
<p>--refreshinterval=HOURS</p>
<p>Dynamic refresh interval in hours (0: use default)</p>

 <h3>domain</h3>
<p>Manage Domain.</p> <h3>domain backup</h3>
<p>Create or restore a backup of the domain.</p> <h3>domain backup offline</h3>
<p>Backup (with proper locking) local domain directories into a tar file.</p> <h3>domain backup online</h3>
<p>Copy a running DC's current DB into a backup tar file.</p> <h3>domain backup rename</h3>
<p>Copy a running DC's DB to backup file, renaming the domain in the process.</p> <h3>domain backup restore</h3>
<p>Restore the domain's DB from a backup-file.</p> <h3>domain auth policy</h3>
<p>Manage authentication policies.</p> <h3>domain auth policy list</h3>
<p>List authentication policies on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--json</p>
<p>View authentication policies as JSON instead of a list.</p> <h3>domain auth policy view</h3>
<p>View an authentication policy on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of the authentication policy to view (required).</p> <h3>domain auth policy create</h3>
<p>Create authentication policies on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of the authentication policy (required).</p>
<p>--description</p>
<p>Optional description for the authentication policy.</p>
<p>--protect</p>
<p>Protect authentication policy from accidental deletion.</p><p>Cannot be used together with --unprotect.</p> <p>--unprotect</p>
<p>Unprotect authentication policy from accidental deletion.</p><p>Cannot be used together with --protect.</p> <p>--audit</p>
<p>Only audit authentication policy.</p><p>Cannot be used together with --enforce.</p> <p>--enforce</p>
<p>Enforce authentication policy.</p><p>Cannot be used together with --audit.</p> <p>--strong-ntlm-policy</p>
<p>Strong NTLM Policy (Disabled, Optional, Required).</p>
<p>--user-tgt-lifetime-mins</p>
<p>Ticket-Granting-Ticket lifetime for user accounts.</p>
<p>--user-allow-ntlm-auth</p>
<p>Allow <b>NTLM</b> and <b> Interactive NETLOGON SamLogon</b> authentication despite the fact that <b>allowed-to-authenticate-from</b> is in use, which would otherwise restrict the user to selected devices.</p>
<p>--user-allowed-to-authenticate-from</p>
<p>Conditions a device must meet for users covered by this policy to be allowed to authenticate. While this is a restriction on the device, any conditional ACE rules are expressed as if the device was a user.</p><p>Must be a valid SDDL string without reference to Device keywords.</p>
<p>Example: <b>O:SYG:SYD:(XA;OICI;CR;;;WD;(Member_of {SID(AU)}))</b></p> <p>--user-allowed-to-authenticate-to=SDDL</p>
<p>This policy, applying to a user account that is offering a service, eg a web server with a user account, restricts which accounts may access it.</p><p>Must be a valid SDDL string. The SDDL can reference both bare (user) and Device conditions.</p>
<p>SDDL Example: <b>O:SYG:SYD:(XA;OICI;CR;;;WD;(Member_of {SID(AO)}))</b></p> <p>--service-tgt-lifetime-mins</p>
<p>Ticket-Granting-Ticket lifetime for service accounts.</p>
<p>--service-allow-ntlm-auth</p>
<p>Allow NTLM network authentication when service is restricted to selected devices.</p>
<p>--service-allowed-to-authenticate-from</p>
<p>Conditions a device must meet for service accounts covered by this policy to be allowed to authenticate. While this is a restriction on the device, any conditional ACE rules are expressed as if the device was a user.</p><p>Must be a valid SDDL string without reference to Device keywords.</p>
<p>SDDL Example: <b>O:SYG:SYD:(XA;OICI;CR;;;WD;(Member_of {SID(AU)}))</b></p> <p>--service-allowed-to-authenticate-to=SDDL</p>
<p>This policy, applying to a service account (eg a Managed Service Account, Group Managed Service Account), restricts which accounts may access it.</p><p>Must be a valid SDDL string. The SDDL can reference both bare (user) and Device conditions.</p>
<p>SDDL Example: <b>O:SYG:SYD:(XA;OICI;CR;;;WD;(Member_of {SID(AO)}))</b></p> <p>--computer-tgt-lifetime-mins</p>
<p>Ticket-Granting-Ticket lifetime for computer accounts.</p>
<p>--computer-allowed-to-authenticate-to=SDDL</p>
<p>This policy, applying to a computer account (eg a server or workstation), restricts which accounts may access it.</p><p>Must be a valid SDDL string. The SDDL can reference both bare (user) and Device conditions.</p>
<p>SDDL Example: <b>O:SYG:SYD:(XA;OICI;CR;;;WD;(Member_of {SID(AO)}))</b></p> <h3>domain auth policy modify</h3>
<p>Modify authentication policies on the domain. The same options apply as for <b>domain auth policy create</b>.</p> <h3>domain auth policy delete</h3>
<p>Delete authentication policies on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication policy to delete (required).</p>
<p>--force</p>
<p>Force authentication policy delete even if it is protected.</p> <h3>domain auth policy user-allowed-to-authenticate-from set</h3>
<p>Set the user-allowed-to-authenticate-from property by scenario.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication policy.</p>
<p>--by-group=GROUP</p>
<p>User is allowed to authenticate, if the device they authenticate from is assigned and granted membership of a given <b>GROUP</b>.</p>
<p>--silo=SILO</p>
<p>User is allowed to authenticate, if the device they authenticate from is assigned and granted membership of a given <b>SILO</b>.</p> <h3>domain auth policy user-allowed-to-authenticate-to set</h3>
<p>Set the user-allowed-to-authenticate-to property by scenario.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication policy.</p>
<p>--group=GROUP</p>
<p>The user account, offering a network service, covered by this policy, will only be allowed access from other accounts that are members of the given <b>GROUP</b>.</p>
<p>--silo=SILO</p>
<p>The user account, offering a network service, covered by this policy, will only be allowed access from other accounts that are assigned to, granted membership of (and meet any authentication conditions of) the given <b>SILO</b>.</p> <h3>domain auth policy service-allowed-to-authenticate-from set</h3>
<p>Set the service-allowed-to-authenticate-from property by scenario.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication policy.</p>
<p>--group=GROUP</p>
<p>The service account (eg a Managed Service Account, Group Managed Service Account) is allowed to authenticate, if the device it authenticates from is a member of the given <b>GROUP</b>.</p>
<p>--silo=SILO</p>
<p>The service account (eg a Managed Service Account, Group Managed Service Account) is allowed to authenticate, if the device it authenticates from is assigned and granted membership of a given <b>SILO</b>.</p> <h3>domain auth policy service-allowed-to-authenticate-to set</h3>
<p>Set the service-allowed-to-authenticate-to property by scenario.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication policy.</p>
<p>--group=GROUP</p>
<p>The service account (eg a Managed Service Account, Group Managed Service Account), will only be allowed access by other accounts that are members of the given <b>GROUP</b>.</p>
<p>--silo=SILO</p>
<p>The service account (eg a Managed Service Account, Group Managed Service Account), will only be allowed access by other accounts that are assigned to, granted membership of (and meet any authentication conditions of) the given <b>SILO</b>.</p> <h3>domain auth policy computer-allowed-to-authenticate-to set</h3>
<p>Set the computer-allowed-to-authenticate-to property by scenario.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication policy.</p>
<p>--group=GROUP</p>
<p>The computer account (eg a server or workstation), will only be allowed access by other accounts that are members of the given <b>GROUP</b>.</p>
<p>--silo=SILO</p>
<p>The computer account (eg a server or workstation), will only be allowed access by other accounts that are assigned to, granted membership of (and meet any authentication conditions of) the given <b>SILO</b>.</p> <h3>domain auth silo</h3>
<p>Manage authentication silos.</p> <h3>domain auth silo list</h3>
<p>List authentication silos on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--json</p>
<p>View authentication silos as JSON instead of a list.</p> <h3>domain auth silo view</h3>
<p>View an authentication silo on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of the authentication silo to view (required).</p> <h3>domain auth silo create</h3>
<p>Create authentication silos on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of the authentication silo (required).</p>
<p>--description</p>
<p>Optional description for the authentication silo.</p>
<p>--user-authentication-policy</p>
<p>User account authentication policy.</p>
<p>--service-authentication-policy</p>
<p>Managed service account authentication policy.</p>
<p>--computer-authentication-policy</p>
<p>Computer authentication policy.</p>
<p>--protect</p>
<p>Protect authentication silo from accidental deletion.</p><p>Cannot be used together with --unprotect.</p> <p>--unprotect</p>
<p>Unprotect authentication silo from accidental deletion.</p><p>Cannot be used together with --protect.</p> <p>--audit</p>
<p>Only audit silo policies.</p><p>Cannot be used together with --enforce.</p> <p>--enforce</p>
<p>Enforce silo policies.</p><p>Cannot be used together with --audit.</p> <h3>domain auth silo modify</h3>
<p>Modify authentication silos on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of the authentication silo (required).</p>
<p>--description</p>
<p>Optional description for the authentication silo.</p>
<p>--user-authentication-policy</p>
<p>User account authentication policy.</p>
<p>--service-authentication-policy</p>
<p>Managed service account authentication policy.</p>
<p>--computer-authentication-policy</p>
<p>Computer authentication policy.</p>
<p>--protect</p>
<p>Protect authentication silo from accidental deletion.</p><p>Cannot be used together with --unprotect.</p> <p>--unprotect</p>
<p>Unprotect authentication silo from accidental deletion.</p><p>Cannot be used together with --protect.</p> <p>--audit</p>
<p>Only audit silo policies.</p><p>Cannot be used together with --enforce.</p> <p>--enforce</p>
<p>Enforce silo policies.</p><p>Cannot be used together with --audit.</p> <h3>domain auth silo delete</h3>
<p>Delete authentication silos on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication silo to delete (required).</p>
<p>--force</p>
<p>Force authentication silo delete even if it is protected.</p> <h3>domain auth silo member grant</h3>
<p>Grant a member access to an authentication silo.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication silo (required).</p>
<p>--member</p>
<p>Member to grant access to the silo (DN or account name).</p> <h3>domain auth silo member list</h3>
<p>List members in an authentication silo.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication silo (required).</p>
<p>--json</p>
<p>View members as JSON instead of a list.</p> <h3>domain auth silo member revoke</h3>
<p>Revoke a member from an authentication silo.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Name of authentication silo (required).</p>
<p>--member</p>
<p>Member to revoke from the silo (DN or account name).</p> <h3>domain claim claim-type list</h3>
<p>List claim types on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--json</p>
<p>View claim types as JSON instead of a list.</p> <h3>domain claim claim-type view</h3>
<p>View a single claim type on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Display name of claim type to view (required).</p> <h3>domain claim claim-type create</h3>
<p>Create claim types on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--attribute</p>
<p>Attribute of claim type to create (required).</p>
<p>--class</p>
<p>Object classes to set claim type to.</p><p>Example: --class=user --class=computer</p> <p>--name</p>
<p>Optional display name or use attribute name.</p>
<p>--description</p>
<p>Optional description or use from attribute.</p>
<p>--enable</p>
<p>Enable claim type.</p><p>Cannot be used together with --disable.</p> <p>--disable</p>
<p>Disable claim type.</p><p>Cannot be used together with --enable.</p> <p>--protect</p>
<p>Protect claim type from accidental deletion.</p><p>Cannot be used together with --unprotect.</p> <p>--unprotect</p>
<p>Unprotect claim type from accidental deletion.</p><p>Cannot be used together with --protect.</p> <h3>domain claim claim-type modify</h3>
<p>Modify claim types on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Display name of claim type to modify (required).</p>
<p>--class</p>
<p>Object classes to set claim type to.</p><p>Example: --class=user --class=computer</p> <p>--description</p>
<p>Set the claim type description.</p>
<p>--enable</p>
<p>Enable claim type.</p><p>Cannot be used together with --disable.</p> <p>--disable</p>
<p>Disable claim type.</p><p>Cannot be used together with --enable.</p> <p>--protect</p>
<p>Protect claim type from accidental deletion.</p><p>Cannot be used together with --unprotect.</p> <p>--unprotect</p>
<p>Unprotect claim type from accidental deletion.</p><p>Cannot be used together with --protect.</p> <h3>domain claim claim-type delete</h3>
<p>Delete claim types on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Display name of claim type to delete (required).</p>
<p>--force</p>
<p>Force claim type delete even if it is protected.</p> <h3>domain claim value-type list</h3>
<p>List claim value types on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--json</p>
<p>View claim value types as JSON instead of a list.</p> <h3>domain claim value-type view</h3>
<p>View a single claim value type on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Display name of claim value type to view (required).</p> <h3>domain classicupgrade [options] classic_smb_conf</h3>
<p>Upgrade from Samba classic (NT4-like) database to Samba AD DC database.</p> <h3>domain dcpromo dnsdomain [DC|RODC] [options]</h3>
<p>Promote an existing domain member or NT4 PDC to an AD DC.</p> <h3>domain demote</h3>
<p>Demote ourselves from the role of domain controller.</p> <h3>domain exportkeytab keytab [options]</h3>
<p>Dumps Kerberos keys of the domain into a keytab.</p> <h3>domain functionalprep [options]</h3>
<p>Prepare a domain for functional level upgrade. If <b>--functional-level</b> is not used, the latest supported version is used (currently 2016).</p>
<p>There are two aspects to this preparation, relating to the forest and the domain. By default both are run. If either of <b>--forest-prep</b> or <b>--domain-prep</b> are used, only the corresponding preparation is made. If both arguments are used together, all preparation is done, just as when neither is used.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--functional-level [2008_R2|2012|2012_R2|2016]</p>
<p>The functional level to prepare for. The default is 2016.</p>
<p>--forest-prep</p>
<p>Run forest preparation only (unless --domain-prep is also used).</p>
<p>--domain-prep</p>
<p>Run domain preparation only (unless --forest-prep is also used).</p> <h3>domain info ip_address [options]</h3>
<p>Print basic info about a domain and the specified DC.</p> <h3>domain join dnsdomain [DC|RODC|MEMBER|SUBDOMAIN] [options]</h3>
<p>Join a domain as either member or backup domain controller.</p> <h3>domain kds root-key</h3>
<p>Manage Key Distribution Service root keys.</p> <h3>domain kds root-key create [options]</h3>
<p>Create KDS root keys</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--use-start-time=[&quot;now&quot;|iso8601 or LDIF time string]</p>
<p>The key will be valid from this time.</p><p>Valid time format are the string &quot;now&quot;, the LDIF format <b>YYYYmmddHHMMSS.0Z</b>, or the ISO format <b>YYYY-mm-dd[*HH[:MM[:SS[.fff[fff]]]][+HH:MM[:SS[.ffffff]]]]</b> where the '*' can be any character, and the optional last '[+HH:MM[:SS[.ffffff]]]' is a timezone offset (e.g. '+00:00' for UTC).</p> <p>--json</p>
<p>Output results in JSON format.</p> <h3>domain kds root-key delete --name={GUID}</h3>
<p>Delete the named KDS root key. Use <b>samba-tool domain kds root-key list</b> to find the name of the key.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name=NAME</p>
<p>The name of the key to delete. It will be a GUID.</p>
<p>-v, --verbose</p>
<p>Print all attributes (except secret ones, unless --show secrets is used).</p>
<p>--json</p>
<p>Output results in JSON format.</p> <h3>domain kds root-key list [options]</h3>
<p>List KDS root keys. The newest keys are listed first.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--show-secrets</p>
<p>Print secret or potentially sensitive attributes, namely msKds-RootKeyData and msKds-SecretAgreementParam.</p>
<p>-v, --verbose</p>
<p>Print more attributes (but not secret ones, unless --show secrets is also used).</p>
<p>--json</p>
<p>Output results in JSON format.</p> <h3>domain kds root-key view [options]</h3>
<p>View a KDS root key. The default output is similar to that of <b>samba-tool domain kds root-key list --verbose</b>, but with only one key show. The key can be selected by using <b>--latest</b> for the most recent key, or <b>--name</b> to select a key by name.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--latest</p>
<p>View the most recent root key.</p>
<p>--name=NAME</p>
<p>The name of the key to view. It will be a GUID.</p>
<p>-v, --verbose</p>
<p>Print all attributes (except secret ones, unless --show secrets is used). This includes attributes that are only useful for LDB bookkeeping.</p>
<p>--json</p>
<p>Output results in JSON format.</p> <h3>domain leave [options]</h3>
<p>Run on a domain member, this will cause it to leave the domain.</p>
<p>To remove a domain server from the domain, you first need <b>samba-tool domain demote</b>.</p>
<p>--keep-account</p>
<p>Disable the machine account instead of deleting it.</p> <h3>domain level show|raise options [options]</h3>
<p>Show/raise domain and forest function levels.</p> <h3>domain passwordsettings set options [options]</h3>
<p>Set password settings, including complexity requirements, lockout policy, history length, minimum password length, and minimum and maximum password age on a Samba AD DC server.</p>
<p>Use against a Windows DC is possible, but group policy will override it.</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p>
<p>-q, --quiet</p>
<p>Be quiet</p>
<p>--complexity=COMPLEXITY</p>
<p>The password complexity (on | off | default). Default is 'on'</p>
<p>--store-plaintext=STORE_PLAINTEXT</p>
<p>Store plaintext passwords where account have 'store passwords with reversible encryption' set (on | off | default). Default is 'off'</p>
<p>--history-length=HISTORY_LENGTH</p>
<p>The password history length (<i>integer</i> | default). Default is 24.</p>
<p>--min-pwd-length=MIN_PWD_LENGTH</p>
<p>The minimum password length (<i>integer</i> | default). Default is 7.</p>
<p>--min-pwd-age=MIN_PWD_AGE</p>
<p>The minimum password age (<i>number of days</i> | default). Default is 1.</p>
<p>--max-pwd-age=MAX_PWD_AGE</p>
<p>The maximum password age (<i>number of days</i> | default). Default is 43.</p>
<p>--account-lockout-duration=ACCOUNT_LOCKOUT_DURATION</p>
<p>The length of time an account is locked out after exceeding the limit on bad password attempts (<i>number of minutes</i> | default). Default is 30 mins.</p>
<p>--account-lockout-threshold=ACCOUNT_LOCKOUT_THRESHOLD</p>
<p>The number of bad password attempts allowed before locking out the account (<i>integer</i> | default). Default is 0 (never lock out).</p>
<p>--reset-account-lockout-after=RESET_ACCOUNT_LOCKOUT_AFTER</p>
<p>After this time is elapsed, the recorded number of attempts restarts from zero (<i>integer</i> | default). Default is 30.</p> <h3>domain passwordsettings show options [options]</h3>
<p>Display current password settings for the domain.</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p> <h3>domain passwordsettings pso</h3>
<p>Manage fine-grained Password Settings Objects (PSOs).</p> <h3>domain passwordsettings pso apply pso-name user-or-group-name [options]</h3>
<p>Applies a PSO's password policy to a user or group.</p> <h3>domain passwordsettings pso create pso-name precedence [options]</h3>
<p>Creates a new Password Settings Object (PSO).</p> <h3>domain passwordsettings pso delete pso-name [options]</h3>
<p>Deletes a Password Settings Object (PSO).</p> <h3>domain passwordsettings pso list [options]</h3>
<p>Lists all Password Settings Objects (PSOs).</p> <h3>domain passwordsettings pso set pso-name [options]</h3>
<p>Modifies a Password Settings Object (PSO).</p> <h3>domain passwordsettings pso show user-name [options]</h3>
<p>Displays a Password Settings Object (PSO).</p> <h3>domain passwordsettings pso show-user pso-name [options]</h3>
<p>Displays the Password Settings that apply to a user.</p> <h3>domain passwordsettings pso unapply pso-name user-or-group-name [options]</h3>
<p>Updates a PSO to no longer apply to a user or group.</p> <h3>domain provision</h3>
<p>Promote an existing domain member or NT4 PDC to an AD DC.</p> <h3>domain schemaupgrade [options]</h3>
<p>Upgrade the schema.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--schema [2012|2012_R2|2016|2019]</p>
<p>Upgrade to this Windows schema level. The default is 2019.</p>
<p>--ldf-file</p>
<p>Apply the schema changes in this LDIF file, rather than updating to a standard schema level.</p>
<p>--base-dir</p>
<p>Specify an alternate location to find schema LDIF files.</p> <h3>domain tombstones expunge NC [NC [...]] [options]</h3>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p>
<p>--current-time=YYYY-MM-DD</p>
<p>The current time to evaluate the tombstone lifetime from, expressed as YYYY-MM-DD</p>
<p>--tombstone-lifetime=DAYS</p>
<p>Number of days a tombstone should be preserved for</p> <h3>domain trust</h3>
<p>Domain and forest trust management.</p> <h3>domain trust create DOMAIN options [options]</h3>
<p>Create a domain or forest trust.</p> <h3>domain trust modify DOMAIN options [options]</h3>
<p>Modify a domain or forest trust.</p> <h3>domain trust delete DOMAIN options [options]</h3>
<p>Delete a domain trust.</p> <h3>domain trust list options [options]</h3>
<p>List domain trusts.</p> <h3>domain trust namespaces [DOMAIN] options [options]</h3>
<p>Manage forest trust namespaces.</p> <h3>domain trust show DOMAIN options [options]</h3>
<p>Show trusted domain details.</p> <h3>domain trust validate DOMAIN options [options]</h3>
<p>Validate a domain trust.</p> <h3>drs</h3>
<p>Manage Directory Replication Services (DRS).</p> <h3>drs bind</h3>
<p>Show DRS capabilities of a server.</p> <h3>drs clone-dc-database dnsdomain</h3><p> --targetdir=DIR [options]&quot;</p>
<p>Replicate an initial clone of domain, but DO NOT JOIN it.</p>
<p>--server=DC</p>
<p>Clone this DC.</p>
<p>--targetdir=TARGETDIR</p>
<p>where to store provision (required).</p>
<p>-q, --quiet</p>
<p>Be quiet.</p>
<p>--include-secrets</p>
<p>Also replicate secret values.</p>
<p>--backend-store=BACKENDSTORE</p>
<p>Specify the database backend to be used (default is tdb).</p>
<p>--backend-store-size=SIZE</p>
<p>Specify the size of the backend database, currentlyonly supported by lmdb backends (default is 8 GB).</p> <h3>drs uptodateness [options]</h3>
<p>Show uptodateness status.</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p>
<p>-p PARTITION, --partition=PARTITION</p>
<p>restrict to this partition</p>
<p>--json</p>
<p>Print data in json format</p>
<p>--maximum</p>
<p>Print maximum out-of-date-ness only</p>
<p>--median</p>
<p>Print median out-of-date-ness only</p>
<p>--full</p>
<p>Print full out-of-date-ness data</p> <h3>drs kcc</h3>
<p>Trigger knowledge consistency center run.</p> <h3>drs options</h3>
<p>Query or change <i>options</i> for NTDS Settings object of a domain controller.</p> <h3>drs replicate destination_DC source_DC NC [options]</h3>
<p>Replicate a naming context between two DCs.</p> <h3>drs showrepl</h3>
<p>Show replication status. The [--json] option results in JSON output, and with the [--summary] option produces very little output when the replication status seems healthy.</p> <h3>dsacl</h3>
<p>Administer DS ACLs</p> <h3>dsacl delete</h3>
<p>Delete an access list entry on a directory object.</p> <h3>dsacl get</h3>
<p>Print access list on a directory object.</p> <h3>dsacl set</h3>
<p>Modify access list on a directory object.</p> <h3>forest</h3>
<p>Manage Forest configuration.</p> <h3>forest directory_service</h3>
<p>Manage directory_service behaviour for the forest.</p> <h3>forest directory_service dsheuristics VALUE</h3>
<p>Modify dsheuristics directory_service configuration for the forest.</p> <h3>forest directory_service show</h3>
<p>Show current directory_service configuration for the forest.</p> <h3>fsmo</h3>
<p>Manage Flexible Single Master Operations (FSMO).</p> <h3>fsmo seize [options]</h3>
<p>Seize the role.</p> <h3>fsmo show</h3>
<p>Show the roles.</p> <h3>fsmo transfer [options]</h3>
<p>Transfer the role.</p> <h3>gpo</h3>
<p>Manage Group Policy Objects (GPO).</p> <h3>gpo aclcheck [options]</h3>
<p>Create an empty GPO.</p>
<p>Check all GPOs have matching LDAP and DS ACLs.</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p> <h3>gpo admxload [options]</h3>
<p>Loads samba admx files to sysvol</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p>
<p>--admx-dir=ADMX_DIR</p>
<p>Directory where admx templates are stored</p> <h3>gpo backup gpo[options]</h3>
<p>Backup a GPO.</p>
<p>-H H</p>
<p>LDB URL for database or target server</p>
<p>--tmpdir=TMPDIR</p>
<p>Temporary directory for copying policy files</p>
<p>--generalize</p>
<p>Generalize XML entities to restore</p>
<p>--entities=ENT_FILE</p>
<p>File to export defining XML entities for the restore</p> <h3>gpo create displayname [options]</h3>
<p>Create an empty GPO.</p> <h3>gpo cse list</h3>
<p>List the registered Client Side Extensions (CSEs) on the current host.</p> <h3>gpo cse register cse_file cse_name [options]</h3>
<p>Register a Client Side Extension (CSE) on the current host.</p>
<p>This command takes a CSE filename as an argument, and registers it for applying policy on the current host. This is not necessary for CSEs which are distributed with the current version of Samba, but is useful for installing experimental CSEs or custom built CSEs.</p>
<p>The <i>cse_file</i> argument MUST be a permanent location for the CSE. The register command does not copy the file to some other directory. The samba-gpupdate command will execute the CSE from the exact location specified from this command.</p>
<p>--machine</p>
<p>Whether to register the CSE as Machine policy</p>
<p>--user</p>
<p>Whether to register the CSE as User policy</p> <h3>gpo cse unregister GUID</h3>
<p>Unregister a Client Side Extension (CSE) from the current host.</p>
<p>This command takes a unique GUID as an argument (representing a registered CSE), and unregisters it for applying policy on the current host. Use the `samba-tool gpo cse list` command to determine the unique GUIDs of CSEs.</p> <h3>gpo del gpo [options]</h3>
<p>Delete GPO.</p> <h3>gpo dellink container_dn gpo [options]</h3>
<p>Delete GPO link from a container.</p> <h3>gpo fetch gpo [options]</h3>
<p>Download a GPO.</p> <h3>gpo getinheritance container_dn [options]</h3>
<p>Get inheritance flag for a container.</p> <h3>gpo getlink container_dn [options]</h3>
<p>List GPO Links for a container.</p> <h3>gpo list username [options]</h3>
<p>List GPOs for an account.</p> <h3>gpo listall</h3>
<p>List all GPOs.</p> <h3>gpo listcontainers gpo [options]</h3>
<p>List all linked containers for a GPO.</p> <h3>gpo load gpo [options]</h3>
<p>Load policies onto a GPO.</p>
<p>Reads json from standard input until EOF, unless a json formatted file is provided via --content.</p>
<p>Example json_input:</p>
 <pre>[
    {
        &quot;keyname&quot;: &quot;Software\Policies\Mozilla\Firefox\Homepage&quot;,
        &quot;valuename&quot;: &quot;StartPage&quot;,
        &quot;class&quot;: &quot;USER&quot;,
        &quot;type&quot;: &quot;REG_SZ&quot;,
        &quot;data&quot;: &quot;homepage&quot;
    },
    {
        &quot;keyname&quot;: &quot;Software\Policies\Mozilla\Firefox\Homepage&quot;,
        &quot;valuename&quot;: &quot;URL&quot;,
        &quot;class&quot;: &quot;USER&quot;,
        &quot;type&quot;: &quot;REG_SZ&quot;,
        &quot;data&quot;: &quot;google.com&quot;
    },
    {
        &quot;keyname&quot;: &quot;Software\Microsoft\Internet Explorer\Toolbar&quot;,
        &quot;valuename&quot;: &quot;IEToolbar&quot;,
        &quot;class&quot;: &quot;USER&quot;,
        &quot;type&quot;: &quot;REG_BINARY&quot;,
        &quot;data&quot;: [0]
    },
    {
        &quot;keyname&quot;: &quot;Software\Policies\Microsoft\InputPersonalization&quot;,
        &quot;valuename&quot;: &quot;RestrictImplicitTextCollection&quot;,
        &quot;class&quot;: &quot;USER&quot;,
        &quot;type&quot;: &quot;REG_DWORD&quot;,
        &quot;data&quot;: 1
    }
    ]
    </pre> <p>Valid class attributes: MACHINE|USER|BOTH Data arrays are interpreted as bytes.</p>
<p>The --machine-ext-name and --user-ext-name options are multi-value inputs which respectively set the gPCMachineExtensionNames and gPCUserExtensionNames ldap attributes on the GPO. These attributes must be set to the correct GUID names for Windows Group Policy to work correctly. These GUIDs represent the client side extensions to apply on the machine. Linux Group Policy does not enforce this constraint. {35378EAC-683F-11D2-A89A-00C04FBBCFA2} is provided by default, which enables most Registry policies.</p>
<p>-H H</p>
<p>LDB URL for database or target server</p>
<p>--content=CONTENT</p>
<p>JSON file of policy inputs</p>
<p>--machine-ext-name=MACHINE_EXTS</p>
<p>A machine extension name to add to gPCMachineExtensionNames</p>
<p>--user-ext-name=USER_EXTS</p>
<p>A user extension name to add to gPCUserExtensionNames</p>
<p>--replace</p>
<p>Replace the existing Group Policies, rather than merging</p> <h3>gpo manage security list gpo [options]</h3>
<p>List Samba Security Group Policy from the sysvol.</p>
<p>This command lists security settings from the sysvol that will be applied to winbind clients. These settings only apply to the AD DC.</p>
<p>Example:</p>
 <pre>samba-tool gpo manage security list {31B2F340-016D-11D2-945F-00C04FB984F9}</pre> 

<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p> <h3>gpo manage security set gpo [options]</h3>
<p>Set Samba Security Group Policy to the sysvol.</p>
<p>This command sets a security setting to the sysvol for applying to winbind clients. Not providing a value will unset the policy. These settings only apply to the AD DC.</p>
<p>Example:</p>
 <pre>samba-tool gpo manage security set {31B2F340-016D-11D2-945F-00C04FB984F9} MaxTicketAge 10</pre> <p>Possible policies:</p>
<p>MaxTicketAge</p>
<p>Maximum lifetime for user ticket (hours).</p>
<p>MaxServiceAge</p>
<p>Maximum lifetime for service ticket in minutes. Defined in minutes</p>
<p>MaxRenewAge</p>
<p>Maximum lifetime for user ticket renewal, in minutes.</p>
<p>MinimumPasswordAge</p>
<p>Minimum password age, in days.</p>
<p>MaximumPasswordAge</p>
<p>Maximum password age, in days.</p>
<p>MinimumPasswordLength</p>
<p>Minimum password length, in characters.</p>
<p>PasswordComplexity</p>
<p>Password must meet complexity requirements. 1 is Enabled, 0 is Disabled.</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p>
<p>List Samba Security Group Policy from the sysvol.</p>
<p>This command lists security settings from the sysvol that will be applied to winbind clients. These settings only apply to the AD DC.</p>
<p>Example:</p>
 <pre>samba-tool gpo manage security list {31B2F340-016D-11D2-945F-00C04FB984F9}</pre> 

<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p> <h3>gpo manage smb_conf list</h3>
<p>List smb.conf settings from the sysvol that will be applied to winbind clients.</p>
<p>Example:</p>
 <pre>samba-tool gpo manage smb_conf list {31B2F340-016D-11D2-945F-00C04FB984F9}</pre> 

<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p> <h3>gpo manage smb_conf set gpo [value] [options]</h3>
<p>Set or unset an smb.conf setting to the sysvol for applying to winbind clients.</p>
<p>If a value is provided, that is the smb.conf value used; if no value is provided, the policy is removed.</p>
<p>Example:</p>
 <pre>samba-tool gpo manage smb_conf set {31B2F340-016D-11D2-945F-00C04FB984F9} 'apply gpo policies' yes</pre> 

<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p> <h3>gpo setinheritance container_dn block|inherit [options]</h3>
<p>Set inheritance flag on a container.</p> <h3>gpo setlink container_dn gpo [options]</h3>
<p>Add or Update a GPO link to a container.</p> <h3>gpo removegpo [options]</h3>
<p>Show information for a GPO.</p>
<p>Remove policies from a GPO.</p>
<p>Reads json from standard input until EOF, unless a json formatted file is provided via --content.</p>
 <pre>Example json_input:
[
    {
        &quot;keyname&quot;: &quot;Software\Policies\Mozilla\Firefox\Homepage&quot;,
        &quot;valuename&quot;: &quot;StartPage&quot;,
        &quot;class&quot;: &quot;USER&quot;,
    },
    {
        &quot;keyname&quot;: &quot;Software\Policies\Mozilla\Firefox\Homepage&quot;,
        &quot;valuename&quot;: &quot;URL&quot;,
        &quot;class&quot;: &quot;USER&quot;,
    },
    {
        &quot;keyname&quot;: &quot;Software\Microsoft\Internet Explorer\Toolbar&quot;,
        &quot;valuename&quot;: &quot;IEToolbar&quot;,
        &quot;class&quot;: &quot;USER&quot;
    },
    {
        &quot;keyname&quot;: &quot;Software\Policies\Microsoft\InputPersonalization&quot;,
        &quot;valuename&quot;: &quot;RestrictImplicitTextCollection&quot;,
        &quot;class&quot;: &quot;USER&quot;
    }
]</pre> <p>Valid class attributes: MACHINE|USER|BOTH</p>
<p>-H H</p>
<p>LDB URL for database or target server</p>
<p>--content=CONTENT</p>
<p>JSON file of policy inputs</p>
<p>--machine-ext-name=MACHINE_EXTS</p>
<p>A machine extension name to remove from gPCMachineExtensionNames</p>
<p>--user-ext-name=USER_EXTS</p>
<p>A user extension name to remove from gPCUserExtensionNames</p>
<p>--color=always|never|auto</p>
<p>use colour if available (default: auto)</p> <h3>gpo restore displayname backup location [options]</h3>
<p>Restore a GPO to a new container.</p>
<p>-H H</p>
<p>LDB URL for database or target server</p>
<p>--tmpdir=TMPDIR</p>
<p>Temporary directory for copying policy files</p>
<p>--entities=ENTITIES</p>
<p>File defining XML entities to insert into DOCTYPE header</p>
<p>--restore-metadata</p>
<p>Keep the old GPT.INI file and associated version number</p> <h3>gpo show gpo [options]</h3>
<p>Show information for a GPO.</p> <h3>gpo manage symlink list</h3>
<p>List VGP Symbolic Link Group Policy from the sysvol</p> <h3>gpo manage symlink add</h3>
<p>Adds a VGP Symbolic Link Group Policy to the sysvol</p> <h3>gpo manage symlink remove</h3>
<p>Removes a VGP Symbolic Link Group Policy from the sysvol</p> <h3>gpo manage files list</h3>
<p>List VGP Files Group Policy from the sysvol</p> <h3>gpo manage files add</h3>
<p>Add VGP Files Group Policy to the sysvol</p> <h3>gpo manage files remove</h3>
<p>Remove VGP Files Group Policy from the sysvol</p> <h3>gpo manage openssh list</h3>
<p>List VGP OpenSSH Group Policy from the sysvol</p> <h3>gpo manage openssh set</h3>
<p>Sets a VGP OpenSSH Group Policy to the sysvol</p> <h3>gpo manage sudoers add</h3>
<p>Adds a Samba Sudoers Group Policy to the sysvol.</p> <h3>gpo manage sudoers list</h3>
<p>List Samba Sudoers Group Policy from the sysvol.</p> <h3>gpo manage sudoers remove</h3>
<p>Removes a Samba Sudoers Group Policy from the sysvol.</p> <h3>gpo manage scripts startup list</h3>
<p>List VGP Startup Script Group Policy from the sysvol</p> <h3>gpo manage scripts startup add</h3>
<p>Adds VGP Startup Script Group Policy to the sysvol</p> <h3>gpo manage scripts startup remove</h3>
<p>Removes VGP Startup Script Group Policy from the sysvol</p> <h3>gpo manage motd list</h3>
<p>List VGP MOTD Group Policy from the sysvol.</p> <h3>gpo manage motd set</h3>
<p>Sets a VGP MOTD Group Policy to the sysvol</p> <h3>gpo manage issue list</h3>
<p>List VGP Issue Group Policy from the sysvol.</p> <h3>gpo manage issue set</h3>
<p>Sets a VGP Issue Group Policy to the sysvol</p> <h3>gpo manage access add</h3>
<p>Adds a VGP Host Access Group Policy to the sysvol</p> <h3>gpo manage access list</h3>
<p>List VGP Host Access Group Policy from the sysvol</p> <h3>gpo manage access remove</h3>
<p>Remove a VGP Host Access Group Policy from the sysvol</p> <h3>group</h3>
<p>Manage groups.</p> <h3>group add groupname [options]</h3>
<p>Create a new AD group.</p> <h3>group create groupname [options]</h3>
<p>Add a new AD group. This is a synonym for the samba-tool group add command and is available for compatibility reasons only. Please use samba-tool group add instead.</p> <h3>group addmembers groupname members [options]</h3>
<p>Add members to an AD group.</p> <h3>group addunixattrs groupname gidnumber [options]</h3>
<p>Add RFC2307 Unix attributes to a group account in the Active Directory domain. The groupname specified on the command is the sAMaccountName.</p>
<p>Unix (RFC2307) attributes will be added to the group account.</p>
<p>Add 'idmap_ldb:use rfc2307 = Yes' to smb.conf to use these attributes for UID/GID mapping.</p>
<p>The command may be run from the root userid or another authorized userid. The -H or --URL= option can be used to execute the command against a remote server.</p>
<p>Example1:</p>
 <pre>samba-tool group addunixattrs Group1 10000</pre> <p>Example1 shows how to add RFC2307 attributes to a domain enabled group account.</p>
<p>The groups Unix ID will be set to '10000', provided this ID isn't already in use.</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p> <h3>group delete groupname [options]</h3>
<p>Delete an AD group.</p> <h3>group edit groupname</h3>
<p>Edit a group AD object.</p>
<p>--editor=EDITOR</p>
<p>Specifies the editor to use instead of the system default, or 'vi' if no system default is set.</p> <h3>group list</h3>
<p>List all groups.</p> <h3>group listmembers groupname [options]</h3>
<p>List all members of the specified AD group.</p>
<p>By default the sAMAccountNames are listed. If no sAMAccountName is available, the CN will be used instead.</p>
<p>--full-dn</p>
<p>List the distinguished names instead of the sAMAccountNames.</p>
<p>--hide-expired</p>
<p>Do not list expired group members.</p>
<p>--hide-disabled</p>
<p>Do not list disabled group members.</p> <h3>group move groupname new_parent_dn [options]</h3>
<p>This command moves a group into the specified organizational unit or container.</p>
<p>The groupname specified on the command is the sAMAccountName.</p>
<p>The name of the organizational unit or container can be specified as a full DN or without the domainDN component.</p> <h3>group removemembers groupname members [options]</h3>
<p>Remove members from the specified AD group.</p> <h3>group show groupname [options]</h3>
<p>Show group object and it's attributes.</p> <h3>group stats [options]</h3>
<p>Show statistics for overall groups and group memberships.</p> <h3>group rename groupname [options]</h3>
<p>Rename a group and related attributes.</p>
<p>This command allows to set the group's name related attributes. The group's CN will be renamed automatically. The group's CN will be the sAMAccountName. Use the --force-new-cn option to specify the new CN manually and the --reset-cn to reset this change.</p>
<p>Use an empty attribute value to remove the specified attribute.</p>
<p>The groupname specified on the command is the sAMAccountName.</p>
<p>--force-new-cn=NEW_CN</p>
<p>Specify a new CN (RDN) instead of using the sAMAccountName.</p>
<p>--reset-cn</p>
<p>Set the CN to the sAMAccountName.</p>
<p>--mail-address=MAIL_ADDRESS</p>
<p>New mail address</p>
<p>--samaccountname=SAMACCOUNTNAME</p>
<p>New account name (sAMAccountName/logon name)</p> <h3>ldapcmp <i>URL1</i> <i>URL2</i> <i>domain|configuration|schema|dnsdomain|dnsforest</i> [options]</h3>
<p>Compare two LDAP databases.</p> <h3>ntacl</h3>
<p>Manage NT ACLs.</p> <h3>ntacl changedomsid original-domain-SID new-domain-SID file [options]</h3>
<p>Change the domain SID for ACLs. Can be used to change all entries in acl_xattr when the machine's SID has accidentally changed or the data set has been copied to another machine either via backup/restore or rsync.</p>
<p>--use-ntvfs</p>
<p>Set the ACLs directly to the TDB or xattr. The POSIX permissions will NOT be changed, only the NT ACL will be stored.</p>
<p>--service=SERVICE</p>
<p>Specify the name of the smb.conf service to use. This option is required in combination with the --use-s3fs option.</p>
<p>--use-s3fs</p>
<p>Set the ACLs for use with the default s3fs file server via the VFS layer. This option requires a smb.conf service, specified by the --service=SERVICE option.</p>
<p>--xattr-backend=[native|tdb]</p>
<p>Specify the xattr backend type (native fs or tdb).</p>
<p>--eadb-file=EADB_FILE</p>
<p>Name of the tdb file where attributes are stored.</p>
<p>--recursive</p>
<p>Set the ACLs for directories and their contents recursively.</p>
<p>--follow-symlinks</p>
<p>Follow symlinks when --recursive is specified.</p>
<p>--verbose</p>
<p>Verbosely list files and ACLs which are being processed.</p> <h3>ntacl getdosinfo file [options]</h3>
<p>Get DOS info of a file from xattr.</p> <h3>ntacl get file [options]</h3>
<p>Get ACLs on a file.</p> <h3>ntacl set acl file [options]</h3>
<p>Set ACLs on a file.</p> <h3>ntacl sysvolcheck</h3>
<p>Check sysvol ACLs match defaults (including correct ACLs on GPOs).</p> <h3>ntacl sysvolreset</h3>
<p>Reset sysvol ACLs to defaults (including correct ACLs on GPOs).</p> <h3>ou</h3>
<p>Manage organizational units (OUs).</p> <h3>ou add ou_dn [options]</h3>
<p>Add a new organizational unit.</p>
<p>The name of the organizational unit can be specified as a full DN or without the domainDN component.</p>
<p>--description=DESCRIPTION</p>
<p>Specify OU's description.</p> <h3>ou create ou_dn [options]</h3>
<p>Add a new organizational unit. This is a synonym for the samba-tool ou add command and is available for compatibility reasons only. Please use samba-tool ou add instead.</p> <h3>ou delete ou_dn [options]</h3>
<p>Delete an organizational unit.</p>
<p>The name of the organizational unit can be specified as a full DN or without the domainDN component.</p>
<p>--force-subtree-delete</p>
<p>Delete organizational unit and all children recursively.</p> <h3>ou list [options]</h3>
<p>List all organizational units.</p>
<p>--full-dn</p>
<p>Display DNs including the base DN.</p> <h3>ou listobjects ou_dn [options]</h3>
<p>List all objects in an organizational unit.</p>
<p>The name of the organizational unit can be specified as a full DN or without the domainDN component.</p>
<p>--full-dn</p>
<p>Display DNs including the base DN.</p>
<p>-r|--recursive</p>
<p>List objects recursively.</p> <h3>ou move old_ou_dn new_parent_dn [options]</h3>
<p>Move an organizational unit.</p>
<p>The name of the organizational units can be specified as a full DN or without the domainDN component.</p> <h3>ou rename old_ou_dn new_ou_dn [options]</h3>
<p>Rename an organizational unit.</p>
<p>The name of the organizational units can be specified as a full DN or without the domainDN component.</p> <h3>processes</h3>
<p>List samba server processes.</p>
<p>If no processes are show, but Samba is running, it is possible that samba-tool has not found the correct smb.conf, and the use of -s/--configfile is required.</p>
<p>--name=NAME</p>
<p>Show processes associated with the given name.</p>
<p>--pid=PID</p>
<p>Show names associated with the PID.</p> <h3>rodc</h3>
<p>Manage Read-Only Domain Controller (RODC).</p> <h3>rodc preload SID|DN|accountname [options]</h3>
<p>Preload one account for an RODC.</p> <h3>schema</h3>
<p>Manage and query schema.</p> <h3>schema attribute modify attribute [options]</h3>
<p>Modify the behaviour of an attribute in schema.</p> <h3>schema attribute show attribute [options]</h3>
<p>Display an attribute schema definition.</p> <h3>schema attribute show_oc attribute [options]</h3>
<p>Show objectclasses that MAY or MUST contain this attribute.</p> <h3>schema objectclass show objectclass [options]</h3>
<p>Display an objectclass schema definition.</p> <h3>service-account</h3>
<p>Service account management.</p> <h3>service-account list</h3>
<p>List service accounts on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--json</p>
<p>View service accounts as JSON instead of a list.</p> <h3>service-account view</h3>
<p>View a single service account on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Account name of service account to view (required).</p> <h3>service-account create</h3>
<p>Create a new service account on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Account name of service account (required).</p>
<p>--dns-host-name</p>
<p>DNS hostname of this service account (required).</p>
<p>--group-msa-membership</p>
<p>Optional Group MSA Membership SDDL.</p>
<p>--managed-password-interval</p>
<p>Managed password refresh interval in days.</p> <h3>service-account modify</h3>
<p>Modify an existing service account on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Account name of service account (required).</p>
<p>--dns-host-name</p>
<p>Update DNS hostname of this service account.</p>
<p>--group-msa-membership</p>
<p>Update Group MSA Membership SDDL.</p> <h3>service-account delete</h3>
<p>Delete a service accounts on the domain.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Account name of service account to delete.</p> <h3>service-account group-msa-membership</h3>
<p>Service account Group MSA Membership management.</p> <h3>service-account group-msa-membership show</h3>
<p>Display Group MSA Membership for a service account.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Account name of service account (required).</p>
<p>--json</p>
<p>Return as JSON instead of a list.</p> <h3>service-account group-msa-membership add</h3>
<p>Add a principal to Group MSA Membership for a service account.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Account name of service account (required).</p>
<p>--principal</p>
<p>Name, DN or SID of principal to add.</p> <h3>service-account group-msa-membership remove</h3>
<p>Remove a principal from Group MSA Membership for a service account.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p>
<p>--name</p>
<p>Account name of service account (required).</p>
<p>--principal</p>
<p>Name, DN or SID of principal to remove.</p> <h3>shell</h3>
<p>Opens an interactive Samba Python shell.</p> <h3>shell [options]</h3>
<p>Opens an interactive Python shell for Samba ldb connection.</p>
<p>-H, --URL</p>
<p>LDB URL for database or target server.</p> <h3>sites</h3>
<p>Manage sites.</p> <h3>sites list [options]</h3>
<p>List sites.</p>
<p>--json</p>
<p>Output as JSON instead of a list</p> <h3>sites view site [options]</h3>
<p>View site details.</p> <h3>sites create site [options]</h3>
<p>Create a new site.</p> <h3>sites remove site [options]</h3>
<p>Delete an existing site.</p> <h3>sites subnet list site [options]</h3>
<p>List subnets for a site.</p>
<p>--json</p>
<p>Output as JSON instead of a list</p> <h3>sites subnet view subnet [options]</h3>
<p>View subnet details.</p> <h3>sites subnet create subnet site-of-subnet [options]</h3>
<p>Create a new subnet.</p> <h3>sites subnet remove subnet [options]</h3>
<p>Delete an existing subnet.</p> <h3>sites subnet set-site subnet site-of-subnet [options]</h3>
<p>Assign a subnet to a site.</p> <h3>spn</h3>
<p>Manage Service Principal Names (SPN).</p> <h3>spn add name user [options]</h3>
<p>Create a new SPN.</p> <h3>spn delete name [user] [options]</h3>
<p>Delete an existing SPN.</p> <h3>spn list user [options]</h3>
<p>List SPNs of a given user.</p> <h3>testparm</h3>
<p>Check the syntax of the configuration file.</p> <h3>time</h3>
<p>Retrieve the time on a server.</p> <h3>user</h3>
<p>Manage users.</p> <h3>user add username [password]</h3>
<p>Add a new user to the Active Directory Domain.</p> <h3>user addunixattrs username uid-number [options]</h3>
<p>Add RFC2307 attributes to a user.</p>
<p>This command adds Unix attributes to a user account in the Active Directory domain.</p>
<p>The username specified on the command is the sAMaccountName.</p>
<p>You must supply a unique uid.</p>
<p>Unix (RFC2307) attributes will be added to the user account.</p>
<p>If you supply a group id with '--gid-number', this will be used for the users Unix 'gidNumber' attribute.</p>
<p>If '--gid-number' is not supplied, the users Unix gidNumber will be set to the one found in 'Domain Users', this means Domain Users must have a gidNumber attribute.</p>
<p>If '--unix-home' is not supplied, the users Unix home directory will be set to /home/DOMAIN/username.</p>
<p>If '--login-shell' is not supplied, the users Unix login shell will be set to '/bin/sh'</p>
<p>If ---gecos' is not supplied, the users Unix gecos field will be set to the user's 'CN' attribute.</p>
<p>Add 'idmap_ldb:use rfc2307 = Yes' to the smb.conf on DCs to use these attributes for UID/GID mapping.</p>
<p>The command may be run from the root userid or another authorised userid. The -H or --URL= option can be used to execute the command against a remote server.</p>
<p>Example1:</p>
 <pre>samba-tool user addunixattrs User1 10001</pre> <p>Example1 shows how to add RFC2307 attributes to a domain enabled user account, Domain Users will be set as the users gidNumber.</p>
<p>The users Unix ID will be set to '10001', provided this ID isn't already in use.</p>
<p>Example2:</p>
 <pre>samba-tool user addunixattrs User2 10002 --gid-number=10001 --unix-home=/home/User2</pre> <p>Example2 shows how to add RFC2307 attributes to a domain enabled user account.</p>
<p>The users Unix ID will be set to '10002', provided this ID isn't already in use.</p>
<p>The users gidNumber attribute will be set to '10001'</p>
<p>The users Unix home directory will be set to '/home/user2'</p>
<p>Example3:</p>
 <pre>samba-tool user addunixattrs User3 10003 --gid-number=10001 --login-shell=/bin/false --gecos='User3 test'</pre> <p>Example3 shows how to add RFC2307 attributes to a domain enabled user account.</p>
<p>The users Unix ID will be set to '10003', provided this ID isn't already in use. The users gidNumber attribute will be set to '10001'. The users Unix login shell will be set to '/bin/false'. The users gecos field will be set to 'User3 test'.</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p>
<p>--gid-number=GROUP_ID</p>
<p>User's Unix/RFC2307 GID</p>
<p>--unix-home=DIR</p>
<p>User's Unix/RFC2307 home directory</p>
<p>--login-shell=SHELL</p>
<p>User's Unix/RFC2307 login shell</p>
<p>--gecos=GECOS</p>
<p>User's Unix/RFC2307 GECOS field</p>
<p>--uid=USER_ID</p>
<p>User's Unix/RFC2307 user id</p> <h3>user create username [password]</h3>
<p>Add a new user. This is a synonym for the samba-tool user add command and is available for compatibility reasons only. Please use samba-tool user add instead.</p> <h3>user delete username [options]</h3>
<p>Delete an existing user account.</p> <h3>user disable username</h3>
<p>Disable a user account.</p>
<p>--remove-supplemental-groups</p>
<p>Remove user from all groups, but keep the primary group.</p> <h3>user edit username</h3>
<p>Edit a user account AD object.</p>
<p>--editor=EDITOR</p>
<p>Specifies the editor to use instead of the system default, or 'vi' if no system default is set.</p> <h3>user enable username</h3>
<p>Enable a user account.</p> <h3>user list</h3>
<p>List all users.</p>
<p>By default the user's sAMAccountNames are listed.</p>
<p>--full-dn</p>
<p>List user's distinguished names instead of the sAMAccountNames.</p>
<p>-b BASE_DN|--base-dn=BASE_DN</p>
<p>Specify base DN to use. Only users under the specified base DN will be listed.</p>
<p>--hide-expired</p>
<p>Do not list expired user accounts.</p>
<p>--hide-disabled</p>
<p>Do not list disabled user accounts.</p>
<p>--locked-only</p>
<p>Only list locked user accounts.</p> <h3>user setprimarygroup username primarygroupname</h3>
<p>Set the primary group a user account.</p> <h3>user getgroups username</h3>
<p>Get the direct group memberships of a user account.</p> <h3>user show username [options]</h3>
<p>Display a user AD object.</p>
<p>--attributes=USER_ATTRS</p>
<p>Comma separated list of attributes, which will be printed.</p> <h3>user move username new_parent_dn [options]</h3>
<p>This command moves a user account into the specified organizational unit or container.</p>
<p>The username specified on the command is the sAMAccountName.</p>
<p>The name of the organizational unit or container can be specified as a full DN or without the domainDN component.</p> <h3>user password [options]</h3>
<p>Change password for a user account (the one provided in authentication).</p> <h3>user rename username [options]</h3>
<p>Rename a user and related attributes.</p>
<p>This command allows to set the user's name related attributes. The user's CN will be renamed automatically. The user's new CN will be made up by combining the given-name, initials and surname. A dot ('.') will be appended to the initials automatically, if required. Use the --force-new-cn option to specify the new CN manually and --reset-cn to reset this change.</p>
<p>Use an empty attribute value to remove the specified attribute.</p>
<p>The username specified on the command is the sAMAccountName.</p>
<p>--surname=SURNAME</p>
<p>New surname</p>
<p>--given-name=GIVEN_NAME</p>
<p>New given name</p>
<p>--initials=INITIALS</p>
<p>New initials</p>
<p>--force-new-cn=NEW_CN</p>
<p>Specify a new CN (RDN) instead of using a combination of the given name, initials and surname.</p>
<p>--reset-cn</p>
<p>Set the CN to the default combination of given name, initials and surname.</p>
<p>--display-name=DISPLAY_NAME</p>
<p>New display name</p>
<p>--mail-address=MAIL_ADDRESS</p>
<p>New email address</p>
<p>--samaccountname=SAMACCOUNTNAME</p>
<p>New account name (sAMAccountName/logon name)</p>
<p>--upn=UPN</p>
<p>New user principal name</p> <h3>user sensitive accountname [show|on|off] [options]</h3>
<p>Set/unset or show UF_NOT_DELEGATED for an account.</p>
<p>-H URL, --URL=URL</p>
<p>LDB URL for database or target server</p> <h3>user setexpiry username [options]</h3>
<p>Set the expiration of a user account.</p> <h3>user setpassword username [options]</h3>
<p>Sets or resets the password of a user account.</p> <h3>user unlock username [options]</h3>
<p>This command unlocks a user account in the Active Directory domain.</p> <h3>user getpassword username [options]</h3>
<p>Gets the password of a user account.</p> <h3>user get-kerberos-ticket username [options]</h3>
<p>Gets a Kerberos Ticket Granting Ticket as the account.</p> <h3>user syncpasswords --cache-ldb-initialize [options]</h3>
<p>Syncs the passwords of all user accounts, using an optional script.</p>
<p>Note that this command should run on a single domain controller only (typically the PDC-emulator).</p> <h3>user auth policy assign username [options]</h3>
<p>Set assigned authentication policy for user.</p>
<p>--policy</p>
<p>Name of authentication policy to assign or leave empty to remove.</p> <h3>user auth policy remove username</h3>
<p>Remove assigned authentication policy from user.</p> <h3>user auth policy view username</h3>
<p>View the assigned authentication policy for user.</p> <h3>user auth silo assign username [options]</h3>
<p>Set assigned authentication silo for user.</p>
<p>--silo</p>
<p>Name of authentication silo to assign or leave empty to remove.</p> <h3>user auth silo remove username</h3>
<p>Remove assigned authentication silo from user.</p> <h3>user auth silo view username</h3>
<p>View the assigned authentication silo for user.</p> <h3>user keytrust</h3>
<p>Manage Key Credential Links for a user.</p>
<p>This can populate, describe or delete msDS-KeyCredentialLink attributes.</p> <h3>user keytrust add username public-key-or-certificate[options]</h3>
<p>Add a key-credential-link, which is a linked attribute that holds a public key in a binary field.</p>
<p>The second argument is a filename that should refer to a 2048 bit RSA key (or a certificate containing that key) in PEM or DER format. By default the encoding format will be detected automatically, but you can attempt to override this with <b>--encoding</b> option. Other types of public key are not supported, though the <b>--force</b> option can be used to add a non-2048 bit key.</p>
<p>--link-target=DN</p>
<p>link to this DN (default: the user's DN)</p>
<p>--encoding=ENCODING</p>
<p>Key format, either <b>pem</b>, <b>der</b>, or <b>auto</b>. The default is <b>auto</b>, which is likely to detect the correct format in all circumstances.</p>
<p>--force</p>
<p>proceed with operations that seems ill-fated</p> <h3>user keytrust delete username [options]</h3>
<p>Delete a key-credential-link.</p>
<p>The link to be deleted can be selected in a number of ways. <b>--all</b> will delete all key credential links for the user (often there will only be one). The <b>--link-target</b> option selects a key credential link based on the DN targeted by the link. The <b>--fingerprint</b> option selects a link to delete based on the key fingerprint. This is the SHA256 of the DER-encoded key material, expressed as hex-pairs separated by colons. See <b>user keytrust view</b> to get a list of links and their fingerprints.</p>
<p>If more than one of <b>--link-target</b>, <b>--fingerprint</b>, and <b>--all</b> are used, links matched by any of them will be deleted.</p>
<p>The <b>--dry-run</b> option will prevent links from being deleted, and instead indicate what would happen if it was omitted.</p>
<p>--link-target=DN</p>
<p>Delete this key credential link (a DN)</p>
<p>--fingerprint=HH:HH:..</p>
<p>Delete the key credential link with this key fingerprint</p>
<p>--all</p>
<p>Delete all key credential links</p>
<p>-n, --dry-run</p>
<p>Do nothing but print what would happen</p> <h3>user keytrust view username [options]</h3>
<p>View a user's key credential links. This can be used to find a link's fingerprint and target DN for . The <b>--verbose</b> includes more, probably useless, information.</p>
<p>-h, --help</p>
<p>show this help message and exit</p>
<p>-v, --verbose</p>
<p>Be verbose</p> <h3>user generate-csr username</h3>
<p>	subject_name 	private_key_filename 	output_filename [options]&quot;</p>
<p>Generate a PEMâ��encoded Certificate Signing Request for a user.</p>
<p>--private-key-encoding</p>
<p>Specify which encoding the private key uses. Default is 'auto'.</p>
<p>--private-key-pass</p>
<p>Provide a password to decrypt the private key.</p> <h3>vampire [options] <i>domain</i></h3>
<p>Join and synchronise a remote AD domain to the local server. Please note that samba-tool vampire is deprecated, please use samba-tool domain join instead.</p> <h3>visualize [options] <i>subcommand</i></h3>
<p>Produce graphical representations of Samba network state. To work out what is happening in a replication graph, it is sometimes helpful to use visualisations.</p>
<p>There are two subcommands, two graphical modes, and (roughly) two modes of operation with respect to the location of authority.</p> <h3>MODES OF OPERATION</h3>
<p>samba-tool visualize ntdsconn</p>
<p>Looks at NTDS connections.</p>
<p>samba-tool visualize reps</p>
<p>Looks at repsTo and repsFrom objects.</p>
<p>samba-tool visualize uptodateness</p>
<p>Looks at replication lag as shown by the uptodateness vectors.</p> <h3>GRAPHICAL MODES</h3>
<p>--distance</p>
<p>Distances between DCs are shown in a matrix in the terminal.</p>
<p>--dot</p>
<p>Generate Graphviz dot output (for ntdsconn and reps modes). When viewed using dot or xdot, this shows the network as a graph with DCs as vertices and connections edges. Certain types of degenerate edges are shown in different colours or line-styles.</p>
<p>--xdot</p>
<p>Generate Graphviz dot output as with [--dot] and attempt to view it immediately using /usr/bin/xdot.</p>
<p>-r</p>
<p>Normally, samba-tool talks to one database; with the [-r] option attempts are made to contact all the DCs known to the first database. This is necessary for samba-tool visualize uptodateness and for samba-tool visualize reps because the repsFrom/To objects are not replicated, and it can reveal replication issues in other modes.</p> <h3>help</h3>
<p>Gives usage information.</p> <h2>VERSION</h2>
<p>This man page is complete for version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
