---
title: "pam_sss(8)"
name: "pam_sss"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_sss/"
description: "pam_sss – PAM module for SSSD"
---

<p>pam_sss – PAM module for SSSD</p> <h2>SYNOPSIS</h2>
<pre><code>pam_sss.so [quiet] [forward_pass] [use_first_pass] [use_authtok] [retry=N] [ignore_unknown_user] [ignore_authinfo_unavail] [domains=X] [allow_missing_name] [prompt_always] [try_cert_auth] [require_cert_auth] [allow_chauthtok_by_root]</code></pre><h2>DESCRIPTION</h2>
<p><b>pam_sss.so</b> is the PAM interface to the System Security Services daemon (SSSD). Errors and results are logged through <b><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</b> with the LOG_AUTHPRIV facility.</p> <h2>OPTIONS</h2>
<p><b>quiet</b></p>
<p>Suppress log messages for unknown users.</p>
<p><b>forward_pass</b></p>
<p>If <b>forward_pass</b> is set the entered password is put on the stack for other PAM modules to use.</p>
<p><b>use_first_pass</b></p>
<p>The argument use_first_pass forces the module to use a previous stacked modules password and will never prompt the user - if no password is available or the password is not appropriate, the user will be denied access.</p>
<p><b>use_authtok</b></p>
<p>When password changing enforce the module to set the new password to the one provided by a previously stacked password module.</p>
<p><b>retry=N</b></p>
<p>If specified the user is asked another N times for a password if authentication fails. Default is 0.</p><p>Please note that this option might not work as expected if the application calling PAM handles the user dialog on its own. A typical example is <b>sshd</b> with <b>PasswordAuthentication</b>.</p> <p><b>ignore_unknown_user</b></p>
<p>If this option is specified and the user does not exist, the PAM module will return PAM_IGNORE. This causes the PAM framework to ignore this module.</p>
<p><b>ignore_authinfo_unavail</b></p>
<p>Specifies that the PAM module should return PAM_IGNORE if it cannot contact the SSSD daemon. This causes the PAM framework to ignore this module.</p>
<p><b>domains</b></p>
<p>Allows the administrator to restrict the domains a particular PAM service is allowed to authenticate against. The format is a comma-separated list of SSSD domain names, as specified in the sssd.conf file.</p><p>NOTE: If this is used for a service not running as root user, e.g. a web-server, it must be used in conjunction with the “pam_trusted_users” and “pam_public_domains” options. Please see the <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) manual page for more information on these two PAM responder options.</p> <p><b>allow_missing_name</b></p>
<p>The main purpose of this option is to let SSSD determine the user name based on additional information, e.g. the certificate from a Smartcard.</p><p>The current use case are login managers which can monitor a Smartcard reader for card events. In case a Smartcard is inserted the login manager will call a PAM stack which includes a line like</p>
 <pre>auth sufficient pam_sss.so allow_missing_name
                        </pre> <p>In this case SSSD will try to determine the user name based on the content of the Smartcard, returns it to pam_sss which will finally put it on the PAM stack.</p> <p><b>prompt_always</b></p>
