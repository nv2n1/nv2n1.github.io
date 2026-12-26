---
title: "slapo-ppolicy(5)"
name: "slapo-ppolicy"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-ppolicy/"
description: "slapo-ppolicy – Password Policy overlay to slapd"
---

<p>slapo-ppolicy – Password Policy overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ppolicy</b> overlay is an implementation of the most recent IETF Password Policy proposal for LDAP. When instantiated, it intercepts, decodes and applies specific password policy controls to overall use of a backend database, changes to user password fields, etc.</p>
<p>The overlay provides a variety of password control mechanisms. They include password aging -- both minimum and maximum ages, password reuse and duplication control, account time-outs, mandatory password resets, acceptable password content, and even grace logins. Different groups of users may be associated with different password policies, and there is no limit to the number of password policies that may be created.</p>
<p>Note that some of the policies do not take effect when the operation is performed with the <b>rootdn</b> identity; all the operations, when performed with any other identity, may be subjected to constraints, like access control. This overlay requires a rootdn to be configured on the database.</p>
<p>During password update, an identity with <b>manage</b> access to the userPassword attribute is considered a password administrator where relevant to the IETF Password Policy proposal.</p>
<p>Note that the IETF Password Policy proposal for LDAP makes sense when considering a single-valued password attribute, while the userPassword attribute allows multiple values. This implementation enforces a single value for the userPassword attribute, despite its specification.</p>
<p>In addition to supporting the IETF Password Policy, this module supports the SunDS Account Usability control (1.3.6.1.4.1.42.2.27.9.5.8) on search requests and can send the Netscape Password validity controls when configured to do so.</p>
 <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> configuration options apply to the ppolicy overlay. They should appear after the <b>overlay</b> directive.</p>
<dl> 
<dt><b>ppolicy_default &lt;policyDN&gt;</b></dt> 
<dd>Specify the DN of the pwdPolicy object to use when no specific policy is set on a given user's entry. If there is no specific policy for an entry and no default is given, then no policies will be enforced.</dd> 
<dt><b>ppolicy_forward_updates</b></dt> 
<dd>Specify that policy state changes that result from Bind operations (such as recording failures, lockout, etc.) on a consumer should be forwarded to a provider instead of being written directly into the consumer's local database. This setting is only useful on a replication consumer, and also requires the <b>updateref</b> setting and <b>chain</b> overlay to be appropriately configured.</dd> 
<dt><b>ppolicy_hash_cleartext</b></dt> 
<dd>Specify that cleartext passwords present in Add and Modify requests should be hashed before being stored in the database. This violates the X.500/LDAP information model, but may be needed to compensate for LDAP clients that don't use the Password Modify extended operation to manage passwords. It is recommended that when this option is used that compare, search, and read access be denied to all directory users.</dd> 
<dt><b>ppolicy_use_lockout</b></dt> 
<dd>A client will always receive an LDAP <b>InvalidCredentials</b> response when Binding to a locked account. By default, when a Password Policy control was provided on the Bind request, a Password Policy response will be included with no special error code set. This option changes the Password Policy response to include the <b>AccountLocked</b> error code. Note that sending the <b>AccountLocked</b> error code provides useful information to an attacker; sites that are sensitive to security issues should not enable this option.</dd> 
<dt><b>ppolicy_send_netscape_controls</b></dt> 
<dd>If set, ppolicy will send the password policy expired (2.16.840.1.113730.3.4.4) and password policy expiring (2.16.840.1.113730.3.4.5) controls when appropriate. The controls are not sent for bind requests where the Password policy control has already been requested. Default is not to send the controls.</dd> 
<dt><b>ppolicy_check_module &lt;path&gt;</b></dt> 
<dd>Specify the path of a loadable module containing a <b>check_password()</b> function for additional password quality checks. The use of this module is described further below in the description of the <b>pwdPolicyChecker</b> objectclass. <p>Note: The user-defined loadable module must be in <b>slapd's</b> standard executable search PATH, or an absolute path must be provided.</p> <p>Note: Use of a <b>ppolicy_check_module</b> is a non-standard extension to the LDAP password policy proposal.</p>   </dd>
</dl> <h2>OBJECT CLASS</h2>
<p>The <b>ppolicy</b> overlay depends on the <b>pwdPolicy</b> object class. The definition of that class is as follows:</p>

