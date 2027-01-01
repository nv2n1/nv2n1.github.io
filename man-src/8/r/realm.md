---
title: "realm(8)"
name: "realm"
section: "8"
letter: "r"
url: "/docs/linux/man/8-realm/"
description: "realm – Manage enrollment in realms"
---

<p>realm – Manage enrollment in realms</p> <h2>SYNOPSIS</h2>
<p>realm discover [realm-name]</p><p>realm join [-U user] [realm-name]</p><p>realm leave [-U user] [realm-name]</p><p>realm list</p><p>realm permit [-ax] [-R realm] {user@domain...}</p><p>realm deny -a [-R realm]</p><h2>DESCRIPTION</h2>
<p><b>realm</b> is a command line tool that can be used to manage enrollment in kerberos realms, like Active Directory domains or IPA domains.</p>
<p>See the various sub commands below. The following global options can be used:</p>
<p><b>-i</b>, <b>--install=/path</b></p>
<p>Run in install mode. This makes realmd chroot into the directory specified by an absolute path and place files in appropriate locations for use during an installer. No packages will be installed or services will be started when running in this mode.</p>
<p><b>--unattended</b></p>
<p>Run in unattended mode without prompting for input.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Display verbose diagnostics while doing running commands.</p> <h2>DISCOVER</h2>
<p>Discover a realm and its capabilities.</p>
 <pre>$ realm discover</pre>  <pre>$ realm discover domain.example.com</pre> <p>After discovering a realm, its name, type and capabilities are displayed.</p>
<p>If no domain is specified, then the domain assigned through DHCP is used as a default.</p>
<p>The following options can be used:</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Show all discovered realms (in various configurations).</p>
<p><b>--client-software=xxx</b></p>
<p>Only discover realms for which we can use the given client software. Possible values include <i>sssd</i> or <i>winbind</i>.</p>
<p><b>-n</b>, <b>--name</b></p>
<p>Only show the names of the discovered realms.</p>
<p><b>--server-software=xxx</b></p>
<p>Only discover realms which run the given server software. Possible values include <i>active-directory</i> or <i>ipa</i>.</p>
<p><b>--membership-software=xxx</b></p>
<p>Only discover realms for which the given membership software can be used to subsequently perform enrollment. Possible values include <i>samba</i> or <i>adcli</i>.</p>
<p><b>--use-ldaps</b></p>
<p>See option description in the section called “JOIN”.</p> <h2>JOIN</h2>
<p>Configure the local machine for use with a realm.</p>
 <pre>$ realm join domain.example.com</pre>  <pre>$ realm join --user=admin --computer-ou=OU=Special domain.example.com</pre> <p>The realm is first discovered, as we would with the <b>discover</b> command. If no domain is specified, then the domain assigned through DHCP is used as a default.</p>
<p>After a successful join, the computer will be in a state where it is able to resolve remote user and group names from the realm. For kerberos realms, a computer account and host keytab is created.</p>
<p>Joining arbitrary kerberos realms is not supported. The realm must have a supported mechanism for joining from a client machine, such as Active Directory or IPA.</p>
<p>If the domain has been preconfigured, and unless --user is explicitly specified, an automatic join is attempted first.</p>
<p>Note that the --user, --no-password, and --one-time-password options are mutually exclusive. At most one of them can be specified.</p>
<p>It is generally possible to use kerberos credentials to perform a join operation. Use the <b>kinit</b> command to acquire credentials prior to starting the join. Do not specify the <b>--user</b> argument, the user will be selected automatically from the credential cache. The <b>realm</b> respects the KRB5_CCACHE environment variable, but uses the default kerberos credential cache if it's not present. Not all types of servers can be joined using kerberos credentials, some (like IPA) insist on prompting for a password.</p>
<p>The following options can be used:</p>
<p><b>--automatic-id-mapping=no</b></p>
<p>Do not perform UID/GID mapping for users and groups, but expect these identifiers to be present in the domain already.</p>
<p><b>--client-software=xxx</b></p>
<p>Only join realms for which we can use the given client software. Possible values include <i>sssd</i> or <i>winbind</i>. Not all values are supported for all realms. By default the client software is automatically selected.</p>
<p><b>--computer-ou=OU=xxx</b></p>
<p>The distinguished name of an organizational unit to create the computer account. The exact format of the distinguished name depends on the client software and membership software. You can usually omit the root DSE portion of distinguished name. This is an Active Directory specific option.</p>
<p><b>--membership-software=xxx</b></p>
<p>The software to use when joining to the realm. Possible values include <i>samba</i> or <i>adcli</i>. Not all values are supported for all realms. By default the membership software is automatically selected.</p>
<p><b>--computer-name=xxx</b></p>
<p>This option only applies to Active Directory realms. Specify this option to override the default name used when creating the computer account. The system's FQDN will still be saved in the dNSHostName attribute.</p><p>Specify the name as a string of 15 or fewer characters that is a valid NetBIOS computer name.</p> <p><b>--no-password</b></p>
<p>Perform the join automatically without a password.</p>
<p><b>--one-time-password=xxxx</b></p>
<p>Perform the join using a one time password specified on the command line. This is not possible with all types of realms.</p>
<p><b>--os-name=xxx</b></p>
<p>The name of the operation system of the client. When joining an AD domain the value is store in the matching AD attribute.</p>
<p><b>--os-version=xxx</b></p>
<p>The version of the operation system of the client. When joining an AD domain the value is store in the matching AD attribute.</p>
<p><b>--server-software=xxx</b></p>
<p>Only join realms for run the given server software. Possible values include <i>active-directory</i> or <i>ipa</i>.</p>
<p><b>-U</b>, <b>--user=xxx</b></p>
<p>The user name to be used to authenticate with when joining the machine to the realm. You will be prompted for a password.</p>
<p><b>--user-principal=</b><b></b><i>host/name@REALM</i></p>
<p>Set the <b>userPrincipalName</b> field of the computer account to this kerberos principal. If you omit the value for this option, then a principal will be set based on the defaults of the membership software.</p><p>AD makes a distinction between user and service principals. Only with user principals you can request a Kerberos Ticket-Granting-Ticket (TGT), i.e. only user principals can be used with the <b>kinit</b> command. By default the user principal and the canonical principal name of an AD computer account is shortname$@AD.DOMAIN, where shortname is the NetBIOS name which is limited to 15 characters.</p>
<p>If there are applications which are not aware of the AD default and are using a hard-coded default principal the <b>--user-principal</b> can be used to make AD aware of this principal. Please note that <b>userPrincipalName</b> is a single value LDAP attribute, i.e. only one alternative user principal besides the AD default user principal can be set.</p> <p><b>--use-ldaps</b></p>
<p>Use the ldaps port when connecting to AD where possible. In general this option is not needed because <b>realmd</b> itself only read public information from the Active Directory domain controller which is available anonymously. The supported membership software products will use encrypted connections protected with GSS-SPNEGO/GSSAPI which offers a comparable level of security than ldaps. This option is only needed if the standard LDAP port (389/tcp) is blocked by a firewall and only the LDAPS port (636/tcp) is available. Given that and to lower the initial effort to discover a remote domain <b>realmd</b> does not require a strict certificate check. If the validation of the LDAP server certificate fails <b>realmd</b> will continue to setup the encrypted connection to the LDAP server.</p><p>If this option is set to <i>yes</i> <b>realmd</b> will use the ldaps port when reading the rootDSE and call the <b>adcli</b> membership software with the option <b>--use-ldaps</b>. The Samba base membership currently offers only deprecated ways to enable ldaps. Support will be added in <b>realmd</b> when a new way is available.</p> <p><b>--do-not-touch-config</b></p>
<p>Run the join operation but do not touch the local configuration of the client except adding new Kerberos keys to the keytab. The purpose of this option is to synchronize the keytab entries with the ones stored in AD or recreate the computer object in AD without changing the local configuration which might contain changes which would get overwritten by a fully leave/join cycle.</p><p>If running <b>realm join</b> with this options does not help to fix issues it is recommended to call <b>realm leave</b> followed by <b>realm join</b> to enforce a fresh configuration with default settings. Since this might overwrite manual changes to the related configuration files it is recommend to save those change before running the commands.</p>
<p>This options is only available when joining AD domains.</p> <h2>LEAVE</h2>
<p>Deconfigure the local machine for use with a realm.</p>
 <pre>$ realm leave</pre>  <pre>$ realm leave domain.example.com</pre> <p>If no realm name is specified, then the first configured realm will be used.</p>
