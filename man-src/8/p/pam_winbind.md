---
title: "pam_winbind(8)"
name: "pam_winbind"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_winbind/"
description: "pam_winbind – PAM module for Winbind"
---

<p>pam_winbind – PAM module for Winbind</p> <h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>pam_winbind is a PAM module that can authenticate users against the local domain by talking to the Winbind daemon.</p> <h2>SYNOPSIS</h2>
<p>Edit the PAM system config /etc/pam.d/service and modify it as the following example shows:</p><pre><code>			    ...
			    auth      required        pam_env.so
			    auth      sufficient      pam_unix2.so
			+++ auth      required        pam_winbind.so  use_first_pass
			    account   requisite       pam_unix2.so
			+++ account   required        pam_winbind.so  use_first_pass
			+++ password  sufficient      pam_winbind.so
			    password  requisite       pam_pwcheck.so  cracklib
			    password  required        pam_unix2.so    use_authtok
			    session   required        pam_unix2.so
			+++ session   required        pam_winbind.so
			    ...</code></pre><p>Make sure that pam_winbind is one of the first modules in the session part. It may retrieve kerberos tickets which are needed by other modules.</p><h2>OPTIONS</h2>
<p>pam_winbind supports several options which can either be set in the PAM configuration files or in the pam_winbind configuration file situated at /etc/security/pam_winbind.conf. Options from the PAM configuration file take precedence to those from the configuration file. See <b><a href="/docs/linux/man/5-pam_winbind-conf/">pam_winbind.conf</a></b>(5) for further details.</p>
<p>debug</p>
<p>Gives debugging output to syslog.</p>
<p>debug_state</p>
<p>Gives detailed PAM state debugging output to syslog.</p>
<p>require_membership_of=[SID or NAME]</p>
<p>If this option is set, pam_winbind will only succeed if the user is a member of the given SID or NAME. A SID can be either a group-SID, an alias-SID or even an user-SID. It is also possible to give a NAME instead of the SID. That name must have the form: <i>MYDOMAIN\mygroup</i> or <i>MYDOMAIN\myuser</i> (where '\' character corresponds to the value of <i>winbind separator</i> parameter). It is also possible to use a UPN in the form <i>user@REALM</i> or <i>group@REALM</i>. pam_winbind will, in that case, lookup the SID internally. Note that NAME may not contain any spaces. It is thus recommended to only use SIDs. You can verify the list of SIDs a user is a member of with wbinfo --user-sids=SID.</p><p>This option must only be specified on a auth module declaration, as it only operates in conjunction with password authentication.</p> <p>use_first_pass</p>
<p>By default, pam_winbind tries to get the authentication token from a previous module. If no token is available it asks the user for the old password. With this option, pam_winbind aborts with an error if no authentication token from a previous module is available.</p>
<p>try_first_pass</p>
<p>Same as the use_first_pass option (previous item), except that if the primary password is not valid, PAM will prompt for a password.</p>
<p>use_authtok</p>
<p>Set the new password to the one provided by the previously stacked password module. If this option is not set pam_winbind will ask the user for the new password.</p>
<p>try_authtok</p>
<p>Same as the use_authtok option (previous item), except that if the new password is not valid, PAM will prompt for a password.</p>
<p>krb5_auth</p>
<p>pam_winbind can authenticate using Kerberos when winbindd is talking to an Active Directory domain controller. Kerberos authentication must be enabled with this parameter. When Kerberos authentication can not succeed (e.g. due to clock skew), winbindd will fallback to samlogon authentication over MSRPC. When this parameter is used in conjunction with <i>winbind refresh tickets</i>, winbind will keep your Ticket Granting Ticket (TGT) up-to-date by refreshing it whenever necessary.</p>
<p>krb5_ccache_type=[type]</p>
<p>When pam_winbind is configured to try kerberos authentication by enabling the <i>krb5_auth</i> option, it can store the retrieved Ticket Granting Ticket (TGT) in a credential cache. The type of credential cache can be controlled with this option. The supported values are: <i>KCM</i> or <i>KEYRING</i> (when supported by the system's Kerberos library and operating system), <i>FILE</i> and <i>DIR</i> (when the DIR type is supported by the system's Kerberos library). In case of FILE a credential cache in the form of /tmp/krb5cc_UID will be created - in case of DIR you NEED to specify a directory which must exist, the UID directory will be created in the specified directory. In all cases UID is replaced with the numeric user id. Check the details of the Kerberos implementation.</p><p>When using the KEYRING type, the supported mechanism is “KEYRING:persistent:UID”, which uses the Linux kernel keyring to store credentials on a per-UID basis. KEYRING has limitations. For example, it is secure kernel memory, so bulk storage of credentials is not possible.</p>
<p>When using the KCM type, the supported mechanism is “KCM:UID”, which uses a Kerberos credential manager to store credentials on a per-UID basis similar to KEYRING. This is the recommended choice on latest Linux distributions that offer a Kerberos Credential Manager. If not, we suggest to use KEYRING, as those are the most secure and predictable method.</p>
<p>It is also possible to define custom filepaths and use the &quot;%u&quot; pattern in order to substitute the numeric user id. Examples:</p>
<p>krb5_ccache_type = DIR:/run/user/%u/krb5cc</p>
<p>This will create a credential cache file in the specified directory.</p>
<p>krb5_ccache_type = FILE:/tmp/krb5cc_%u</p>
<p>This will create a credential cache file.</p>
<p>Leave empty to just do kerberos authentication without having a ticket cache after the logon has succeeded. This setting is empty by default.</p> <p>cached_login</p>
<p>Winbind allows one to logon using cached credentials when <i>winbind offline logon</i> is enabled. To use this feature from the PAM module this option must be set.</p>
<p>silent</p>
<p>Do not emit any messages.</p>
<p>mkhomedir</p>
<p>Create homedirectory for a user on-the-fly, option is valid in PAM session block.</p>
<p>warn_pwd_expire</p>
<p>Defines number of days before pam_winbind starts to warn about passwords that are going to expire. Defaults to 14 days.</p> <h2>PAM DATA EXPORTS</h2>
<p>This section describes the data exported in the PAM stack which could be used in other PAM modules.</p>
<p>PAM_WINBIND_HOMEDIR</p>
<p>This is the Windows Home Directory set in the profile tab in the user settings on the Active Directory Server. This could be a local path or a directory on a share mapped to a drive.</p>
<p>PAM_WINBIND_LOGONSCRIPT</p>
<p>The path to the logon script which should be executed if a user logs in. This is normally a relative path to the script stored on the server.</p>
<p>PAM_WINBIND_LOGONSERVER</p>
<p>This exports the Active Directory server we are authenticating against. This can be used as a variable later.</p>
<p>PAM_WINBIND_PROFILEPATH</p>
<p>This is the profile path set in the profile tab in the user settings. Normally the home directory is synced with this directory on a share.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pam_winbind-conf/">pam_winbind.conf</a></b>(5), <b><a href="/docs/linux/man/1-wbinfo/">wbinfo</a></b>(1), <b><a href="/docs/linux/man/8-winbindd/">winbindd</a></b>(8), <b><a href="/docs/linux/man/5-smb-conf/">smb.conf</a></b>(5)</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of Samba.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>This manpage was written by Jelmer Vernooij and Guenther Deschner.</p>