<p>Always prompt the user for credentials. With this option credentials requested by other PAM modules, typically a password, will be ignored and pam_sss will prompt for credentials again. Based on the pre-auth reply by SSSD pam_sss might prompt for a password, a Smartcard PIN or other credentials.</p>
<p><b>try_cert_auth</b></p>
<p>Try to use certificate based authentication, i.e. authentication with a Smartcard or similar devices. If a Smartcard is available and the service is allowed for Smartcard authentication the user will be prompted for a PIN and the certificate based authentication will continue</p><p>If no Smartcard is available or certificate based authentication is not allowed for the current service PAM_AUTHINFO_UNAVAIL is returned.</p> <p><b>require_cert_auth</b></p>
<p>Do certificate based authentication, i.e. authentication with a Smartcard or similar devices. If a Smartcard is not available the user will be prompted to insert one. SSSD will wait for a Smartcard until the timeout defined by p11_wait_for_card_timeout passed, please see <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5) for details.</p><p>If no Smartcard is available after the timeout or certificate based authentication is not allowed for the current service PAM_AUTHINFO_UNAVAIL is returned.</p> <p><b>allow_chauthtok_by_root</b></p>
<p>By default the chauthtok PAM action will short-circuit to returning PAM_SUCCESS when pam_sss.so is invoked by root user.</p><p>This option disables this behavior allowing to change auth tokens when running as root.</p> <h2>MODULE TYPES PROVIDED</h2>
<p>All module types (<b>account</b>, <b>auth</b>, <b>password</b> and <b>session</b>) are provided.</p>
<p>If SSSD's PAM responder is not running, e.g. if the PAM responder socket is not available, pam_sss will return PAM_USER_UNKNOWN when called as <b>account</b> module to avoid issues with users from other sources during access control.</p> <h2>RETURN VALUES</h2>
<p>PAM_SUCCESS</p>
<p>The PAM operation finished successfully.</p>
<p>PAM_USER_UNKNOWN</p>
<p>The user is not known to the authentication service or the SSSD's PAM responder is not running.</p>
<p>PAM_AUTH_ERR</p>
<p>Authentication failure. Also, could be returned when there is a problem with getting the certificate.</p>
<p>PAM_PERM_DENIED</p>
<p>Permission denied. The SSSD log files may contain additional information about the error.</p>
<p>PAM_IGNORE</p>
<p>See options <b>ignore_unknown_user</b> and <b>ignore_authinfo_unavail</b>.</p>
<p>PAM_AUTHTOK_ERR</p>
<p>Unable to obtain the new authentication token. Also, could be returned when the user authenticates with certificates and multiple certificates are available, but the installed version of GDM does not support selection from multiple certificates.</p>
<p>PAM_AUTHINFO_UNAVAIL</p>
<p>Unable to access the authentication information. This might be due to a network or hardware failure.</p>
<p>PAM_BUF_ERR</p>
<p>A memory error occurred. Also, could be returned when options use_first_pass or use_authtok were set, but no password was found from the previously stacked PAM module.</p>
<p>PAM_SYSTEM_ERR</p>
<p>A system error occurred. The SSSD log files may contain additional information about the error.</p>
<p>PAM_CRED_ERR</p>
<p>Unable to set the credentials of the user.</p>
<p>PAM_CRED_INSUFFICIENT</p>
<p>The application does not have sufficient credentials to authenticate the user. For example, missing PIN during smartcard authentication or missing factor during two-factor authentication.</p>
<p>PAM_SERVICE_ERR</p>
<p>Error in service module.</p>
<p>PAM_NEW_AUTHTOK_REQD</p>
<p>The user's authentication token has expired.</p>
<p>PAM_ACCT_EXPIRED</p>
<p>The user account has expired.</p>
<p>PAM_SESSION_ERR</p>
<p>Unable to fetch IPA Desktop Profile rules or user info.</p>
<p>PAM_CRED_UNAVAIL</p>
<p>Unable to retrieve Kerberos user credentials.</p>
<p>PAM_NO_MODULE_DATA</p>
<p>No authentication method was found by Kerberos. This might happen if the user has a Smartcard assigned but the pkint plugin is not available on the client.</p>
<p>PAM_CONV_ERR</p>
<p>Conversation failure.</p>
<p>PAM_AUTHTOK_LOCK_BUSY</p>
<p>No KDC suitable for password change is available.</p>
<p>PAM_ABORT</p>
<p>Unknown PAM call.</p>
<p>PAM_MODULE_UNKNOWN</p>
<p>Unsupported PAM task or command.</p>
<p>PAM_BAD_ITEM</p>
<p>The authentication module cannot handle Smartcard credentials.</p> <h2>FILES</h2>
<p>If a password reset by root fails, because the corresponding SSSD provider does not support password resets, an individual message can be displayed. This message can e.g. contain instructions about how to reset a password.</p>
<p>The message is read from the file pam_sss_pw_reset_message.LOC where LOC stands for a locale string returned by <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3). If there is no matching file the content of pam_sss_pw_reset_message.txt is displayed. Root must be the owner of the files and only root may have read and write permissions while all other users must have only read permissions.</p>
<p>These files are searched in the directory /etc/sssd/customize/DOMAIN_NAME/. If no matching file is present a generic message is displayed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