<p>( 1.3.6.1.4.1.42.2.27.8.2.1
<br/> NAME 'pwdPolicy'
<br/> AUXILIARY
<br/> SUP top
<br/> MUST ( pwdAttribute )
<br/> MAY (
<br/> pwdMinAge $ pwdMaxAge $ pwdInHistory $
<br/> pwdCheckQuality $ pwdMinLength $ pwdMaxLength $
<br/> pwdExpireWarning $ pwdGraceAuthnLimit $
<br/> pwdGraceExpiry $ pwdLockout $ pwdLockoutDuration $
<br/> pwdMaxFailure $ pwdFailureCountInterval $
<br/> pwdMustChange $ pwdAllowUserChange $
<br/> pwdSafeModify $ pwdMaxRecordedFailure $
<br/> pwdMinDelay $ pwdMaxDelay $ pwdMaxIdle ) )</p>
<p>The <b>pwdPolicy</b> class is not structural, and so entries using it require another, structural, object class. The <b>namedPolicy</b> object class is a good choice. <b>namedPolicy</b> requires a <b>cn</b> attribute, suitable as the policy entry's rDN.</p>
<p>This implementation also provides an additional <b>pwdPolicyChecker</b> objectclass, used for password quality checking (see below).</p>

<p>( 1.3.6.1.4.1.4754.2.99.1
<br/> NAME 'pwdPolicyChecker'
<br/> AUXILIARY
<br/> SUP top
<br/> MAY ( pwdCheckModule $ pwdCheckModuleArg $ pwdUseCheckModule ) )</p>
<p>Every account that should be subject to password policy control should have a <b>pwdPolicySubentry</b> attribute containing the DN of a valid <b>pwdPolicy</b> entry, or they can simply use the configured default. In this way different users may be managed according to different policies.</p>
 <h2>OBJECT CLASS ATTRIBUTES</h2>
