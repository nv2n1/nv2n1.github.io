---
title: "adcli(8)"
name: "adcli"
section: "8"
letter: "a"
url: "/docs/linux/man/8-adcli/"
description: "adcli – Tool for performing actions on an Active Directory domain"
---

<p>adcli – Tool for performing actions on an Active Directory domain</p> <h2>SYNOPSIS</h2>
<p>adcli info domain.example.com</p><p>adcli join domain.example.com</p><p>adcli update</p><p>adcli testjoin</p><p>adcli create-user [--domain=domain.example.com] user</p><p>adcli delete-user [--domain=domain.example.com] user</p><p>adcli passwd-user [--domain=domain.example.com] user</p><p>adcli create-group [--domain=domain.example.com] user</p><p>adcli delete-group [--domain=domain.example.com] user</p><p>adcli add-member [--domain=domain.example.com] group user or computer...</p><p>adcli remove-member [--domain=domain.example.com] group user...</p><p>adcli preset-computer [--domain=domain.example.com] computer...</p><p>adcli reset-computer [--domain=domain.example.com] computer</p><p>adcli delete-computer [--domain=domain.example.com] computer</p><p>adcli show-computer [--domain=domain.example.com] computer</p><p>adcli create-msa [--domain=domain.example.com]</p><h2>GENERAL OVERVIEW</h2>
<p><b>adcli</b> is a command line tool that can perform actions in an Active Directory domain. Among other things it can be used to join a computer to a domain.</p>
<p>See the various sub commands below. The following global options can be used:</p>
<p><b>-D, --domain=</b><b></b><i>domain</i></p>
<p>The domain to connect to. If a domain is not specified, then the domain part of the local computer's host name is used.</p>
<p><b>-R, --domain-realm=</b><b></b><i>REALM</i></p>
<p>Kerberos realm for the domain. If not specified, then the upper cased domain name is used.</p>
<p><b>-S, --domain-controller=</b><b></b><i>server</i></p>
<p>Connect to a specific domain controller. If not specified, then an appropriate domain controller is automatically discovered.</p>
<p><b>--use-ldaps</b></p>
<p>Connect to the domain controller with LDAPS. By default the LDAP port is used and SASL GSS-SPNEGO or GSSAPI is used for authentication and to establish encryption. This should satisfy all requirements set on the server side and LDAPS should only be used if the LDAP port is not accessible due to firewalls or other reasons.</p><p>Please note that the place where CA certificates can be found to validate the AD DC certificates must be configured in the OpenLDAP configuration file, e.g. /etc/ldap/ldap.conf. As an alternative it can be specified with the help of an environment variable, e.g.</p>
 <pre>$ LDAPTLS_CACERT=/path/to/ad_dc_ca_cert.pem adcli join --use-ldaps -D domain.example.com
...</pre> <p>Please see <b><a href="/docs/linux/man/5-ldap-conf/">ldap.conf</a></b>(5) for details.</p> <p><b>-C</b></p>
<p>Use the default Kerberos credential cache to authenticate with the domain.</p>
<p><b>--login-ccache</b><b></b><i>[=ccache_name]</i></p>
<p>Use the specified Kerberos credential cache to authenticate with the domain. If no credential cache is specified, the default Kerberos credential cache will be used. Credential caches of type FILE can be given with the path to the file. For other credential cache types, e.g. DIR, KEYRING or KCM, the type must be specified explicitly together with a suitable identifier.</p><p>Please note that since the <i>ccache_name</i> is optional the =(equal) sign is mandatory. If = is missing the parameter is treated as optionless extra argument. How this is handled depends on the specific sub-command.</p> <p><b>-U, --login-user=</b><b></b><i>User</i></p>
<p>Use the specified user account to authenticate with the domain. If not specified, then the name 'Administrator' will be used.</p>
<p><b>--no-password</b></p>
<p>Don't show prompts for or read a password from input.</p>
<p><b>-W, --prompt-password</b></p>
<p>Prompt for a password if necessary. This is the default.</p>
<p><b>--stdin-password</b></p>
<p>Read a password from stdin input instead of prompting for a password.</p>
<p><b>-v, --verbose</b></p>
<p>Run in verbose mode with debug output.</p> <h2>QUERYING DOMAIN INFORMATION</h2>
<p><b>adcli info</b> displays discovered information about an Active Directory domain or an Active Directory domain controller.</p>
 <pre>$ adcli info domain.example.com
