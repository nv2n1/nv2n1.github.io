---

title: "condor_store_cred(1)"
name: "condor_store_cred"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_store_cred/"
description: "condor_store_cred – HTCondor Manual"
---

<p>condor_store_cred – HTCondor Manual</p>
<p>securely stash a credential</p>
 <h2>SYNOPSIS</h2>
<p>condor_store_cred -h</p><p>condor_store_cred action [ options ]</p><h2>DESCRIPTION</h2>
<p><i>condor_store_cred</i> stores credentials in a secure manner. There are three actions, each of which can optionally be followed by a hyphen and one of three types.</p>
<p>The actions are:</p> <dl> 
<dt><b>add[-type]</b></dt> 
<dd>Add credential to secure storage</dd> 
<dt><b>delete[-type]</b></dt> 
<dd>Remove credential from secure storage</dd> 
<dt><b>query[-type]</b></dt> 
<dd>Check if a credential has been stored</dd>
</dl>
<p>The types are:</p> <dl> 
<dt><b>-pwd</b></dt> 
<dd>Credential is a password (default)</dd> 
<dt><b>-krb</b></dt> 
<dd>Credential is a Kerberos/AFS token</dd> 
<dt><b>-oauth</b></dt> 
<dd>Credential is Scitoken or Oauth2 token</dd>
</dl>
<p>Credentials are stashed in a persistent manner; they are maintained across system reboots. When adding a credential, if there is already a credential stashed, the old credential will be overwritten by the new one.</p>
<p>There are two separate uses of the password actions of <i>condor_store_cred</i>:</p> <dl> 
<dt>1.</dt> 
<dd>A shared pool password is needed in order to implement the <b>PASSWORD</b> authentication method. <i>condor_store_cred</i> using the <b>-c</b> option deals with the password for the implied condor_pool@$(UID_DOMAIN) user name. <p>On a Unix machine, <i>condor_store_cred add[-pwd]</i> with the <b>-f</b> option is used to set the pool password, as needed when used with the <b>PASSWORD</b> authentication method. The pool password is placed in a file specified by the SEC_PASSWORD_FILE &lt;href=&quot;../admin-manual/configuration/security.html#SEC_PASSWORD_FILE&quot;&gt; configuration variable.</p> </dd> 
<dt>2.</dt> 
<dd>In order to submit a job from a Windows platform machine, or to execute a job on a Windows platform machine utilizing the run_as_owner &lt;href=&quot;../man-pages/htcondor-jdl.html#run_as_owner&quot;&gt; functionality, <i>condor_store_cred add[-pwd]</i> stores the password of a user/domain pair securely in the Windows registry. Using this stored password, HTCondor may act on behalf of the submitting user to access files, such as writing output or log files. HTCondor is able to run jobs with the user ID of the submitting user. The password is stored in the same manner as the system does when setting or changing account passwords.</dd>
</dl><p>Unless the <i>-p</i> argument is used with the <i>add</i> or <i>add-pwd</i> action, the user is prompted to enter the password twice for confirmation, and characters are not echoed.</p>
<p>The <i>add-krb</i> and <i>add-oauth</i> actions must be used with the <i>-i</i> argument to specify a filename to read from.</p>
<p>The <i>-oauth</i> actions require a <i>-s</i> service name argument. The <i>-S</i> and <i>-A</i> options may be used with <i>add-oauth</i> to add scopes and/or audience to the credentials or with <i>query-oauth</i> to make sure that the scopes or audience match the previously stored credentials. If either <i>-S</i> or <i>-A</i> are used then the credentials must be in JSON format. The credential is assumed to be a refresh token that the CredMon daemon knows how to turn into an access token for use by jobs. The <i>-P</i> option can be used to indicate that the credential is an access token that requires no additional handling by the CredMon.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Displays a brief summary of command options.</dd> 
<dt><b>-c</b></dt> 
<dd><i>[-pwd]</i> actions refer to the pool password, as used in the <b>PASSWORD</b> authentication method.</dd> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>For Unix machines only, generates a pool password file named <i>filename</i> that may be used with the <b>PASSWORD</b> authentication method.</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Read credential from <i>filename</i>. If <i>filename</i> is <i>-</i>, read from stdin. Required for <i>add-krb</i> and <i>add-oauth</i>.</dd> 
<dt><b>-s</b> <i>service</i></dt> 
<dd>The Oauth2 service. Required for all <i>-oauth</i> actions.</dd> 
<dt><b>-H</b> <i>handle</i></dt> 
<dd>Specify a handle for the given OAuth2 service.</dd> 
<dt><b>-S</b> <i>scopes</i></dt> 
<dd>Optional comma-separated list of scopes to request for <i>add-oauth</i> action. If used with the <i>query-oauth</i> action, makes sure that the same scopes were requested in the original credential. Requires credentials to be in JSON format.</dd> 
<dt><b>-A</b> <i>audience</i></dt> 
<dd>Optional audience to request for <i>add-oauth</i> action. If used with the <i>query-oauth</i> action, makes sure that the same audience was requested in the original credential. Requires credentials to be in JSON format.</dd> 
<dt><b>-P</b></dt> 
<dd>Indicate that the Oauth2 credential is an access token.</dd> 
<dt><b>-n</b> <i>machinename</i></dt> 
<dd>Apply the command on the given machine.</dd> 
<dt><b>-p</b> <i>password</i></dt> 
<dd>Stores <i>password</i>, rather than prompting the user to enter a password.</dd> 
<dt><b>-u</b> <i>username</i></dt> 
<dd>Specify the user name.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_store_cred</i> will exit with a status value of 0 (zero) upon success. If the <i>query-oauth</i> action finds a credential but the scopes or audience don't match, <i>condor_store_cred</i> will exit with a status value 2 (two). Otherwise, it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