<p>Each one of the sections below details the meaning and use of a particular attribute of this <b>pwdPolicy</b> object class.</p>
<p><b>pwdAttribute</b></p>
<p>This attribute contains the name of the attribute to which the password policy is applied. For example, the password policy may be applied to the <b>userPassword</b> attribute.</p>
<p>Note: in this implementation, the only value accepted for <b>pwdAttribute</b> is <i> userPassword </i>.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.1
<br/> NAME 'pwdAttribute'
<br/> EQUALITY objectIdentifierMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.38 )</p>
<p><b>pwdMinAge</b></p>
<p>This attribute contains the number of seconds that must elapse between modifications allowed to the password. If this attribute is not present, zero seconds is assumed (i.e. the password may be modified whenever and however often is desired).</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.2
<br/> NAME 'pwdMinAge'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdMaxAge</b></p>
<p>This attribute contains the number of seconds after which a modified password will expire. If this attribute is not present, or if its value is zero (0), then passwords will not expire.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.3
<br/> NAME 'pwdMaxAge'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdInHistory</b></p>
<p>This attribute is used to specify the maximum number of used passwords that will be stored in the <b>pwdHistory</b> attribute. If the <b>pwdInHistory</b> attribute is not present, or if its value is zero (0), used passwords will not be stored in <b>pwdHistory</b> and thus any previously-used password may be reused. No history checking occurs if the password is being modified by the <b>rootdn</b>, although the password is saved in the history.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.4
<br/> NAME 'pwdInHistory'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdCheckQuality</b></p>
<p>This attribute indicates if and how password syntax will be checked while a password is being modified or added. If this attribute is not present, or its value is zero (0), no syntax checking will be done. If its value is one (1), the server will check the syntax, and if the server is unable to check the syntax, whether due to a client-side hashed password or some other reason, it will be accepted. If its value is two (2), the server will check the syntax, and if the server is unable to check the syntax it will return an error refusing the password.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.5
<br/> NAME 'pwdCheckQuality'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdMinLength</b></p>
<p>When syntax checking is enabled (see also the <b>pwdCheckQuality</b> attribute), this attribute contains the minimum length in bytes that will be accepted in a password. If this attribute is not present, minimum password length is not enforced. If the server is unable to check the length of the password, whether due to a client-side hashed password or some other reason, the server will, depending on the value of <b>pwdCheckQuality</b>, either accept the password without checking it (if <b>pwdCheckQuality</b> is zero (0) or one (1)) or refuse it (if <b>pwdCheckQuality</b> is two (2)). If the number of characters should be enforced with regards to a particular encoding, the use of an appropriate <b>ppolicy_check_module</b> is required.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.6
<br/> NAME 'pwdMinLength'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdMaxLength</b></p>
<p>When syntax checking is enabled (see also the <b>pwdCheckQuality</b> attribute), this attribute contains the maximum length in bytes that will be accepted in a password. If this attribute is not present, maximum password length is not enforced. If the server is unable to check the length of the password, whether due to a client-side hashed password or some other reason, the server will, depending on the value of <b>pwdCheckQuality</b>, either accept the password without checking it (if <b>pwdCheckQuality</b> is zero (0) or one (1)) or refuse it (if <b>pwdCheckQuality</b> is two (2)). If the number of characters should be enforced with regards to a particular encoding, the use of an appropriate <b>ppolicy_check_module</b> is required.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.31
<br/> NAME 'pwdMaxLength'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdExpireWarning</b></p>
<p>This attribute contains the maximum number of seconds before a password is due to expire that expiration warning messages will be returned to a user who is authenticating to the directory. If this attribute is not present, or if the value is zero (0), no warnings will be sent.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.7
<br/> NAME 'pwdExpireWarning'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdGraceAuthnLimit</b></p>
<p>This attribute contains the number of times that an expired password may be used to authenticate a user to the directory. If this attribute is not present or if its value is zero (0), users with expired passwords will not be allowed to authenticate to the directory.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.8
<br/> NAME 'pwdGraceAuthnLimit'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdGraceExpiry</b></p>
<p>This attribute specifies the number of seconds the grace authentications are valid. If this attribute is not present or if the value is zero (0), there is no time limit on the grace authentications.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.30
<br/> NAME 'pwdGraceExpiry'
<br/> EQUALITY integerMatch
<br/> ORDERING integerOrderingMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdLockout</b></p>
<p>This attribute specifies the action that should be taken by the directory when a user has made a number of failed attempts to authenticate to the directory. If <b>pwdLockout</b> is set (its value is &quot;TRUE&quot;), the user will not be allowed to attempt to authenticate to the directory after there have been a specified number of consecutive failed bind attempts. The maximum number of consecutive failed bind attempts allowed is specified by the <b>pwdMaxFailure</b> attribute. If <b>pwdLockout</b> is not present, or if its value is &quot;FALSE&quot;, the password may be used to authenticate no matter how many consecutive failed bind attempts have been made.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.9
<br/> NAME 'pwdLockout'
<br/> EQUALITY booleanMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.7
<br/> SINGLE-VALUE )</p>
<p><b>pwdLockoutDuration</b></p>
<p>This attribute contains the number of seconds during which the password cannot be used to authenticate the user to the directory due to too many consecutive failed bind attempts. (See also <b>pwdLockout</b> and <b>pwdMaxFailure</b>.) If <b>pwdLockoutDuration</b> is not present, or if its value is zero (0), the password cannot be used to authenticate the user to the directory again until it is reset by an administrator.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.10
<br/> NAME 'pwdLockoutDuration'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdMaxFailure</b></p>
<p>This attribute contains the number of consecutive failed bind attempts after which the password may not be used to authenticate a user to the directory. If <b>pwdMaxFailure</b> is not present, or its value is zero (0), then a user will be allowed to continue to attempt to authenticate to the directory, no matter how many consecutive failed bind attempts have occurred with that user's DN. (See also <b>pwdLockout</b> and <b>pwdLockoutDuration</b>.)</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.11
<br/> NAME 'pwdMaxFailure'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdMaxRecordedFailure</b></p>
<p>This attribute contains the maximum number of failed bind attempts to store in a user's entry. If <b>pwdMaxRecordedFailure</b> is not present, or its value is zero (0), then it defaults to the value of <b>pwdMaxFailure</b>. If that value is also 0, the default is 5.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.32
<br/> NAME 'pwdMaxRecordedFailure'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdFailureCountInterval</b></p>
<p>This attribute contains the number of seconds after which old consecutive failed bind attempts are purged from the failure counter, even though no successful authentication has occurred. If <b>pwdFailureCountInterval</b> is not present, or its value is zero (0), the failure counter will only be reset by a successful authentication.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.12
<br/> NAME 'pwdFailureCountInterval'
<br/> EQUALITY integerMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdMustChange</b></p>
<p>This attribute specifies whether users must change their passwords when they first bind to the directory after a password is set or reset by the administrator, or not. If <b>pwdMustChange</b> has a value of &quot;TRUE&quot;, users must change their passwords when they first bind to the directory after a password is set or reset by the administrator. If <b>pwdMustChange</b> is not present, or its value is &quot;FALSE&quot;, users are not required to change their password upon binding after the administrator sets or resets the password.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.13
<br/> NAME 'pwdMustChange'
<br/> EQUALITY booleanMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.7
<br/> SINGLE-VALUE )</p>
<p><b>pwdAllowUserChange</b></p>
<p>This attribute specifies whether users are allowed to change their own passwords or not. If <b>pwdAllowUserChange</b> is set to &quot;TRUE&quot;, or if the attribute is not present, users will be allowed to change their own passwords. If its value is &quot;FALSE&quot;, users will not be allowed to change their own passwords.</p>
<p>Note: this implies that when <b>pwdAllowUserChange</b> is set to &quot;TRUE&quot;, users will still be able to change the password of another user, subjected to access control. This restriction only applies to modifications of ones's own password. It should also be noted that <b>pwdAllowUserChange</b> was defined in the specification to provide rough access control to the password attribute in implementations that do not allow fine-grain access control. Since OpenLDAP provides fine-grain access control, the use of this attribute is discouraged; ACLs should be used instead (see <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5) for details).</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.14
<br/> NAME 'pwdAllowUserChange'
<br/> EQUALITY booleanMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.7
<br/> SINGLE-VALUE )</p>
<p><b>pwdSafeModify</b></p>
<p>This attribute denotes whether the user's existing password must be sent along with their new password when changing a password. If <b>pwdSafeModify</b> is set to &quot;TRUE&quot;, the existing password must be sent along with the new password. If the attribute is not present, or its value is &quot;FALSE&quot;, the existing password need not be sent along with the new password.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.15
<br/> NAME 'pwdSafeModify'
<br/> EQUALITY booleanMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.7
<br/> SINGLE-VALUE )</p>
<p><b>pwdMinDelay</b></p>
<p>This attribute specifies the number of seconds to delay responding to the first failed authentication attempt. If this attribute is not set or is zero (0), no delays will be used. <b>pwdMaxDelay</b> must also be specified if <b>pwdMinDelay</b> is set.</p>
<p>Note that this implementation uses a variable lockout instead of delaying the bind response.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.24
<br/> NAME 'pwdMinDelay'
<br/> EQUALITY integerMatch
<br/> ORDERING integerOrderingMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdMaxDelay</b></p>
<p>This attribute specifies the maximum number of seconds to delay when responding to a failed authentication attempt. The time specified in <b>pwdMinDelay</b> is used as the starting time and is then doubled on each failure until the delay time is greater than or equal to <b>pwdMaxDelay</b> (or a successful authentication occurs, which resets the failure counter). <b>pwdMinDelay</b> must also be specified if <b>pwdMaxDelay</b> is set.</p>
<p>Note that this implementation uses a variable lockout instead of delaying the bind response.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.25
<br/> NAME 'pwdMaxDelay'
<br/> EQUALITY integerMatch
<br/> ORDERING integerOrderingMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdMaxIdle</b></p>
<p>This attribute specifies the number of seconds an account may remain unused before it becomes locked. If this attribute is not set or is zero (0), no check is performed. For this to be enforced, <b>lastbind</b> functionality needs to be enabled on the database, that is <b>olcLastBind</b> is set to <b>TRUE</b>.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.26
<br/> NAME 'pwdMaxIdle'
<br/> EQUALITY integerMatch
<br/> ORDERING integerOrderingMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.27
<br/> SINGLE-VALUE )</p>
<p><b>pwdUseCheckModule</b>/<b>pwdCheckModuleArg</b></p>
<p>The <b>pwdUseCheckModule</b> attribute enables use of a loadable module previously configured with <b>ppolicy_check_module</b> for the current policy. The module must instantiate the check_password() function. This function will be called to further check a new password if <b>pwdCheckQuality</b> is set to one (1) or two (2), after all of the built-in password compliance checks have been passed. This function will be called according to this function prototype:</p>
<p>int <i>check_password</i> (char *pPasswd, struct berval *pErrmsg, Entry *pEntry, struct berval *pArg);</p><p>The <b>pPasswd</b> parameter contains the clear-text user password, the <b>pErrmsg</b> parameter points to a <b>struct berval</b> containing space to return human-readable details about any error it encounters. The <b>bv_len</b> field must contain the size of the space provided by the <b>bv_val</b> field.</p><p>The <b>pEntry</b> parameter is optional, if non-NULL, carries a pointer to the entry whose password is being checked.</p>
<p>The optional <b>pArg</b> parameter points to a <b>struct berval</b> containing the value of <b>pwdCheckModuleArg</b> in the effective password policy, if set, otherwise NULL.</p>
<p>If <b>pErrmsg</b> is NULL, then <i>funcName</i> must NOT attempt to use it. A return value of LDAP_SUCCESS from the called function indicates that the password is ok, any other value indicates that the password is unacceptable. If the password is unacceptable, the server will return an error to the client, and <b>pErrmsg</b> may be used to return a human-readable textual explanation of the error. If the space passed in by the caller is too small, the function may replace it with a dynamically allocated buffer, which will be free()'d by slapd.</p>
<p>The <b>pwdCheckModule</b> attribute is now obsolete and is ignored.</p>