...</pre>  <pre>$ adcli info --domain-controller=dc.domain.example.com
...</pre> <p><b>adcli info</b> will output as much information as it can about the domain. The information is designed to be both machine and human readable. The command will exit with a non-zero exit code if the domain does not exist or cannot be reached.</p>
<p>To show domain info for a specific domain controller use the <b>--domain-controller</b> option to specify which domain controller to query.</p>
<p>Use the <b>--verbose</b> option to show details of how the domain is discovered and queried. Many of the global options, in particular authentication options, are not usable with the <b>adcli info</b> command.</p> <h2>JOINING THE LOCAL MACHINE TO A DOMAIN</h2>
<p><b>adcli join</b> creates a computer account in the domain for the local machine, and sets up a keytab for the machine. It does not configure an authentication service (such as <b>sssd</b>).</p>
 <pre>$ adcli join domain.example.com
Password for Administrator:</pre> <p>In addition to the global options, you can specify the following options to control how this operation is done.</p>
<p><b>-N, --computer-name=</b><b></b><i>computer</i></p>
<p>The short non-dotted name of the computer account that will be created in the domain. If not specified, then the first portion of the <b>--host-fqdn</b> is used.</p>
<p><b>-O, --domain-ou=</b><b></b><i>OU=xxx</i></p>
<p>The full distinguished name of the OU in which to create the computer account. If not specified, then the computer account will be created in a default location.</p>
<p><b>-H, --host-fqdn=</b><b></b><i>host</i></p>
<p>Override the local machine's fully qualified domain name. If not specified, the local machine's hostname will be retrieved via <b>gethostname()</b>. If <b>gethostname()</b> only returns a short name <b>getaddrinfo()</b> with the AI_CANONNAME hint is called to expand the name to a fully qualified domain name.</p>
<p><b>-K, --host-keytab=</b><b></b><i>/path/to/keytab</i></p>
<p>Specify the path to the host keytab where host credentials will be written after a successful join operation. If not specified, the default location will be used, usually /etc/krb5.keytab.</p>
<p><b>--login-type=</b><b></b><i>{computer|user}</i></p>
<p>Specify the type of authentication that will be performed before creating the machine account in the domain. If set to 'computer', then the computer must already have a preset account in the domain. If not specified and none of the other <b>--login-xxx</b> arguments have been specified, then will try both 'computer' and 'user' authentication.</p>
<p><b>--os-name=</b><b></b><i>name</i></p>
<p>Set the operating system name on the computer account. The default depends on where adcli was built, but is usually something like 'linux-gnu'.</p>
<p><b>--os-service-pack=</b><b></b><i>pack</i></p>
<p>Set the operating system service pack on the computer account. Not set by default.</p>
<p><b>--os-version=</b><b></b><i>version</i></p>
<p>Set the operating system version on the computer account. Not set by default.</p>
<p><b>--description=</b><b></b><i>description</i></p>
<p>Set the description attribute on the computer account. Not set by default.</p>
<p><b>--service-name=</b><b></b><i>service</i></p>
<p>Additional service name for a Kerberos principal to be created on the computer account. This option may be specified multiple times.</p>
<p><b>--user-principal=</b><b></b><i>host/name@REALM</i></p>
<p>Set the userPrincipalName field of the computer account to this Kerberos principal. If you omit the value for this option, then a principal will be set in the form of host/host.example.com@REALM</p>
<p><b>--one-time-password</b></p>
<p>Specify a one time password for a preset computer account. This is equivalent to using <b>--login-type=computer</b> and providing a password as input.</p>
<p><b>--trusted-for-delegation=</b><b></b><i>yes|no|true|false</i></p>
<p>Set or unset the TRUSTED_FOR_DELEGATION flag in the userAccountControl attribute to allow or not allow that Kerberos tickets can be forwarded to the host.</p>
<p><b>--dont-expire-password=</b><b></b><i>yes|no|true|false</i></p>
<p>Set or unset the DONT_EXPIRE_PASSWORD flag in the userAccountControl attribute to indicate if the machine account password should expire or not. By default adcli will set this flag while joining the domain which corresponds to the default behavior of Windows clients.</p><p>Please note that if the password will expire (--dont-expire-password=false) a renewal mechanism has to be enabled on the client to not loose the connectivity to AD if the password expires.</p> <p><b>--add-service-principal=</b><b></b><i>service/hostname</i></p>
<p>Add a service principal name. In contrast to the <b>--service-name</b> the hostname part can be specified as well in case the service should be accessible with a different host name as well.</p>
<p><b>--setattr=</b><b></b><i>name=value</i></p>
<p>Add the LDAP attribute <b></b><i>name</i> with the given <b></b><i>value</i> to the new LDAP host object. This option can be used multiple times to add multiple different attributes. Multi-value attributes are currently not supported.</p><p>Please note that the account used to join the domain must have the required privileges to add the given attributes. Some attributes might have constraints with respect to syntax and allowed values which must be met as well. Attributes managed by other adcli options cannot be set with this option.</p> <p><b>--show-details</b></p>
<p>After a successful join print out information about join operation. This is output in a format that should be both human and machine readable.</p>
<p><b>--show-password</b></p>
<p>After a successful join print out the computer machine account password. This is output in a format that should be both human and machine readable.</p>
<p><b>--add-samba-data</b></p>
<p>After a successful join add the domain SID and the machine account password to the Samba specific databases by calling Samba's <b>net</b> utility.</p><p>Please note that Samba's <b>net</b> requires some settings in smb.conf to create the database entries correctly. Most important here is currently the <b>workgroup</b> option, see <b><a href="/docs/linux/man/5-smb-conf/">smb.conf</a></b>(5) for details.</p> <p><b>--samba-data-tool=</b><b></b><i>/path/to/net</i></p>
<p>If Samba's <b>net</b> cannot be found at /usr/bin/net, this option can be used to specific an alternative location with the help of an absolute path.</p>
<p><b>--ldap-passwd</b></p>
<p>Use LDAP add/mod operations to set the machine account password instead of Kerberos. This might help in some situations where Kerberos fails or is unreliable. But please note that 'Change password' or 'Reset password' permissions or similar might be needed to make the LDAP operation work. Additionally there will be no read-only domain controller (RODC) support as there is with Kerberos.</p>
<p>If supported on the AD side the <b>msDS-supportedEncryptionTypes</b> attribute will be set as well. Either the current value or the default list of AD's supported encryption types filtered by the permitted encryption types of the client's Kerberos configuration are written.</p> <h2>UPDATING THE MACHINE ACCOUNT PASSWORD AND OTHER ATTRIBUTES</h2>
<p><b>adcli update</b> updates the password of the computer account on the domain controller for the local machine, write the new keys to the keytab and removes older keys. It keeps the previous key on purpose because AD will need some time to replicate the new key to all DCs hence the previous key might still be used.</p>
 <pre>$ adcli update</pre> <p>If used with a credential cache, other attributes of the computer account can be changed as well if the principal has sufficient privileges.</p>
 <pre>$ kinit Administrator
