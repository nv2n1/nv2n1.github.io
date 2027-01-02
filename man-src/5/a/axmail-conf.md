---
title: "axmail.conf(5)"
name: "axmail-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-axmail-conf/"
description: "axMail – A powerful but simple SMTP plugin for URONode."
---

<p>axMail – A powerful but simple SMTP plugin for URONode.</p> <h2>SYNOPSIS</h2>
<pre><code>axmail.conf</code></pre><h2>DESCRIPTION</h2>
<p><b>axmail.conf</b> This file configures the operations of axMail-FAX. You have to insure that you add the proper group using addgroup. The common one to use is &quot;ax25&quot;.</p> <h2>COMMANDS</h2>
<p>The following options are supported for <b>axmail.conf:</b></p>
<dl> 
<dt><b>IdleTimeout</b></dt> 
<dd>This should not be longer than the same command in uronode.conf.</dd> 
<dt><b>HostName</b></dt> 
<dd>This is the fully qualified hostname of your mail system. Typically this would be an amprnet domnain such as n1uro.ampr.org.</dd> 
<dt><b>AllowMail</b></dt> 
<dd>This command controls who has access to use mail on your system. The default is all.</dd> 
<dt><b>Identification</b></dt> 
<dd>This shows how users can authenticate into the application. The default is none as the password used over RF may also be used for popping/imap if the local sysop chooses to do this. Disconnect user from their mailbox.&quot;</dd> 
<dt><b>AutoCreate</b></dt> 
<dd>This allows creation of the user accounts. Since you can also configure dovecot or a pop3 daemon and pop-before-smtp to allow mail on smartphones as well, this should be set to yes which is default.</dd> 
<dt><b>LoginAllowed</b></dt> 
<dd>This grants or denies permissions for other functions such as ssh on the box. This also controls access to imap/pop. Default is yes.</dd> 
<dt><b>AutoGroup</b></dt> 
<dd>I suggest using ax25. You'll have to set this using addgroup ax25.</dd> 
<dt><b>First_uid</b></dt> 
<dd>This is the first user id numeric to be used when axmail creates accounts. I suggest 2000 as this keeps mail clients 1000 UID away from actual local clients so it'll somewhat separate them this way.</dd> 
<dt><b>Last_uid</b></dt> 
<dd>This sets just how many users may create and use mailboxes using axmail.</dd> 
<dt><b>HomeDir</b></dt> 
<dd>This sets the base of the users home directory. I suggest using the standard home directory for all users.</dd> 
<dt><b>Shell</b></dt> 
<dd>This is the shell the users are granted. I suggest if you wish not to allow ssh or telnet access into your server to use /bin/false.</dd> 
<dt><b>FaxGate</b></dt> 
<dd>This is the efax gateway to send your faxes through to. The SFax command will preformat your mail to use this gateway. Remove the quotes.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/local/etc/ax25/welcome.txt</b></dt> 
<dd>Greeting file for new users to welcome them to the mail system.</dd> 
<dt><b>/etc/postfix/main.cf</b></dt> 
<dd>postfix configuration file.</dd>
</dl> <h2>AUTHORS</h2>
<p>Brian Rogers (N1URO) &lt;n1uro@n1uro.com&gt;</p> <h2>OTHERS</h2>
<p>Marius Petrescu (YO2LOJ) &lt;mpetrescu@online.ro&gt; <br/> Bob Tenty (VE3TOK) &lt;ve3tok@gmail.com&gt; <br/> Heikki Hannikainen (OH7LZB) &lt;hessu@hes.iki.fi&gt;</p>
