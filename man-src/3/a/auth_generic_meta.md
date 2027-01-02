---
title: "auth_generic_meta(3)"
name: "auth_generic_meta"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auth_generic_meta/"
description: "auth_generic_meta, auth_generic – Generic authentication request"
---

<p>auth_generic_meta, auth_generic – Generic authentication request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courierauth.h&gt;
int rc=auth_generic_meta(struct auth_meta *meta, const char *service, const char *authtype, const char *authdata, int (*callback_func) (struct authinfo *, void *), void *callback_arg);
int rc=auth_generic(const char *service, const char *authtype, const char *authdata, int (*callback_func) (struct authinfo *, void *), void *callback_arg);</code></pre><h2>DESCRIPTION</h2>
<p><b>auth_generic_meta</b> processes a generic authentication request. You do not want to use this function by itself. You really want to use <b></b><b>auth_login_meta</b>(3)[1]. <i>service</i> specifies which so-called &quot;service&quot; is being authenticated; like “imap” or “pop3”. <i>service</i> may or may not be used by the Courier authentication library's configured back-end module.</p>
<p><b>authtype</b> specifies the format of the authentication request. Three authentication formats are defined in courierauth.h:</p>
<p>AUTHTYPE_LOGIN</p>
<p><i>authdata</i> contains the following string: “<i>userid</i>\n<i>password</i>\n”. That is, the userid being authenticated, an ASCII newline character, the password, and a second newline character.</p>
<p>AUTHTYPE_CRAMMD5 or AUTHTYPE_CRAMSHA1</p>
<p>This format is used with CRAM-MD5 or CRAM-SHA1. <i>authdata</i> contains the following string: “<i>challenge</i>\n<i>response</i>\n”. <i>challenge</i> is the base64-encoded challenge, which is followed by an ASCII newline character. <i>response</i> is a base64-encoded string that's followed by a second newline character. The base64-encoded string consists of the responding userid, a space character, then the response to the challenge expressed as hexadecimal digits.</p>
<p>A NULL <i>meta</i> is equivalent to using the default auth_meta returned by <b></b><b>auth_meta_init_default</b>(3)[2].</p>
<p><b>auth_generic_meta</b>() should not be used by itself, but only together with <b></b><b>auth_sasl_ex</b>(3)[3].</p>
<p><b>auth_generic</b>() is deprecated and should not be used in new code.</p> <h2>RETURNS</h2>
<p><b>callback_func</b> will be invoked if <b>auth_generic_meta</b> succeeds, and <b>callback_func</b>'s return value becomes the return value from <b>auth_generic_meta</b> (which should be 0, by convention). <b>callback_func</b> will not be invoked if an error occurs, which is reported by a non-zero return value from <b>auth_generic_meta</b>. By convention, a positive return value indicates an internal, temporary failure, such as the authentication daemon process not running; a negative return value indicates that this request was processed, but it failed.</p>
<p>The second argument to <b>callback_func</b> will be <b>callback_arg</b>, which is not interpreted by this function in any way. The first argument will be a pointer to the following structure:</p>
 <pre>struct authinfo {
	const char *sysusername;
	const uid_t *sysuserid;
	gid_t sysgroupid;
	const char *homedir;
	const char *address;
	const char *fullname;
	const char *maildir;
	const char *quota;
	const char *passwd;
	const char *clearpasswd;
	const char *options;
	} ;</pre> <p>Description of the above fields:</p>
<p>address</p>
<p>The authenticated login ID.</p>
<p>sysusername</p>
<p>The authenticated account's userid and groupid can be looked up in the password file using address. If this field is NULL, obtain the userid and the groupid from sysuserid and sysgroupid.</p>
<p>sysuserid</p>
<p>sysuserid may be NULL if sysusername is initialized, otherwise it's a pointer to the account's numeric userid.</p>
<p>sysgroupid</p>
<p>Account's numeric groupid. sysgroupid is only used when sysusername is NULL.</p>
<p>fullname</p>
<p>This is the account's full name. This field is optional, it may be NULL.</p>
<p>homedir</p>
<p>The account's home directory. This field cannot be NULL.</p>
<p>maildir</p>
<p>The pathname to the account's mailbox. This field is optional, it can be NULL in which case the default location is assumed.</p>
<p>quota</p>
<p>Optional maildir quota on the account's mailbox (and NULL if no quota is set).</p>
<p>passwd</p>
<p>The account's encrypted password, if available. If the account has a cleartext password defined, this field can be set to NULL. The encrypted password can take several formats:</p>
<p>•A traditional triple-DES crypted password, or a MD5+salt-hashed password, as used in Linux.</p>