<p>( 1.3.6.1.4.1.4754.1.99.1
<br/> NAME 'pwdCheckModule'
<br/> EQUALITY caseExactIA5Match
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.26
<br/> OBSOLETE
<br/> SINGLE-VALUE )</p><p>( 1.3.6.1.4.1.4754.1.99.2 <br/> NAME 'pwdCheckModuleArg' <br/> EQUALITY octetStringMatch <br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.40 <br/> DESC 'Argument to pass to check_password() function' <br/> SINGLE-VALUE )</p>
<p>( 1.3.6.1.4.1.4754.1.99.3 <br/> NAME 'pwdUseCheckModule' <br/> EQUALITY booleanMatch <br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.7 <br/> SINGLE-VALUE )</p>  <h2>OPERATIONAL ATTRIBUTES</h2>
<p>The operational attributes used by the <b>ppolicy</b> module are stored in the user's entry. Most of these attributes are not intended to be changed directly by users; they are there to track user activity. They have been detailed here so that administrators and users can both understand the workings of the <b>ppolicy</b> module.</p>

<p>Note that the current IETF Password Policy proposal does not define how these operational attributes are expected to behave in a replication environment. In general, authentication attempts on a replica server only affect the copy of the operational attributes on that replica and will not affect any attributes for a user's entry on the provider. Operational attribute changes resulting from authentication attempts on a provider will usually replicate to the replicas (and also overwrite any changes that originated on the replica). These behaviors are not guaranteed and are subject to change when a formal specification emerges.</p>
<p><b>userPassword</b></p>
<p>The <b>userPassword</b> attribute is not strictly part of the <b>ppolicy</b> module. It is, however, the attribute that is tracked and controlled by the module. Please refer to the standard OpenLDAP schema for its definition.</p>
<p><b>pwdPolicySubentry</b></p>
<p>This attribute refers directly to the <b>pwdPolicy</b> subentry that is to be used for this particular directory user. If <b>pwdPolicySubentry</b> exists, it must contain the DN of a valid <b>pwdPolicy</b> object. If it does not exist, the <b>ppolicy</b> module will enforce the default password policy rules on the user associated with this authenticating DN. If there is no default, or the referenced subentry does not exist, then no policy rules will be enforced.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.23
<br/> NAME 'pwdPolicySubentry'
<br/> DESC 'The pwdPolicy subentry in effect for
<br/> this object'
<br/> EQUALITY distinguishedNameMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.12
<br/> SINGLE-VALUE
<br/> USAGE directoryOperation)</p>
<p><b>pwdChangedTime</b></p>
<p>This attribute denotes the last time that the entry's password was changed. This value is used by the password expiration policy to determine whether the password is too old to be allowed to be used for user authentication. If <b>pwdChangedTime</b> does not exist, the user's password will not expire.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.16
<br/> NAME 'pwdChangedTime'
<br/> DESC 'The time the password was last changed'
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.24
<br/> EQUALITY generalizedTimeMatch
<br/> ORDERING generalizedTimeOrderingMatch
<br/> SINGLE-VALUE
<br/> NO-USER-MODIFICATION
<br/> USAGE directoryOperation)</p>
<p><b>pwdAccountLockedTime</b></p>
<p>This attribute contains the time that the user's account was locked. If the account has been locked, the password may no longer be used to authenticate the user to the directory. If <b>pwdAccountLockedTime</b> is set to 000001010000Z, the user's account has been permanently locked and may only be unlocked by an administrator. Note that account locking only takes effect when the <b>pwdLockout</b> password policy attribute is set to &quot;TRUE&quot;.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.17
<br/> NAME 'pwdAccountLockedTime'
<br/> DESC 'The time an user account was locked'
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.24
<br/> EQUALITY generalizedTimeMatch
<br/> ORDERING generalizedTimeOrderingMatch
<br/> SINGLE-VALUE
<br/> USAGE directoryOperation)</p>
<p><b>pwdFailureTime</b></p>
<p>This attribute contains the timestamps of each of the consecutive authentication failures made upon attempted authentication to this DN (i.e. account). If too many timestamps accumulate here (refer to the <b>pwdMaxFailure</b> password policy attribute for details), and the <b>pwdLockout</b> password policy attribute is set to &quot;TRUE&quot;, the account may be locked. (Please also refer to the <b>pwdLockout</b> password policy attribute.) Excess timestamps beyond those allowed by <b>pwdMaxFailure</b> or <b>pwdMaxRecordedFailure</b> may also be purged. If a successful authentication is made to this DN (i.e. to this user account), then <b>pwdFailureTime</b> will be cleansed of entries.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.19
<br/> NAME 'pwdFailureTime'
<br/> DESC 'The timestamps of the last consecutive
<br/> authentication failures'
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.24
<br/> EQUALITY generalizedTimeMatch
<br/> ORDERING generalizedTimeOrderingMatch
<br/> NO-USER-MODIFICATION
<br/> USAGE directoryOperation )</p>
<p><b>pwdHistory</b></p>
<p>This attribute contains the history of previously used passwords for this DN (i.e. for this user account). The values of this attribute are stored in string format as follows:</p>
 <p>pwdHistory=</p>