$ adcli update --login-ccache=/tmp/krbcc_123</pre> <p>In addition to the global options, you can specify the following options to control how this operation is done.</p>
<p><b>-N, --computer-name=</b><b></b><i>computer</i></p>
<p>The short non-dotted name of the computer account that will be created in the domain. If not specified, it will be retrieved from the keytab entries.</p>
<p><b>-H, --host-fqdn=</b><b></b><i>host</i></p>
<p>The local machine's fully qualified domain name. If not specified, the local machine's hostname will be retrieved from the keytab entries.</p>
<p><b>-K, --host-keytab=</b><b></b><i>/path/to/keytab</i></p>
<p>Specify the path to the host keytab where current host credentials are stored and the new ones will be written to. If not specified, the default location will be used, usually /etc/krb5.keytab.</p>
<p><b>--os-name=</b><b></b><i>name</i></p>
<p>Set the operating system name on the computer account. Not set by default.</p>
<p><b>--os-service-pack=</b><b></b><i>pack</i></p>
<p>Set the operating system service pack on the computer account. Not set by default.</p>
<p><b>--os-version=</b><b></b><i>version</i></p>
<p>Set the operating system version on the computer account. Not set by default.</p>
<p><b>--description=</b><b></b><i>description</i></p>
<p>Set the description attribute on the computer account. Not set by default.</p>
<p><b>--service-name=</b><b></b><i>service</i></p>
<p>Additional service name for a Kerberos principal to be created on the computer account. This option may be specified multiple times.</p>
<p><b>--user-principal=</b><b></b><i>host/name@REALM</i></p>
<p>Set the userPrincipalName field of the computer account to this Kerberos principal.</p>
<p><b>--computer-password-lifetime=</b><b></b><i>lifetime</i></p>
<p>Only update the password of the computer account if it is older than the lifetime given in days. By default the password is updated if it is older than 30 days.</p>
<p><b>--trusted-for-delegation=</b><b></b><i>yes|no|true|false</i></p>
<p>Set or unset the TRUSTED_FOR_DELEGATION flag in the userAccountControl attribute to allow or not allow that Kerberos tickets can be forwarded to the host.</p>
<p><b>--dont-expire-password=</b><b></b><i>yes|no|true|false</i></p>
<p>Set or unset the DONT_EXPIRE_PASSWORD flag in the userAccountControl attribute to indicate if the machine account password should expire or not. By default adcli will set this flag while joining the domain which corresponds to the default behavior of Windows clients.</p><p>Please note that if the password will expire (--dont-expire-password=false) a renewal mechanism has to be enabled on the client to not loose the connectivity to AD if the password expires.</p> <p><b>--account-disable=</b><b></b><i>yes|no|true|false</i></p>
<p>Set or unset the ACCOUNTDISABLE flag in the userAccountControl attribute to disable or enable the computer account.</p>
<p><b>--add-service-principal=</b><b></b><i>service/hostname</i></p>
<p>Add a service principal name. In contrast to the <b>--service-name</b> the hostname part can be specified as well in case the service should be accessible with a different host name as well.</p>
<p><b>--remove-service-principal=</b><b></b><i>service/hostname</i></p>
<p>Remove a service principal name from the keytab and the AD host object.</p>
<p><b>--setattr=</b><b></b><i>name=value</i></p>
<p>Add the LDAP attribute <b></b><i>name</i> with the given <b></b><i>value</i> to the LDAP host object. This option can be used multiple times to add multiple different attributes. Multi-value attributes are currently not supported.</p><p>Please note that the account used to update the host object must have the required privileges to modify the given attributes. Some attributes might have constraints with respect to syntax and allowed values which must be met as well. Attributes managed by other adcli options cannot be set with this option.</p> <p><b>--delattr=</b><b></b><i>name</i></p>
<p>Remove the LDAP attribute <b></b><i>name</i> from the LDAP host object. This option can be used multiple times to remove multiple different attributes.</p><p>Please note that the account used to update the host object must have the required privileges to delete the given attributes. Attributes managed by other adcli options cannot be removed.</p> <p><b>--show-details</b></p>
<p>After a successful join print out information about join operation. This is output in a format that should be both human and machine readable.</p>
<p><b>--add-samba-data</b></p>
<p>After a successful join add the domain SID and the machine account password to the Samba specific databases by calling Samba's <b>net</b> utility.</p><p>Please note that Samba's <b>net</b> requires some settings in smb.conf to create the database entries correctly. Most important here is currently the <b>workgroup</b> option, see <b><a href="/docs/linux/man/5-smb-conf/">smb.conf</a></b>(5) for details.</p>
<p>Note that if the machine account password is not older than 30 days, you have to pass <b>--computer-password-lifetime=0</b> to force the update.</p> <p><b>--samba-data-tool=</b><b></b><i>/path/to/net</i></p>
<p>If Samba's <b>net</b> cannot be found at /usr/bin/net, this option can be used to specific an alternative location with the help of an absolute path.</p>
<p><b>--ldap-passwd</b></p>
<p>Use LDAP add/mod operations to set the machine account password instead of Kerberos. This might help in some situations where Kerberos fails or is unreliable. But please note that 'Change password' or 'Rest password' permissions or similar might be needed to make the LDAP operation work. Additionally there will be no read-only domain controller (RODC) support as there is with Kerberos.</p>
<p>If supported on the AD side the <b>msDS-supportedEncryptionTypes</b> attribute will be set as well. Either the current value or the default list of AD's supported encryption types filtered by the permitted encryption types of the client's Kerberos configuration are written.</p> <h2>TESTING IF THE MACHINE ACCOUNT PASSWORD IS VALID</h2>
<p><b>adcli testjoin</b> uses the current credentials in the keytab and tries to authenticate with the machine account to the AD domain. If this works the machine account password and the join are still valid. If it fails the machine account password or the whole machine account have to be refreshed with <b>adcli join</b> or <b>adcli update</b>.</p>
 <pre>$ adcli testjoin</pre> <p>Only the global options not related to authentication are available, additionally you can specify the following options to control how this operation is done.</p>
