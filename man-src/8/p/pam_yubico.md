---
title: "pam_yubico(8)"
name: "pam_yubico"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_yubico/"
description: "pam_yubico – Module for YubiKey authentication"
---

<p>pam_yubico – Module for YubiKey authentication</p> <h2>SYNOPSIS</h2>
<pre><code>pam_yubico [...]</code></pre><h2>DESCRIPTION</h2>
<p>The module is for authentication of YubiKeys, either with online validation of OTP, or offline validation with HMAC-SHA1 challenge-response.</p> <h2>OPTIONS</h2>
<p><b>debug</b></p>
<p>Turns on debugging.</p>
<p><b>debug_file</b>=<i>file</i></p>
<p>File name to write debug to, the file must exist and be a regular file. Defaults to stdout.</p>
<p><b>mode=</b>[<i>client</i>|<i>challenge-response</i>]</p>
<p>Mode of operation, client for OTP validation and challenge-response for challenge-response validation. Defaults to client.</p>
<p><b>authfile</b>=<i>file</i></p>
<p>Location of the file that holds the mappings of YubiKey token IDs to user names. The format is username:first_public_id:second_public_id:... Default location of the file is $HOME/.yubico/authorized_yubikeys.</p>
<p><b>id</b>=<i>id</i></p>
<p>Your API client identity for the validation server.</p>
<p><b>key</b>=<i>key</i></p>
<p>Your client key in base64 format. The client key is also known as API key, and provides integrity in the communication between the client (you) and the validation server. If you want to get one for use with the default YubiCloud service, please go to: https://upgrade.yubico.com/getapikey/</p>
<p><b>alwaysok</b></p>
<p>Succeed with all authentication attempts (<b>dangerous</b>, presentation mode).</p>
<p><b>try_first_pass</b></p>
<p>Before prompting the user for their password, the module first tries the previous stacked module´s password in case that satisfies this module as well.</p>
<p><b>use_first_pass</b></p>
<p>Forces the module to use a previous stacked modules password and will never prompt the user - if no password is available or the password is not appropriate, the user will be denied access.</p>
<p><b>always_prompt</b></p>
<p>If set, don’t attempt to do a lookup to determine if the user has a YubiKey configured but instead prompt for one no matter what. This is useful in the case where ldap_bind_as_user is enabled but this module is being used to read the user’s password (in a YubiKey+OTP auth scenario).</p>
<p><b>nullok</b></p>
<p>Don’t fail when there are no tokens declared for the user in the authorization mapping files or in LDAP. This can be used to make YubiKey authentication optional unless the user has associated tokens.</p>
<p><b>ldap_starttls</b></p>
<p>If set, issue a STARTTLS command to the LDAP connection before attempting to bind to it. This is a common setup for servers that only listen on port 389 but still require TLS.</p>
<p><b>ldap_bind_as_user</b></p>
<p>Use the user logging in to bind to ldap. This will use the password provided by the user via PAM. If this is set, ldapdn and uid_attr must also be set. Enabling this will cause ldap_bind_user and ldap_bind_password to be ignored.</p>
<p><b>urllist</b>=<i>list</i></p>
<p>List of URL templates to be used. This is set by calling ykclient_set_url_bases. The list should be in the format: https://api1.example.com/wsapi/2.0/verify;https://api2.example.com/wsapi/2.0/verify</p>
<p><b>url</b>=<i>url</i></p>
<p>This option should not be used, please use the urllist option instead. Set the URL template to use, this is set by calling ykclient_set_url_template. The URL should be set in the format https://api.example.com/wsapi/2.0/verify?id=%d&amp;otp=%s</p>
<p><b>capath</b>=<i>path</i></p>
<p>The path where X509 certificates are stored. This is required if <i>https</i> or <i>ldaps</i> are used in <i>url</i> and <i>ldap_uri</i>, respectively.</p>
<p><b>cainfo</b>=<i>file</i></p>
<p>Option to allow for usage of a CA bundle instead of path.</p>
<p><b>proxy</b>=<i>proxy</i></p>
<p>The proxy to connect to the validation server. Valid schemes are http://, https://, socks4://, socks4a://, socks5:// or socks5h://. Socks5h asks the proxy to do the DNS resolving. If no scheme or port is specified HTTP proxy port 1080 will be used. Example: socks5h://user:pass@10.10.0.1:1080</p>
<p><b>verbose_otp</b></p>
<p>Show the One-Time Password when it is entered, i.e. to enable terminal echo of entered characters. You are advised to not use this, if you are using two factor authentication because that will display your password on the screen. This requires the service using the PAM module to display custom fields. This option can not be used with OpenSSH.</p>
<p><b>ldap_uri</b>=<i>uri</i></p>
<p>The LDAP server URI (e.g. ldap://localhost).</p>
<p><b>ldap_server</b>=<i>server</i></p>
<p>The LDAP server host (default LDAP port is used). <b>Deprecated. Use </b><b></b><i>ldap_uri</i><b> instead.</b></p>
<p><b>ldapdn</b>=<i>dn</i></p>
<p>The distinguished name (DN) where the users are stored (eg: ou=users,dc=domain,dc=com). If <i>ldap_filter</i> is used this is the base from which the subtree search will be performed.</p>
<p><b>ldap_clientcertfile</b>=<i>clientcertfile</i></p>
<p>The path to a client cert file to use when talking to the LDAP server. Note this requires <i>ldap_clientkeyfile</i> to be set as well.</p>
<p><b>ldap_clientkeyfile</b>=<i>clientkeyfile</i></p>
<p>The path to a key to be used with the client cert when talking to the LDAP server. Note this requires <i>ldap_clientcertfile</i> to be set as well.</p>
<p><b>user_attr</b>=<i>attr</i></p>
<p>The LDAP attribute used to store user names (eg:cn).</p>
<p><b>yubi_attr</b>=<i>attr</i></p>
<p>The LDAP attribute used to store the YubiKey ID.</p>
<p><b>yubi_attr_prefix</b>=<i>prefix</i></p>
<p>The prefix of the LDAP attribute’s value, in case of a generic attribute, used to store several types of IDs.</p>
<p><b>token_id_length</b>=<i>length</i></p>
<p>Length of ID prefixing the OTP (this is 12 if using the YubiCloud).</p>
<p><b>ldap_bind_user</b>=<i>user</i></p>
<p>The user to attempt a LDAP bind as.</p>
<p><b>ldap_bind_password</b>=<i>password</i></p>
<p>The password to use on LDAP bind.</p>
<p><b>ldap_filter</b>=<i>filter</i></p>
<p>A LDAP filter to use for attempting to find the correct object in LDAP. In this string %u will be replaced with the username.</p>
<p><b>ldap_cacertfile</b>=<i>cacertfile</i></p>
<p>CA certitificate file for the LDAP connection.</p>
<p><b>chalresp_path</b>=<i>path</i></p>
<p>Path of a system-wide directory where challenge-response files can be found for users. Default location is $HOME/.yubico/.</p>
<p><b>mysql_server</b>=<i>mysqlserver</i></p>
<p>Hostname/Adress of mysql server. Example 10.0.0.1</p>
<p><b>mysql_port</b>=<i>mysqlport</i></p>
<p>Network port of mysql server.</p>
<p><b>mysql_user</b>=<i>mysqluser</i></p>
<p>User for accessing to the database. Strongly recommended to use a specific user with read only access.</p>
<p><b>mysql_password</b>=<i>mysqlpassword</i></p>
<p>Mysql password associated to the user.</p>
<p><b>mysql_database</b>=<i>mysqldatabase</i></p>
<p>the name of the database. Example : otp</p> <h2>EXAMPLES</h2> <pre>auth sufficient pam_yubico.so id=16 debug</pre>  <pre>auth required pam_yubico.so mode=challenge-response</pre>  <pre>auth required pam_yubico.so id=16 ldap_uri=ldaps://ldap.example.com ldap_filter=(uid=%u) yubi_attr=yubiKeyId</pre> <h2>FILES</h2>
<p><b>$HOME/.yubico/authorized_yubikeys</b></p>
<p>If <b>authfile</b> is not set, this file is used for the mapping between YubiKey public ID and in <i>client</i> mode.</p>
<p><b>$HOME/.yubico/challenge</b>, <b>$HOME/.yubico/challenge-</b><b></b><i>serial_number</i></p>
<p>If <b>chalresp_path</b> is not set, these files are used to hold next challenge and expected response for the user in <i>challenge-response</i> mode. If <b>chalresp_path</b> is set the filename will be <i>username</i> instead of <i>challenge</i>.</p> <h2>BUGS</h2>
<p>Report yubico-pam bugs in the issue tracker: https://github.com/Yubico/yubico-pam/issues</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ykpamcfg/">ykpamcfg</a></b>(1), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p>
<p>The yubico-pam home page: https://developers.yubico.com/yubico-pam/</p>
<p>YubiKeys can be obtained from Yubico: http://www.yubico.com/</p>