<p>time &quot;#&quot; syntaxOID &quot;#&quot; length &quot;#&quot; data</p>
<p>time=</p>
<p>GeneralizedTime as specified in section 3.3.13 of [RFC4517]</p>

<p>syntaxOID = numericoid</p>
<p>This is the string representation of the dotted-decimal OID that defines the syntax used to store the password. numericoid is described in section 1.4 of [RFC4512].</p>
<p>length = NumericString</p>
<p>The number of octets in the data. NumericString is described in section 3.3.23 of [RFC4517].</p>
<p>data =</p>
<p>Octets representing the password in the format specified by syntaxOID.</p>
 <p>This format allows the server to store and transmit a history of passwords that have been used. In order for equality matching on the values in this attribute to function properly, the time field is in GMT format.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.20
<br/> NAME 'pwdHistory'
<br/> DESC 'The history of user passwords'
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.40
<br/> EQUALITY octetStringMatch
<br/> NO-USER-MODIFICATION
<br/> USAGE directoryOperation)</p>
<p><b>pwdGraceUseTime</b></p>
<p>This attribute contains the list of timestamps of logins made after the user password in the DN has expired. These post-expiration logins are known as &quot;<i>grace logins</i>&quot;. If too many <i>grace logins</i> have been used (please refer to the <b>pwdGraceAuthnLimit</b> password policy attribute), then the DN will no longer be allowed to be used to authenticate the user to the directory until the administrator changes the DN's <b>userPassword</b> attribute.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.21
<br/> NAME 'pwdGraceUseTime'
<br/> DESC 'The timestamps of the grace login once the password has expired'
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.24
<br/> EQUALITY generalizedTimeMatch
<br/> NO-USER-MODIFICATION
<br/> USAGE directoryOperation)</p>
<p><b>pwdReset</b></p>
<p>This attribute indicates whether the user's password has been reset by the administrator and thus must be changed upon first use of this DN for authentication to the directory. If <b>pwdReset</b> is set to &quot;TRUE&quot;, then the password was reset and the user must change it upon first authentication. If the attribute does not exist, or is set to &quot;FALSE&quot;, the user need not change their password due to administrative reset.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.22
<br/> NAME 'pwdReset'
<br/> DESC 'The indication that the password has
<br/> been reset'
<br/> EQUALITY booleanMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.7
<br/> SINGLE-VALUE
<br/> USAGE directoryOperation)</p>
<p><b>pwdStartTime</b></p>
<p>This attribute specifies the time the entry's password becomes valid for authentication. Authentication attempts made before this time will fail. If this attribute does not exist, then no restriction applies.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.27
<br/> NAME 'pwdStartTime'
<br/> DESC 'The time the password becomes enabled'
<br/> EQUALITY generalizedTimeMatch
<br/> ORDERING generalizedTimeOrderingMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.24
<br/> SINGLE-VALUE
<br/> USAGE directoryOperation )</p>
<p><b>pwdEndTime</b></p>
<p>This attribute specifies the time the entry's password becomes invalid for authentication. Authentication attempts made after this time will fail, regardless of expiration or grace settings. If this attribute does not exist, then this restriction does not apply.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.28
<br/> NAME 'pwdEndTime'
<br/> DESC 'The time the password becomes disabled'
<br/> EQUALITY generalizedTimeMatch
<br/> ORDERING generalizedTimeOrderingMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.24
<br/> SINGLE-VALUE
<br/> USAGE directoryOperation )</p>
<p>Note that pwdStartTime may be set to a time greater than or equal to pwdEndTime; this simply disables the account.</p>
<p><b>pwdAccountTmpLockoutEnd</b></p>
<p>This attribute that the user's password has been locked out temporarily according to the <b>pwdMinDelay</b> policy option and when the lockout ends.</p>