<p><b>-K, --host-keytab=</b><b></b><i>/path/to/keytab</i></p>
<p>Specify the path to the host keytab where current host credentials are stored and the new ones will be written to. If not specified, the default location will be used, usually /etc/krb5.keytab.</p> <h2>CREATING A USER</h2>
<p><b>adcli create-user</b> creates a new user account in the domain.</p>
 <pre>$ adcli create-user Fry --domain=domain.example.com \
	--display-name=&quot;Philip J. Fry&quot; --mail=fry@domain.example.com</pre> <p>In addition to the global options, you can specify the following options to control how the user is created.</p>
<p><b>--display-name=</b><b></b><i>&quot;Name&quot;</i></p>
<p>Set the displayName attribute of the new created user account.</p>
<p><b>-O, --domain-ou=</b><b></b><i>OU=xxx</i></p>
<p>The full distinguished name of the OU in which to create the user account. If not specified, then the computer account will be created in a default location.</p>
<p><b>--mail=</b><b></b><i>email@domain.com</i></p>
<p>Set the mail attribute of the new created user account. This attribute may be specified multiple times.</p>
<p><b>--unix-home=</b><b></b><i>/home/user</i></p>
<p>Set the unixHomeDirectory attribute of the new created user account, which should be an absolute path to the user's home directory.</p>
<p><b>--unix-gid=</b><b></b><i>111</i></p>
<p>Set the gidNumber attribute of the new created user account, which should be the user's numeric primary group id.</p>
<p><b>--unix-shell=</b><b></b><i>/bin/shell</i></p>
<p>Set the loginShell attribute of the new created user account, which should be a path to a valid shell.</p>
<p><b>--unix-uid=</b><b></b><i>111</i></p>
<p>Set the uidNumber attribute of the new created user account, which should be the user's numeric primary user id.</p>
<p><b>--nis-domain=</b><b></b><i>nis_domain</i></p>
<p>Set the msSFU30NisDomain attribute of the new created user account, which should be the user's NIS domain is the NIS/YP service of Active Directory's Services for Unix (SFU) are used. This is needed to let the 'UNIX attributes' tab of older Active Directory versions show the set UNIX specific attributes. If not specified adcli will try to determine the NIS domain automatically if needed.</p> <h2>DELETING A USER</h2>
<p><b>adcli delete-user</b> deletes a user account from the domain.</p>
 <pre>$ adcli delete-user Fry --domain=domain.example.com</pre> <p>The various global options can be used.</p> <h2>(RE)SETTING THE PASSWORD OF A USER WITH AN ADMINISTRATIVE ACCOUNT</h2>