<p>•“{MD5}” followed by a base64-encoded MD5 hash of the password.</p>

<p>•“{SHA}” followed by a base64-encoded SHA1 hash of the password.</p> <p>clearpasswd</p>
<p>The account's cleartext password, if available. If the account has an encrypted password defined, this field can be set to NULL.</p>
<p>options</p>
<p>A comma-separated list of miscellaneous account options. See below for more information.</p> <h3>Account options</h3>
<p>Depending on the configuration of the Courier authentication library, accounts may have individual options associated with them. If the authentication library configuration does not implement account options, the option string will be a NULL value. Otherwise it will be a comma-separated list of “<i>option</i>=<i>value</i>” settings.</p>

<p><br/>
<b>Note</b>
</p><p>The application is responsible for actually implementing the options. For example, sn authentication request for service “imap”, for example, will succeed provided that the userid and the password are valid, even if “disableimap=1” is set. The application's <b>callback_func</b> should check for this condition, and return a negative return code.</p>
 
<p><br/>
<b>Note</b>
</p><p>The following list of account options is a combined list of implemented options supported by Courier, Courier-IMAP, and SqWebMail packages. Some of the following information is obviously not applicable for a particular package. The inapplicable bits should be obvious.</p>
 <p>The following options are recognized by the various Courier packages:</p>
<p>disableimap=<i>n</i></p>
<p>If &quot;n&quot; is 1, IMAP access to this account should be disabled.</p>
<p>disablepop3=<i>n</i></p>
<p>If &quot;n&quot; is 1, POP3 access to this account should be disabled.</p>
<p>disableinsecureimap=<i>n</i></p>
<p>If &quot;n&quot; is 1, unencrypted IMAP access to this account should be disabled.</p>
<p>disableinsecurepop3=<i>n</i></p>
<p>If &quot;n&quot; is 1, unencrypted POP3 access to this account should be disabled.</p>
<p>disablewebmail=<i>n</i></p>
<p>If &quot;n&quot; is 1, webmail access to this account should be disabled.</p>
<p>disableshared=<i>n</i></p>
<p>If &quot;n&quot; is 1, this account should not have access to shared folders or be able to share its own folders with other people.</p>
<p>group=<i>name</i></p>
<p>This option is used by Courier-IMAP in calculating access control lists. This option places the account as a member of access group <i>name</i>. Instead of granting access rights on individual mail folders to individual accounts, the access rights can be granted to an access group “name”, and all members of this group get the specified access rights.</p><p>The access group name “administrators” is a reserved group. All accounts in the administrators group automatically receive all rights to all accessible folders.</p>

<p><br/>
<b>Note</b>
<br/>
This option may be specified multiple times to specify that the account belongs to multiple account groups.</p> <p>sharedgroup=<i>name</i></p>
<p>Another option used by Courier-IMAP. Append &quot;name&quot; to the name of the top level virtual shared folder index file. This setting restricts which virtual shared folders this account could possibly access (and that's on top of whatever else the access control lists say). See the virtual shared folder documentation for more information.</p><p>For technical reasons, group names may not include comma, tab, &quot;/&quot; or &quot;|&quot; characters.</p> <h2>SEE ALSO</h2>
<p><b></b><b>authlib</b>(3)[4], <b></b><b>auth_meta</b>(3)[2], <b></b><b>auth_login_meta</b>(3)[1], <b></b><b>auth_getuserinfo_meta</b>(3)[5], <b></b><b>auth_enumerate</b>(3)[6], <b></b><b>auth_passwd</b>(3)[7], <b></b><b>auth_getoption</b>(3)[8].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>auth_login_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_login.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>auth_meta_init_default</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_meta.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>auth_sasl_ex</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_sasl.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>authlib</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/authlib.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b>auth_getuserinfo_meta</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_getuserinfo.html</p>
<dl> 
<dt> 6.</dt> 
<dd><b>auth_enumerate</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_enumerate.html</p>
<dl> 
<dt> 7.</dt> 
<dd><b>auth_passwd</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_passwd.html</p>
<dl> 
<dt> 8.</dt> 
<dd><b>auth_getoption</b>(3)</dd>
</dl>
<p>https://www.courier-mta.org/authlib/auth_getoption.html</p>