<p>( 1.3.6.1.4.1.42.2.27.8.1.33
<br/> NAME 'pwdAccountTmpLockoutEnd'
<br/> DESC 'Temporary lockout end'
<br/> EQUALITY generalizedTimeMatch
<br/> ORDERING generalizedTimeOrderingMatch
<br/> SYNTAX 1.3.6.1.4.1.1466.115.121.1.24
<br/> SINGLE-VALUE
<br/> NO-USER-MODIFICATION
<br/> USAGE directoryOperation )</p>
 <h2>SUNDS ACCOUNT USABILITY CONTROL</h2>
<p>If the SunDS Account Usability control is used with a search request, the overlay will attach validity information to each entry provided all of the following are met:</p>
<dl> 
<dt>•</dt> 
<dd>There is a password policy that applies to the entry</dd> 
<dt>•</dt> 
<dd>The user has <b>compare</b> access to the entry's password attribute.</dd> 
<dt>•</dt> 
<dd>The configured password attribute is present in the entry  </dd>
</dl> <h2>EXAMPLES</h2> <pre>database mdb
suffix dc=example,dc=com
...
overlay ppolicy
ppolicy_default &quot;cn=Standard,ou=Policies,dc=example,dc=com&quot;</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/5-slapo-chain/">slapo-chain</a></b>(5).</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p>
<p>IETF LDAP password policy proposal by P. Behera, L. Poitou and J. Sermersheim: documented in IETF document &quot;draft-behera-ldap-password-policy-10.txt&quot;.</p>
 <h2>BUGS</h2>
<p>The LDAP Password Policy specification is not yet an approved standard, and it is still evolving. This code will continue to be in flux until the specification is finalized.</p>
 <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was written in 2004 by Howard Chu of Symas Corporation with significant input from Neil Dunbar and Kartik Subbarao of Hewlett-Packard.</p>
<p>This manual page borrows heavily and shamelessly from the specification upon which the password policy module it describes is based. This source is the IETF LDAP password policy proposal by P. Behera, L. Poitou and J. Sermersheim. The proposal is fully documented in the IETF document named draft-behera-ldap-password-policy-10.txt, written in August of 2009.</p>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