<p><b>adcli passwd-user</b> sets or resets the password of user account. The administrative account used for this operation must have privileges to set a password.</p>
 <pre>$ adcli passwd-user Fry --domain=domain.example.com</pre> <p>The various global options can be used.</p> <h2>CREATING A GROUP</h2>
<p><b>adcli create-group</b> creates a new group in the domain.</p>
 <pre>$ adcli create-group Pilots --domain=domain.example.com \
	--description=&quot;Group for all pilots&quot;</pre> <p>In addition to the global options, you can specify the following options to control how the group is created.</p>
<p><b>--description=</b><b></b><i>&quot;text&quot;</i></p>
<p>Set the description attribute of the new created group.</p>
<p><b>-O, --domain-ou=</b><b></b><i>OU=xxx</i></p>
<p>The full distinguished name of the OU in which to create the group. If not specified, then the group will be created in a default location.</p> <h2>DELETING A GROUP</h2>
<p><b>adcli delete-group</b> deletes a group from the domain.</p>
 <pre>$ adcli delete-group Pilots --domain=domain.example.com</pre> <p>The various global options can be used.</p> <h2>ADDING A MEMBER TO A GROUP</h2>
<p><b>adcli add-member</b> adds one or more users to a group in the domain. The group is specified first, and then the various users or computers to be added. You must use dollar sign for computer account (computername$)</p>
 <pre>$ adcli add-member --domain=domain.example.com Pilots Leela Scruffy
$ adcli add-member --domain=domain.example.com servers srv-smb$</pre> <p>The various global options can be used.</p> <h2>REMOVING A MEMBER FROM A GROUP</h2>
<p><b>adcli remove-member</b> removes a user from a group in the domain. The group is specified first, and then the various users to be removed.</p>
 <pre>$ adcli remove-member --domain=domain.example.com Pilots Scruffy</pre> <p>The various global options can be used.</p> <h2>PRESET COMPUTER ACCOUNTS</h2>
<p><b>adcli preset-computer</b> pre-creates one or more computer accounts in the domain for machines to later use when joining the domain. By doing this machines can join using a one time password or automatically without a password.</p>
 <pre>$ adcli preset-computer --domain=domain.example.com \
	host1.example.com host2
