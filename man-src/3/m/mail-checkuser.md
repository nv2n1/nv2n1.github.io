---
title: "Mail::CheckUser(3)"
name: "mail-checkuser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-checkuser/"
description: "Mail::CheckUser – check email addresses for validity"
---

<p>Mail::CheckUser – check email addresses for validity</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::CheckUser qw(check_email);
    my $ok = check_email($email_addr);
    use Mail::CheckUser qw(:constants check_email last_check)
    my $ok = check_email($email_addr);
    print "DNS timeout\n"
        if last_check()-&gt;{code} == CU_DNS_TIMEOUT;
    use Mail::CheckUser;
    my $res = Mail::CheckUser::check_email($email_addr);</code></pre><h2>DESCRIPTION</h2>
<p>This Perl module provides routines for checking validity of email address.</p>
<p>It makes several checks:</p>
<dl> 
<dt>1.</dt> 
<dd>It checks the syntax of an email address.</dd> 
<dt>2.</dt> 
<dd>It checks if there any MX records or A records for the domain part of the email address.</dd> 
<dt>3.</dt> 
<dd>It tries to connect to an email server directly via SMTP to check if mailbox is valid. Old versions of this module performed this check via the VRFY command. Now the module uses another check; it uses a combination of MAIL and RCPT commands which simulates sending an email. It can detect bad mailboxes in many cases.</dd>
</dl>
<p>If is possible to turn off some or all networking checks (items 2 and 3). See &quot;GLOBAL VARIABLES&quot;.</p>
<p>This module was designed with CGIs (or any other dynamic Web content programmed with Perl) in mind. Usually it is required to quickly check e-mail addresses in forms. If the check can't be finished in reasonable time, the e-mail address should be treated as valid. This is the default policy. By default if a timeout happens the result of the check is treated as positive. This behavior can be overridden - see &quot;GLOBAL VARIABLES&quot;.</p> <h2>IMPORTANT WARNING</h2>
<p>In many cases there is no way to detect the validity of email addresses with network checks. For example, non-monolithic mail servers (such as Postfix and qmail) often report that a user exists even if it is not so. This is because in cases where the work of the server is split among many components, the SMTP server may not know how to check for the existence of a particular user. Systems like these will reject mail to unknown users, but they do so after the SMTP conversation. In cases like these, the only absolutely sure way to determine whether or not a user exists is to actually send a mail and wait to see if a bounce messages comes back. Obviously, this is not a workable strategy for this module. Does it mean that the network checks in this module are useless? No. For one thing, just the DNS checks go a long way towards weeding out mistyped domain parts. Also, there are still many SMTP servers that will reject a bad address during the SMTP conversation. Because of this, it's still a useful part of checking for a valid email address. And this module was designed such that if there is exists possibility (however small) that the email address is valid, it will be treated as valid by this module.</p>
<p>Another warning is about $Mail::CheckUser::Treat_Timeout_As_Fail global variable. Use it carefully - if it is set to true then some valid email addresses can be treated as bad simply because an SMTP or DNS server responds slowly.</p>
<p>Another warning is about $Mail::CheckUser::Treat_Full_As_Fail global variable. Use it carefully - if it is set to true then some valid email addresses can be treated as bad simply because their mailbox happens to be temporarily full.</p> <h2>EXAMPLE</h2>
<p>This simple script checks if email address &quot;blabla@foo.bar&quot; is valid.</p>

<pre>    use Mail::CheckUser qw(check_email last_check);
    my $email = 'blabla@foo.bar';
    if(check_email($email)) {
        print &quot;E-mail address &lt;$email&gt; is OK\n&quot;;
    } else {
        print &quot;E-mail address &lt;$email&gt; isn't valid: &quot;,
              last_check()-&gt;{reason}, &quot;\n&quot;;
    }
</pre> <h2>SUBROUTINES</h2>
<dl> 
<dt>$ok = check_email($email)</dt> 
<dd>Validates email address $email. Return true if email address is valid and false otherwise.</dd> 
<dt>$res = <b>last_check()</b></dt> 
<dd>Returns detailed result of last check made with &quot;check_email&quot; as hash reference:  <pre>    { ok =&gt; OK, code =&gt; CODE, reason =&gt; REASON }
    </pre> </dd>