<p>The following options can be used:</p>
<p><b>--client-software=xxx</b></p>
<p>Only leave the realm which is using the given client software. Possible values include <i>sssd</i> or <i>winbind</i>.</p>
<p><b>--server-software=xxx</b></p>
<p>Only leave the realm which is using the given server software. Possible values include <i>active-directory</i> or <i>ipa</i>.</p>
<p><b>--remove</b></p>
<p>Remove or disable computer account from the directory while leaving the realm. This will usually prompt for a pasword.</p>
<p><b>-U</b>, <b>--user</b></p>
<p>The user name to be used to authenticate with when leaving the realm. You will be prompted for a password. Implies <b>--remove</b>.</p>
<p><b>--use-ldaps</b></p>
<p>See option description in the section called “JOIN”.</p> <h2>LIST</h2>
<p>List all the discovered and configured realms.</p>
 <pre>$ realm list</pre> <p>By default, realms that have been discovered, but not configured (using the <b>join</b> command), are not displayed. Also, by default, the list of realm details displayed is verbose. The options below can be used to change this default behavior</p>
<p>The following options can be used:</p>
<p><b>--all</b></p>
<p>Show all discovered realms (whether or not they have been configured).</p>
<p><b>--name-only</b></p>
<p>Display only realm names (as opposed to verbose output).</p> <h2>PERMIT</h2>
<p>Permit local login by users of the realm.</p>
 <pre>$ realm permit --all
$ realm permit user@example.com
$ realm permit DOMAIN\\User2
$ realm permit --withdraw user@example.com</pre> <p>The current login policy and format of the user names can be seen by using the <b>realm list</b> command.</p>
<p>The following options can be used:</p>
<p><b>--all, -a</b></p>
<p>Permit logins using realm accounts on the local machine according to the realm policy.This usually defaults to allowing any realm user to log in.</p>
<p><b>--groups, -g</b></p>
<p>Treat the specified names as groups rather than user login names. Permit login by users in the specified groups.</p>
<p><b>--realm, -R</b></p>
<p>Specify the of the realm to change login policy for.</p>
<p><b>--withdraw, -x</b></p>
<p>Remove a login from the list of realm accounts permitted to log into the machine.</p> <h2>DENY</h2>
<p>Deny local login by realm accounts.</p>
 <pre>$ realm deny --all</pre> <p>This command prevents realm accounts from logging into the local machine. Use <b>realm permit</b> to restrict logins to specific accounts.</p>
<p>The following options can be used:</p>
<p><b>--all, -a</b></p>
<p>This option should be specified</p>
<p><b>--realm, -R</b></p>
<p>Specify the name of the realm to deny users login to.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-realmd-conf/">realmd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p><b>Stef Walter</b> &lt;stef@thewalter.net&gt;</p>
<p>Maintainer</p>