Password for Administrator:</pre> <p>If the computer names specified contain dots, then they are treated as fully qualified host names, otherwise they are treated as short computer names. The computer accounts must not already exist.</p>
<p>In addition to the global options, you can specify the following options to control how this operation is done.</p>
<p><b>-O, --domain-ou=</b><b></b><i>OU=xxx</i></p>
<p>The full distinguished name of the OU in which to create the computer accounts. If not specified, then the computer account will be created in a default location.</p>
<p><b>--one-time-password</b></p>
<p>Specify a one time password to use when presetting the computer accounts. If not specified, then a default password will be used, which allows for later automatic joins.</p>
<p><b>--os-name=</b><b></b><i>name</i></p>
<p>Set the operating system name on the computer account. The default depends on where adcli was built, but is usually something like 'linux-gnu'.</p>
<p><b>--os-service-pack=</b><b></b><i>pack</i></p>
<p>Set the operating system service pack on the computer account. Not set by default.</p>
<p><b>--os-version=</b><b></b><i>version</i></p>
<p>Set the operating system version on the computer account. Not set by default.</p>
<p><b>--service-name=</b><b></b><i>service</i></p>
<p>Additional service name for a Kerberos principal to be created on the computer account. This option may be specified multiple times.</p>
<p><b>--user-principal</b></p>
<p>Set the userPrincipalName field of the computer account to this Kerberos principal in the form of host/host.example.com@REALM</p> <h2>RESET COMPUTER ACCOUNT</h2>
<p><b>adcli reset-computer</b> resets a computer account in the domain. If the appropriate machine is currently joined to the domain, then its membership will be broken. The account must already exist.</p>
 <pre>$ adcli reset-computer --domain=domain.example.com host2</pre> <p>If the computer names specified contain dots, then they are treated as fully qualified host names, otherwise they are treated as short computer names.</p>
<p>In addition to the global options, you can specify the following options to control how this operation is done.</p>
<p><b>--login-type=</b><b></b><i>{computer|user}</i></p>
<p>Specify the type of authentication that will be performed before creating the machine account in the domain. If set to 'computer', then the computer must already have a preset account in the domain. If not specified and none of the other <b>--login-xxx</b> arguments have been specified, then will try both 'computer' and 'user' authentication.</p> <h2>DELETE COMPUTER ACCOUNT</h2>
<p><b>adcli delete-computer</b> deletes a computer account in the domain. The account must already exist.</p>
 <pre>$ adcli delete-computer --domain=domain.example.com host2
Password for Administrator:</pre> <p>If the computer name contains a dot, then it is treated as fully qualified host name, otherwise it is treated as short computer name.</p>
<p>If no computer name is specified, then the host name of the computer adcli is running on is used, as returned by gethostname().</p>
<p>The various global options can be used.</p> <h2>SHOW COMPUTER ACCOUNT ATTRIBUTES</h2>
<p><b>adcli show-computer</b> show the computer account attributes stored in AD. The account must already exist.</p>
 <pre>$ adcli show-computer --domain=domain.example.com host2
Password for Administrator:</pre> <p>If the computer name contains a dot, then it is treated as fully qualified host name, otherwise it is treated as short computer name.</p>
<p>If no computer name is specified, then the host name of the computer adcli is running on is used, as returned by gethostname().</p>
<p>The various global options can be used.</p> <h2>CREATE A MANAGED SERVICE ACCOUNT</h2>
<p><b>adcli create-msa</b> creates a managed service account (MSA) in the given Active Directory domain. This is useful if a computer should not fully join the Active Directory domain but LDAP access is needed. A typical use case is that the computer is already joined an Active Directory domain and needs access to another Active Directory domain in the same or a trusted forest where the host credentials from the joined Active Directory domain are not valid, e.g. there is only a one-way trust.</p>
 <pre>$ adcli create-msa --domain=domain.example.com
Password for Administrator:</pre> <p>The managed service account, as maintained by adcli, cannot have additional service principals names (SPNs) associated with it. An SPN is defined within the context of a Kerberos service which is tied to a machine account in Active Directory. Since a machine can be joined to a single Active Directory domain, managed service account in a different Active Directory domain will not have the SPNs that otherwise are part of another Active Directory domain's machine.</p>
<p>Since it is expected that a client will most probably join to the Active Directory domain matching its DNS domain the managed service account will be needed for a different Active Directory domain and as a result the Active Directory domain name is a mandatory option. If called with no other options <b>adcli create-msa</b> will use the short hostname with an additional random suffix as computer name to avoid name collisions.</p>
<p>LDAP attribute sAMAccountName has a limit of 20 characters. However, machine account's NetBIOS name must be at most 16 characters long, including a trailing '$' sign. Since it is not expected that the managed service accounts created by adcli will be used on the NetBIOS level the remaining 4 characters can be used to add uniqueness. Managed service account names will have a suffix of 3 random characters from number and upper- and lowercase ASCII ranges appended to the chosen short host name, using '!' as a separator. For a host with the shortname 'myhost', a managed service account will have a common name (CN attribute) 'myhost!A2c' and a NetBIOS name (sAMAccountName attribute) will be 'myhost!A2c$'. A corresponding Kerberos principal in the Active Directory domain where the managed service account was created would be 'myhost!A2c$@DOMAIN.EXAMPLE.COM'.</p>
<p>A keytab for the managed service account is stored into a file specified with -K option. If it is not specified, the file is named after the default keytab file, with lowercase Active Directory domain of the managed service account as a suffix. On most systems it would be /etc/krb5.keytab with a suffix of 'domain.example.com', e.g. /etc/krb5.keytab.domain.example.com.</p>
<p><b>adcli create-msa</b> can be called multiple times to reset the password of the managed service account. To identify the right account with the random component in the name the corresponding principal is read from the keytab. If the keytab got deleted <b>adcli</b> will try to identify an existing managed service account with the help of the fully-qualified name, if this fails a new managed service account will be created.</p>
<p>The managed service account password can be updated with</p>
 <pre>$ adcli update --domain=domain.example.com --host-keytab=/etc/krb5.keytab.domain.example.com</pre> <p>and the managed service account can be deleted with</p>
 <pre>$ adcli delete-computer --domain=domain.example.com 'myhost!A2c'</pre> <p>In addition to the global options, you can specify the following options to control how this operation is done.</p>
