---
title: "epn.conf(5)"
name: "epn-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epn-conf/"
description: "epn.conf – Expiring Password Notification configuration file"
---

<p>epn.conf – Expiring Password Notification configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ipa/epn.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <i>epn.conf </i>configuration file is used to set the options for the ipa-epn tool to notify users of upcoming password expiration.</p>
 <h2>SYNTAX</h2>
<p>The configuration options are not case sensitive. The values may be case sensitive, depending on the option.</p>
<p>Blank lines are ignored. Lines beginning with # are comments and are ignored.</p>
<p>Valid lines consist of an option name, an equals sign and a value. Spaces surrounding equals sign are ignored. An option terminates at the end of a line.</p>
<p>Values should not be quoted, the quotes will not be stripped.</p>

<p><br/> # Wrong - don't include quotes
<br/> verbose = &quot;True&quot;</p><p> <br/> # Right - Properly formatted options <br/> verbose = True <br/> verbose=True</p> <p>Options must appear in the section named [global]. There are no other sections defined or used currently.</p>
<p>Options may be defined that are not used by IPA. Be careful of misspellings, they will not be rejected.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>smtp_server &lt;fqdn&gt;</b></dt> 
<dd>Specifies the SMTP server to use. The default is localhost.</dd> 
<dt><b>smtp_port &lt;port&gt;</b></dt> 
<dd>Specifies the SMTP port. The default is 25.</dd> 
<dt><b>smtp_user &lt;user&gt;</b></dt> 
<dd>Specifies the id of the user to authenticate with the SMTP server. Default None.</dd> 
<dt><b>smtp_password &lt;password&gt;</b></dt> 
<dd>Specifies the password for the authorized user. Default None.</dd> 
<dt><b>smtp_client_cert &lt;certificate&gt;</b></dt> 
<dd>Specifies the path to a single file in PEM format containing the certificate. Default None.</dd> 
<dt><b>smtp_client_key &lt;private key&gt;</b></dt> 
<dd>Specifies the path to a file containing the private key in. Otherwise the private key will be taken from certfile as well. Default None.</dd> 
<dt><b>smtp_client_key_pass &lt;private key password&gt;</b></dt> 
<dd>Specifies the password for decrypting the private key. Default None.</dd> 
<dt><b>smtp_timeout &lt;seconds&gt;</b></dt> 
<dd>Specifies the number of seconds to wait for SMTP to respond. Default 60.</dd> 
<dt><b>smtp_security &lt;security&gt;</b></dt> 
<dd>Specifies the type of secure connection to make. Options are: none, starttls and ssl. The default is none.</dd> 
<dt><b>smtp_admin &lt;address&gt;</b></dt> 
<dd>Specifies the From e-mail address value in the e-mails sent. The default is root@localhost. Bounces will be sent here.</dd> 
<dt><b>smtp_delay &lt;milliseconds&gt;</b></dt> 
<dd>Time to wait, in milliseconds, between each e-mail sent to try to avoid overloading the mail queue. The default is 0.</dd> 
<dt><b>mail_from &lt;address&gt;</b></dt> 
<dd>Specifies the From: e-mail address value in the e-mails sent. The default is noreply@ipadefaultemaildomain. This value can be found by running <i>ipa config-show</i></dd> 
<dt><b>mail_from_name &lt;name&gt;</b></dt> 
<dd>Specifies the From: name value in the e-mails sent. The default is IPA-EPN.</dd> 
<dt><b>notify_ttls &lt;list of days&gt;</b></dt> 
<dd>This is the list of days before a password expiration when ipa-epn should notify a user that their password will soon require a reset. If this value is not specified then the default list will be used: 28, 14, 7, 3, 1.</dd> 
<dt><b>msg_subject &lt;subject&gt;</b></dt> 
<dd>Specifies the subject of the e-mails sent. The default is &quot;Your password will expire soon.&quot;</dd> 
<dt><b>msg_charset &lt;type&gt;</b></dt> 
<dd>Set the character set of the message. The default is utf8. This will result in he body of the message being base64-encoded.</dd> 
<dt><b>msg_subtype &lt;type&gt;</b></dt> 
<dd>Set the message's MIME sub-content type. The default is plain.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/ipa/epn.conf</i></dt> 
<dd>Configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ipa-epn</b>(1)</p>