</dl> <dl> 
<dt>OK</dt> 
<dd>True if last checked email address is valid. False otherwise.</dd> 
<dt>CODE</dt> 
<dd>A number which describes result of last check. See &quot;CONSTANTS&quot;.</dd> 
<dt>REASON</dt> 
<dd>A string which describes result of last check.</dd>
</dl>  <h2>CONSTANTS</h2>
<p>Constants used by &quot;last_check&quot; to describe result of last check can be exported with</p>

<pre>    use Mail::CheckUser qw(:constants)
</pre>
<p>List of all defined constants:</p>
<dl> 
<dt>CU_OK</dt> 
<dd>Check is successful.</dd> 
<dt>CU_BAD_SYNTAX</dt> 
<dd>Bad syntax of email address.</dd> 
<dt>CU_UNKNOWN_DOMAIN</dt> 
<dd>Mail domain mentioned in email address is unknown.</dd> 
<dt>CU_DNS_TIMEOUT</dt> 
<dd>Timeout has happen during DNS checks.</dd> 
<dt>CU_UNKNOWN_USER</dt> 
<dd>User is unknown on SMTP server.</dd> 
<dt>CU_SMTP_TIMEOUT</dt> 
<dd>Timeout has happen during SMTP checks.</dd> 
<dt>CU_SMTP_UNREACHABLE</dt> 
<dd>All SMTP servers for mail domain were found unreachable during SMTP checks.</dd> 
<dt>CU_MAILBOX_FULL</dt> 
<dd>Mailbox is temporarily full but probably a valid username.</dd>
</dl> <h2>GLOBAL VARIABLES</h2>
<p>It is possible to configure &quot;check_email&quot; using the global variables listed below.</p>
<dl> 
<dt>$Mail::CheckUser::Skip_Network_Checks</dt> 
<dd>If true then do only syntax checks. By default it is false.</dd> 
<dt>$Mail::CheckUser::Skip_SMTP_Checks</dt> 
<dd>If it is true then do not try to connect to mail server to check if a user exists. If this is true, and $Mail::CheckUser::Skip_Network_Checks is false, only syntax and DNS checks are performed. By default it is false.</dd> 
<dt>$Mail::CheckUser::Skip_SYN</dt> 
<dd>By default Net::Ping is used to determine remote reachability of SMTP servers before doing SMTP checks. Setting this to true skips this check. By default it is false.</dd> 
<dt>$Mail::CheckUser::Sender_Addr</dt> 
<dd>MAIL/RCPT check needs an email address to use as the 'From' address when performing its checks. The default value is &quot;check@user.com&quot;.</dd> 
<dt>$Mail::CheckUser::Helo_Domain</dt> 
<dd>Sender domain used in HELO SMTP command. If undef Net::SMTP is allowed to use its default value. By default it is undef.</dd> 
<dt>Mail::CheckUser::Timeout</dt> 
<dd>Timeout in seconds for network checks. By default it is 60.</dd> 
<dt>$Mail::CheckUser::Treat_Timeout_As_Fail</dt> 
<dd>If it is true &quot;Mail::CheckUser&quot; treats checks that time out as failed. By default it is false.</dd> 
<dt>$Mail::CheckUser::Treat_Full_As_Fail</dt> 
<dd>If it is true &quot;Mail::CheckUser&quot; treats error &quot;552 mailbox full&quot; as an invalid email and sets CU_MAILBOX_FULL. By default it is false.</dd> 
<dt>$Mail::CheckUser::Treat_Grey_As_Fail</dt> 
<dd>If it is true &quot;Mail::CheckUser&quot; treats all 400's errors as an invalid email and sets CU_TRY_AGAIN. By default it is false.</dd> 
<dt>$Mail::CheckUser::Net_DNS_Resolver</dt> 
<dd>Override with customized Net::DNS::Resolver object. This is used to lookup MX and A records for the email domain when network checks are enabled. If undef, Net::DNS::Resolver-&gt;new will be used. The default value is undef.</dd> 
<dt>$Mail::CheckUser::Debug</dt> 
<dd>If it is true then enable debug output on &quot;STDERR&quot;. By default it is false.</dd>
</dl> <h2>AUTHORS</h2>
<p>Ilya Martynov <b>ilya@martynov.org</b></p>
<p>Rob Brown <b>bbb@cpan.org</b></p>
<p>Module maintained at Source Forge ( http://sourceforge.net/projects/mail-checkuser/ ).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2003 by Ilya Martynov. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>$Id: CheckUser.pm,v 1.46 2003/09/18 23:51:36 hookbot Exp $</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