<p><b>-N, --computer-name=</b><b></b><i>computer</i></p>
<p>The short non-dotted name of the managed service account that will be created in the Active Directory domain. The long option name <b>--computer-name</b> is kept to underline the similarity with the same option of the other sub-commands. If not specified, then the first portion of the <b>--host-fqdn</b> or its default is used with a random suffix.</p>
<p><b>-O, --domain-ou=</b><b></b><i>OU=xxx</i></p>
<p>The full distinguished name of the OU in which to create the managed service account. If not specified, then the managed service account will be created in a default location.</p>
<p><b>-H, --host-fqdn=</b><b></b><i>host</i></p>
<p>Override the local machine's fully qualified DNS domain name. If not specified, the local machine's hostname will be retrieved via <b>gethostname()</b>. If <b>gethostname()</b> only returns a short name <b>getaddrinfo()</b> with the AI_CANONNAME hint is called to expand the name to a fully qualified DNS domain name.</p>
<p><b>-K, --host-keytab=</b><b></b><i>/path/to/keytab</i></p>
<p>Specify the path to the host keytab where credentials of the managed service account will be written after a successful creation. If not specified, the default location will be used, usually /etc/krb5.keytab with the lower-cased Active Directory domain name added as a suffix e.g. /etc/krb5.keytab.domain.example.com.</p>
<p><b>--show-details</b></p>
<p>After a successful creation print out information about the created object. This is output in a format that should be both human and machine readable.</p>
<p><b>--show-password</b></p>
<p>After a successful creation print out the managed service account password. This is output in a format that should be both human and machine readable.</p> <h2>DELEGATED PERMISSIONS</h2>
<p>It is common practice in AD to not use an account from the Domain Administrators group to join a machine to a domain but use a dedicated account which only has permissions to join a machine to one or more OUs in the Active Directory tree. Giving the needed permissions to a single account or a group in Active Directory is called Delegation. A typical example on how to configured Delegation can be found in the Delegation section of the blog post <b>Who can add workstation to the domain</b>[1].</p>
<p>When using an account with delegated permissions with adcli basically the same applies as well. However some aspects are explained here in a bit more details to better illustrate different concepts of Active Directory and to make it more easy to debug permissions issues during the join. Please note that the following is not specific to adcli but applies to all applications which would like to modify certain properties or objects in Active Directory with an account with limited permissions.</p>
<p>First, as said in the blog post it is sufficient to have &quot;Create computer object&quot; permissions to join a computer to a domain. But this would only work as expected if the computer object does not exist in Active Directory before the join. Because only when a new object is created Active Directory does not apply additional permission checks on the attributes of the new computer object. This means the delegated user can add any kind of attribute with any value to a new computer object also long as they meet general constraints like e.g. that the attribute must be defined in the schema and is allowed in a objectclass of the object, the value must match the syntax defined in the schema or that the <b>sAMAccountName</b> must be unique in the domain.</p>
<p>If you want to use the account with delegated permission to remove computer objects in Active Directory (adcli delete-computer) you should of course make sure that the account has &quot;Delete computer object&quot; permissions.</p>
<p>If the computer object already exists the &quot;Create computer object&quot; permission does not apply anymore since now an existing object must be modified. Now permissions on the individual attributes are needed. e.g. &quot;Read and write Account Restrictions&quot; or &quot;Reset Password&quot;. For some attributes Active Directory has two types of permissions the plain &quot;Read and Write&quot; permissions and the &quot;Validated Write&quot; permissions. For the latter case there are two specific permissions relevant for adcli, namely</p>

<p>•Validated write to DNS host name</p>

