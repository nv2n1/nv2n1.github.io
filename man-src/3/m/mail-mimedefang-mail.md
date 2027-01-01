---
title: "Mail::MIMEDefang::Mail(3)"
name: "mail-mimedefang-mail"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-mail/"
description: "Mail::MIMEDefang::Mail – Mail and SMTP related methods for email filters"
---

<p>Mail::MIMEDefang::Mail – Mail and SMTP related methods for email filters</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::Mail are a set of methods that can be called from <i>mimedefang-filter</i> to send email messages or to run SMTP checks.</p> <h2>METHODS</h2>
<dl> 
<dt>resend_message_one_recipient</dt> 
<dd>Method that re-sends the message as if it came from original sender to a single recipient.</dd> 
<dt>resend_message_specifying_mode</dt> 
<dd>Method that re-sends the message as if it came from original sender to a list of recipients.</dd> 
<dt>resend_message</dt> 
<dd>Method that re-sends the message as if it came from original sender to a list of recipients.</dd> 
<dt>pretty_print_mail</dt> 
<dd>Method that makes a pretty-printed version of the e-mail body no longer than size characters.</dd> 
<dt>get_smtp_return_code</dt> 
<dd>Method that reads return codes from SMTP server, returns a four-element list:(retval, code, dsn, text), where code is a 3-digit SMTP code. Retval is 'CONTINUE', 'TEMPFAIL' or 'REJECT'.</dd> 
<dt>get_smtp_extensions</dt> 
<dd>Method that checks SMTP server's supported extensions. It expects EHLO to have been sent already (artifact of get_smtp_return_code). The sub returns a four-element list:(retval, code, dsn, exts)</dd>
</dl> <ul> <li>retval is 'CONTINUE', 'TEMPFAIL', or 'REJECT'.</li> <li>code is a 3-digit SMTP code.</li> <li>dsn is an extended SMTP status code</li> <li>exts is a hash of EXTNAME-&gt;EXTOPTS</li>
</ul> 
<dl> 
<dt>md_check_against_smtp_server</dt> 
<dd>Method that verifies a recipient against another SMTP server by issuing a HELO / MAIL FROM: / RCPT TO: / QUIT sequence. <p>The method accepts the following parameters:</p> </dd>
</dl> <ul> <li>sender e-mail address</li> <li>recipient e-mail address</li> <li>helo string to put in &quot;HELO&quot; command</li> <li>SMTP server to try.</li> <li>optional: Port to connect on (defaults to 25)</li>
</ul> <p>The method returns:</p>
<ul> <li>('CONTINUE', &quot;OK&quot;) if recipient is OK</li> <li>('TEMPFAIL', &quot;err&quot;) if temporary failure</li> <li>('REJECT', &quot;err&quot;) if recipient is not OK.</li>
</ul>
