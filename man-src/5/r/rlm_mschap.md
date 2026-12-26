---
title: "rlm_mschap(5)"
name: "rlm_mschap"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_mschap/"
description: "rlm_mschap – FreeRADIUS Module"
---

<p>rlm_mschap – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>The <i>rlm_mschap</i> module provides MS-CHAP and MS-CHAPv2 authentication support.</p>
<p>This module validates a user with MS-CHAP or MS-CHAPv2 authentication. If called in Authorize, it will look for MS-CHAP Challenge/Response attributes in the Acess-Request and adds an Auth-Type attribute set to MS-CHAP in the Config-Items list unless Auth-Type has already set.</p>
<p>The module can authenticate the MS-CHAP session via plain-text passwords (User-Password attribute), or NT passwords (NT-Password attribute). The module cannot perform authentication against an NT domain.</p>
<p>The module also enforces the SMB-Account-Ctrl attribute. See the Samba documentation for the meaning of SMB account control. The module does not read Samba password files. Instead, the fIrlm_passwd<i></i> <i>module can be used to read a Samba password file, and supply an</i> <i>NT-Password attribute which this module can use.</i></p>
<p>The main configuration items to be aware of are:</p>
<dl> 
<dt>authtype</dt> 
<dd>This is the string used to set the authtype. Normally it should be left to the default value of MS-CHAP.</dd> 
<dt>use_mppe</dt> 
<dd>Unless this is set to 'no', FreeRADIUS will add MS-CHAP-MPPE-Keys for MS-CHAPv1 and MS-MPPE-Recv-Key/MS-MPPE-Send-Key for MS-CHAPv2. The default is 'yes'.</dd> 
<dt>require_encryption</dt> 
<dd>If MPPE is enabled, setting this attribute to 'yes' will cause the MS-MPPE-Encryption-Policy attribute to be set to require encryption. The default is 'no'.</dd> 
<dt>require_strong</dt> 
<dd>If MPPE is enabled, setting this attribute to 'yes' will cause the MS-MPPE-Encryption-Types attribute to be set to require a 128 bit key. The default is 'no'.</dd> 
<dt>with_ntdomain_hack</dt> 
<dd>Windows clients send User-Name in the form of &quot;DOMAIN\User&quot;, but send the challenge/response based only on the User portion. Setting this value to yes, enables a work-around for this error. The default is 'no'.</dd>
</dl> <h2>CONFIGURATION</h2> <pre>modules {
  ...
  mschap {
	authtype = MS-CHAP
	use_mppe = yes	
  }
  ...
}
 ...
authorize {
  ...
  mschap
  ...
}
 ...
authenticate {
  ...
  mschap
  ...
}</pre>  <h2>SECTIONS</h2>
<p><b>authorization,</b> <b>authentication</b></p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/radiusd.conf</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Parker, cparker@segv.org</p>