<p>•Validated write to service principal name</p>
<p>Details about the validation of the values can be found in the &quot;Validated Writes&quot; section of [MS-ADTS], especially <b>dNSHostName</b>[2] and <b>servicePrincipalName</b>[3]. To cut it short for &quot;Validated write to DNS host name&quot; the domain part of the fully-qualified hostname must either match the domain name of the domain you want to join to or must be listed in the <b>msDS-AllowedDNSSuffixes</b> attribute. And for &quot;Validated write to service principal name&quot; the hostname part of the service principal name must match the name stored in <b>dNSHostName</b> or some other attributes which are not handled by adcli. This also means that <b>dNSHostName</b> cannot be empty or only contain a short name if the service principal name should contain a fully-qualified name.</p>
<p>To summarize, if you only have validated write permissions you should make sure the domain part of the hostname matches the domain you want to join or use the <b>--host-fqdn</b> with a matching name.</p>
<p>The plain read write permissions do not run additional validations but the attribute values must still be in agreement with the general constraints mentioned above. If the computer object already exists adcli might need the following permissions which are also needed by Windows clients to modify existing attributes:</p>

<p>•Reset Password</p>

<p>•Read and write Account Restrictions</p>

<p>•Read and (validated) write to DNS host name</p>

<p>•Read and (validated) write to service principal name</p>
<p>additionally adcli needs</p>

<p>•Read and write msDS-supportedEncryptionTypes</p>
<p>This is added for security reasons to avoid that Active Directory stores Kerberos keys with (potentially weaker) encryption types than the client supports since Active Directory is often configured to still support older (weaker) encryption types for compatibility reasons.</p>
<p>All other attributes are only set or modified on demand, i.e. adcli must be called with an option the would set or modify the given attribute. In the following the attributes adcli can modify together with the required permissions are listed:</p>

<p>•userPrincipalName</p>
<p>•Read/Write userPrincipal Name</p> 
<p>•msDS-supportedEncryptionTypes</p>
<p>•Read/Write msDS-SupportedEncryptionTypes</p> 
<p>•dNSHostName</p>
<p>•Read/Write dNSHostName</p>

<p>•Read and write DNS host name attributes</p>

<p>•Validated write to DNS host name</p> 
<p>•servicePrincipalName</p>
<p>•Read/Write servicePrincipalName</p>

<p>•Validated write to service principal name</p> 
<p>•operatingSystem</p>
<p>•Read/Write Operating System</p> 
<p>•operatingSystemVersion</p>
<p>•Read/Write Operating System Version</p> 
<p>•operatingSystemServicePack</p>
<p>•Read/Write operatingSystemServicePack</p> 
<p>•userAccountControl</p>
<p>•Read/Write userAccountControl</p> 
<p>•description</p>
<p>•Read/Write Description</p> <p>For the management of users and groups (adcli create-user, adcli delete-user, adcli create-group, adcli delete-group) the same applies only for different types of objects, i.e. users and groups. Since currently adcli only supports the creation and the removal of user and group objects it is sufficient to have the &quot;Create/Delete User objects&quot; and &quot;Create/Delete Group objects&quot; permissions.</p>
<p>If you want to manage group members as well (adcli add-member, adcli remove-member) &quot;Read/Write Members&quot; permissions are needed as well.</p>
<p>Depending on the version of Active Directory the &quot;Delegation of Control Wizard&quot; might offer some shortcuts for common task like e.g.</p>

<p>•Create, delete and manage user accounts</p>

<p>•Create, delete and manage groups</p>

<p>•Modify the membership of a group</p>
<p>The first 2 shortcuts will provided full access to user and group objects which, as explained above, is more than currently is needed. After using those shortcut it is a good idea to verify in the &quot;Security&quot; tab in the &quot;Properties&quot; of the related Active Directory container that the assigned permissions meet the expectations.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://bugs.freedesktop.org/enter_bug.cgi?product=realmd&amp;component=adcli</b></p> <h2>SEE ALSO</h2>
<p><b>realmd</b>(8), <b><a href="/docs/linux/man/8-net/">net</a></b>(8), <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8)</p>
<p>Further details available in the realmd online documentation at <b>http://www.freedesktop.org/software/realmd/</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Who can add workstation to the domain</dd>
</dl>
<p>https://docs.microsoft.com/en-us/archive/blogs/dubaisec/who-can-add-workstation-to-the-domain</p>
<dl> 
<dt> 2.</dt> 
<dd>dNSHostName</dd>
</dl>
<p>https://docs.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/5c578b15-d619-408d-ba17-380714b89fd1</p>
<dl> 
<dt> 3.</dt> 
<dd>servicePrincipalName</dd>
</dl>
<p>https://docs.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/28ca4eca-0e0b-4666-9175-a37ccb8edada</p>
