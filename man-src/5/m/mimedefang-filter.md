---
title: "mimedefang-filter(5)"
name: "mimedefang-filter"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mimedefang-filter/"
description: "mimedefang-filter – Configuration file for MIMEDefang mail filter."
---

<p>mimedefang-filter – Configuration file for MIMEDefang mail filter.</p>
 <h2>DESCRIPTION</h2>
<p><b>mimedefang-filter</b> is a Perl fragment that controls how <b>mimedefang.pl</b> disposes of various parts of a MIME message. In addition, it contains some global variable settings that affect the operation of <b>mimedefang.pl</b>.</p>
 <h2>CALLING SEQUENCE</h2>
<p>Incoming messages are scanned as follows:</p>

<p>1) A temporary working directory is created. It is made the current working directory and the e-mail message is split into parts in this directory. Each part is represented internally as an instance of MIME::Entity.</p>

<p>2) If the file <b>/etc/mail/mimedefang-filter</b> defines a Perl function called <b>filter_begin</b>, it is called with a single argument consisting of a MIME::Entity representing the parsed e-mail message. Any return value is ignored.</p>

<p>3) For each <i>leaf</i> part of the mail message, <b>filter</b> is called with four arguments: <b>entity</b>, a MIME::Entity object; <b>fname</b>, the suggested filename taken from the MIME Content-Disposition header; <b>ext</b>, the file extension, and <b>type</b>, the MIME Content-Type value. For each <i>non-leaf</i> part of the mail message, <b>filter_multipart</b> is called with the same four arguments as <b>filter</b>. A non-leaf part of a message is a part that contains nested parts. Such a part has no useful body, but you should <i>still perform filename checks</i> to check for viruses that use malformed MIME to masquerade as non-leaf parts (like message/rfc822). In general, any action you perform in <b>filter_multipart</b> applies to the part itself <i>and</i> any contained parts.</p>

<p>Note that both <b>filter</b> and <b>filter_multipart</b> are optional. If you do not define them, a default function that simply accepts each part is used.</p>

<p>4) After all parts have been processed, the function <b>filter_end</b> is called if it has been defined. It is passed a single argument consisting of the (possibly modified) MIME::Entity object representing the message about to be delivered. Within <b>filter_end</b>, you can call functions that modify the message headers body.</p>

<p>5) After <b>filter_end</b> returns, the function <b>filter_wrapup</b> is called if it has been defined. It is passed a single argument consisting of the (possibly modified) MIME::Entity object representing the message about to be delivered, including any modifications made in <b>filter_end</b>. Within <b>filter_wrapup</b>, you can <i>not</i> call functions that modify the message body, but you can still add or modify message headers.</p>
 <h2>DISPOSITION</h2>
<p><b>mimedefang.pl</b> examines each part of the MIME message and chooses a <i>disposition</i> for that part. (A disposition is selected by calling one of the following functions from <b>filter</b> and then immediately returning.) Available dispositions are:</p>

<dl> 
<dt><b>action_accept</b></dt> 
<dd>The part is passed through unchanged. If no disposition function is returned, this is the default.  </dd> 
<dt><b>action_accept_with_warning</b></dt> 
<dd>The part is passed through unchanged, but a warning is added to the mail message.  </dd> 
<dt><b>action_drop</b></dt> 
<dd>The part is deleted without any notification to the recipients.  </dd> 
<dt><b>action_drop_with_warning</b></dt> 
<dd>The part is deleted and a warning is added to the mail message.  </dd> 
<dt><b>action_replace_with_warning</b></dt> 
<dd>The part is deleted and instead replaced with a text message.  </dd> 
<dt><b>action_quarantine</b></dt> 
<dd>The part is deleted and a warning is added to the mail message. In addition, a copy of the part is saved on the mail server in the directory /var/spool/MIMEDefang and a notification is sent to the MIMEDefang administrator.  </dd> 
<dt><b>action_bounce</b></dt> 
<dd>The entire e-mail message is rejected and an error returned to the sender. The intended recipients are not notified. Note that in spite of the name, MIMEDefang does <i>not</i> generate and e-mail a failure notification. Rather, it causes the SMTP server to return a 5<i>XX</i> SMTP failure code.  </dd> 
<dt><b>action_discard</b></dt> 
<dd>The entire e-mail message is discarded silently. Neither the sender nor the intended recipients are notified.  </dd> 
<dt><b>action_greylist</b></dt> 
<dd>The e-mail message is greylisted. If it's the first time we see this sender, the email will be tempfailed, when the sender will retry the email will be accepted.  </dd>
</dl> <h2>CONTROLLING RELAYING</h2>
<p>You can define a function called <b>filter_relay</b> in your filter. This lets you reject SMTP connection attempts early on in the SMTP dialog, rather than waiting until the whole message has been sent. Note that for this check to take place, you must use the -r flag with <b>mimedefang</b>.</p>

<p><b>filter_relay</b> is passed six arguments: $hostip is the IP address of the relay host (for example, &quot;127.0.0.1&quot;), $hostname is the host name if known (for example, &quot;localhost.localdomain&quot;). If the host name could not be determined, $hostname is $hostip enclosed in square brackets. (That is, (&quot;$hostname&quot; eq &quot;[$hostip]&quot;) will be true.)</p>

<p>The remaining four arguments to <b>filter_relay</b> are $port, $myip, $myport and $qid, which contain the client's TCP port, the Sendmail daemon's listening IP address, the Sendmail daemon's listening port, and the Sendmail Queue-ID, respectively. <i>Note</i> that the Queue-ID may not yet be available at this stage (for example, Postfix does not allocate a queue-ID this early.) If the Queue-ID is not available, the string NOQUEUE is passed instead.</p>

<p><b>filter_relay</b> must return a two-element list: ($code, $msg). $msg specifies the text message to use for the SMTP reply, but because of limitations in the Milter API, this message is for documentation purposes only---you cannot set the text of the SMTP message returned to the SMTP client from <b>filter_relay</b>.</p>
<p>$code is a literal string, and can have one of the following values:</p>

<dl> 
<dt><b>'REJECT'</b></dt> 
<dd>if the connection should be rejected.  </dd> 
<dt><b>'CONTINUE'</b></dt> 
<dd>if the connection should be accepted.  </dd> 
<dt><b>'TEMPFAIL'</b></dt> 
<dd>if a temporary failure code should be returned.  </dd> 
<dt><b>'DISCARD'</b></dt> 
<dd>if the message should be accepted and silently discarded.  </dd> 
<dt><b>'ACCEPT_AND_NO_MORE_FILTERING'</b></dt> 
<dd>if the connection should be accepted <i>and no further filtering done</i>.  </dd>
</dl>
<p>Earlier versions of MIMEDefang used -1 for TEMPFAIL, 0 for REJECT and 1 for CONTINUE. These values still work, but are deprecated.</p>

<p>In the case of REJECT or TEMPFAIL, $msg specifies the text part of the SMTP reply. $msg <i>must not</i> contain newlines.</p>

<p>For example, if you wish to reject connection attempts from any machine in the spammer.com domain, you could use this function:</p>

<pre>sub filter_relay {
	my ($ip, $name) = @_;
	if ($name =~ /spammer\.com$/) {
		return ('REJECT', &quot;Sorry; spammer.com is blacklisted&quot;);
	}
	return ('CONTINUE', &quot;ok&quot;);
}</pre>
 <h2>FILTERING BY HELO</h2>
<p>You can define a function called <b>filter_helo</b> in your filter. This lets you reject connections after the HELO/EHLO SMTP command. Note that for this function to be called, you must use the -H flag with <b>mimedefang</b>.</p>

<p><b>filter_helo</b> is passed seven arguments: $ip and $name are the IP address and name of the sending relay, as in <b>filter_relay</b>. The third argument, $helo, is the argument supplied in the HELO/EHLO command.</p>

<p>The remaining four arguments to <b>filter_helo</b> are $port, $myip, $myport and $qid, which contain the client's TCP port, the Sendmail daemon's listening IP address, the Sendmail daemon's listening port, and the Sendmail Queue-ID, respectively. <i>Note</i> that the Queue-ID may not yet be available at this stage (for example, Postfix does not allocate a queue-ID this early.) If the Queue-ID is not available, the string NOQUEUE is passed instead.</p>

<p><b>filter_helo</b> must return a two-to-five element list: ($code, $msg, $smtp_code, $smtp_dsn, $delay). $code is a return code, with the same meaning as the $code return from <b>filter_relay</b>. $msg specifies the text message to use for the SMTP reply. If $smtp_code and $smtp_dsn are supplied, they become the SMTP numerical reply code and the enhanced status delivery code (DSN code). If they are not supplied, sensible defaults are used. $delay specifies a delay in seconds; the C milter code will sleep for $delay seconds before returning the reply to Sendmail. $delay defaults to zero.</p>
<p>(Note that the delay is implemented in the Milter C code; if you specify a delay of 30 seconds, that doesn't mean a Perl worker is tied up for the duration of the delay. The delay only costs one Milter thread.)</p>
 <h2>FILTERING BY SENDER</h2>
<p>You can define a function called <b>filter_sender</b> in your filter. This lets you reject messages from certain senders, rather than waiting until the whole message has been sent. Note that for this check to take place, you must use the -s flag with <b>mimedefang</b>.</p>

<p><b>filter_sender</b> is passed four arguments: $sender is the envelope e-mail address of the sender (for example, &quot;&lt;dfs@roaringpenguin.com&gt;&quot;). The address may or may not be surrounded by angle brackets. $ip and $name are the IP address and host name of the SMTP relay. Finally, $helo is the argument to the SMTP &quot;HELO&quot; command.</p>

<p>Inside <b>filter_sender</b>, you can access any ESMTP arguments (such as &quot;SIZE=12345&quot;) in the array @ESMTPArgs. Each ESMTP argument occupies one array element.</p>

<p><b>filter_sender</b> must return a two-to-five element list, with the same meaning as the return value from <b>filter_helo</b>.</p>

<p>For example, if you wish to reject messages from spammer@badguy.com, you could use this function:</p>

<pre>sub filter_sender {
	my ($sender, $ip, $hostname, $helo) = @_;
	if ($sender =~ /^&lt;?spammer\@badguy\.com&gt;?$/i) {
		return ('REJECT', 'Sorry; spammer@badguy.com is blacklisted.');
	}
	return ('CONTINUE', &quot;ok&quot;);
}</pre>

<p>As another example, some spammers identify their own machine as your machine in the SMTP &quot;HELO&quot; command. This function rejects a machine claiming to be in the &quot;roaringpenguin.com&quot; domain unless it really is a Roaring Penguin machine:</p>

<pre>sub filter_sender {
  my($sender, $ip, $hostname, $helo) = @_;
  if ($helo =~ /roaringpenguin.com/i) {
    if ($ip ne &quot;127.0.0.1&quot; and
        $ip ne &quot;216.191.236.23&quot; and
        $ip ne &quot;216.191.236.30&quot;) {
          return('REJECT', &quot;Go away... $ip is not in roaringpenguin.com&quot;);
    }
  }
  return ('CONTINUE', &quot;ok&quot;);
}</pre>

<p>As a third example, you may wish to prevent spoofs by requiring SMTP authentication when email is sent from some email addresses. This function rejects mail from &quot;king@example.com&quot;, unless the connecting user properly authenticated as &quot;elvisp&quot;. Note that this needs access to the %SendmailMacros global, that is not available in filter_sender until after a call to <b>read_commands_file</b>.</p>

<pre>sub filter_sender {
        my($sender, $ip, $hostname, $helo) = @_;
        read_commands_file();
        ### notice: This assumes The King uses authentication without realm!
        if ($sender =~ /^&lt;?king\@example\.com&gt;?$/i and
            $SendmailMacros{auth_authen} ne &quot;elvisp&quot;) {
                return('REJECT', &quot;Faking mail from the king is not allowed.&quot;);
        }
        return ('CONTINUE', &quot;ok&quot;);
}</pre>

 <h2>FILTERING BY RECIPIENT</h2>
<p>You can define a function called <b>filter_recipient</b> in your filter. This lets you reject messages to certain recipients, rather than waiting until the whole message has been sent. Note that for this check to take place, you must use the -t flag with <b>mimedefang</b>.</p>

<p><b>filter_recipient</b> is passed nine arguments: $recipient is the envelope address of the recipient and $sender is the envelope e-mail address of the sender (for example, &quot;&lt;dfs@roaringpenguin.com&gt;&quot;). The addresses may or may not be surrounded by angle brackets. $ip and $name are the IP address and host name of the SMTP relay. $first is the envelope address of the <i>first</i> recipient for this message, and $helo is the argument to the SMTP &quot;HELO&quot; command. The last three arguments, $rcpt_mailer, $rcpt_host and $rcpt_addr are the Sendmail mailer, host and address triple for the recipient address. For example, for local recipients, $rcpt_mailer is likely to be &quot;local&quot;, while for remote recipients, it is likely to be &quot;esmtp&quot;.</p>

<p>Inside <b>filter_recipient</b>, you can access any ESMTP arguments (such as &quot;NOTIFY=never&quot;) in the array @ESMTPArgs. Each ESMTP argument occupies one array element.</p>

<p><b>filter_recipient</b> must return a two-to-five element list whose interpretation is the same as for <b>filter_sender</b>. Note, however, that if <b>filter_recipient</b> returns 'DISCARD', then the entire message for <i>all</i> recipients is discarded. (It doesn't really make sense, but that's how Milter works.)</p>

<p>For example, if you wish to reject messages from spammer@badguy.com, unless they are to postmaster@mydomain.com, you could use this function:</p>

<pre>sub filter_recipient {
	my ($recipient, $sender, $ip, $hostname, $first, $helo,
            $rcpt_mailer, $rcpt_host, $rcpt_addr) = @_;
	if ($sender =~ /^&lt;?spammer\@badguy\.com&gt;?$/i) {
		if ($recipient =~ /^&lt;?postmaster\@mydomain\.com&gt;?$/i) {
			return ('CONTINUE', &quot;ok&quot;);
		}
		return ('REJECT', 'Sorry; spammer@badguy.com is blacklisted.');
	}
	return ('CONTINUE', &quot;ok&quot;);
}</pre>
 <h2>INITIALIZATION AND CLEANUP</h2>
<p>Just before a worker begins processing messages, <b>mimedefang.pl</b> calls the functions <b>filter_initialize</b> (if it is defined) with no arguments. By the time <b>filter_initialize</b> is called, all the other initialization (such as setting up syslog facility and priority) has been done.</p>
<p>If you are not using an embedded Perl interpreter, then performing an action inside <b>filter_initialize</b> is practically the same as performing it directly in the filter file, outside any function definition. However, if you are using an embedded Perl interpreter, then anything you call directly from outside a function definition is executed <i>once only</i> in the parent process. Anything in <b>filter_initialize</b> is executed <i>once per worker</i>. If you use any code that opens a descriptor (for example, a connection to a database server), you <i>must</i> run that code inside <b>filter_initialize</b> and not directly from the filter, because the multiplexor closes all open descriptors when it activates a new worker. From within <b>filter_initialize</b> a configuration file could be loaded by calling <b>read_config</b>. <b>read_config</b> accepts a configuration file path and it can be used to overwrite global variables. Configuration file format is pure Perl code.</p>
<p>When a worker is about to exit, <b>mimedefang.pl</b> calls the function <b>filter_cleanup</b> (if it is defined) with no arguments. This function can do whatever cleanup you like, such as closing file descriptors and cleaning up long-lived worker resources. The return value from <b>filter_cleanup</b> becomes the worker's exit status. (You should therefore ensure that <b>filter_cleanup</b> returns an integer suitable for a process exit status.)</p>

<p>If <b>filter_cleanup</b> takes longer than 10 seconds to run, the worker is sent a SIGTERM signal. If that doesn't kill it (because you're catching signals, perhaps), then a further 10 seconds later, the worker is sent a SIGKILL signal.</p>
 <h2>CONTROLLING PARSING</h2>
<p>If you define a function called <b>filter_create_parser</b> taking no arguments, then <b>mimedefang.pl</b> will call it to create a MIME::Parser object for parsing mail messages.</p>
<p><b>Filter_create_parser</b> is expected to return a MIME::Parser object (or an instance of a class derived from MIME::Parser).</p>
<p>You can use <b>filter_create_parser</b> to change the behavior of the MIME::Parser used by <b>mimedefang.pl</b>.</p>
<p>If you do not define a <b>filter_create_parser</b> function, then a built-in version equivalent to this is used:</p>

<pre>	sub filter_create_parser () {
		my $parser = MIME::Parser-&gt;new();
		$parser-&gt;extract_nested_messages(1);
		$parser-&gt;extract_uuencode(1);
		$parser-&gt;output_to_core(0);
		$parser-&gt;tmp_to_core(0);
		return $parser;
	}</pre> <h2>EXTENDING MIMEDEFANG</h2>
<p>The man page for <b><a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a></b>(7) lists commands that are passed to workers in server mode (see &quot;SERVER COMMANDS&quot;.) You can define a function called <b>filter_unknown_cmd</b> to extend the set of commands your filter can handle.</p>
<p>If you define <b>filter_unknown_cmd</b>, it is passed the unknown command as a single argument. It should return a list of values as follows: The first element of the list must be either &quot;ok&quot; or &quot;error:&quot; (with the colon.) The remaining arguments are percent-encoded. All the resulting pieces are joined together with a single space between them, and the resulting string passed back as the reply to the multiplexor.</p>
<p>For example, the following function will make your filter reply to a &quot;PING&quot; command with &quot;PONG&quot;:</p>

<pre>sub filter_unknown_cmd ($) {
    my($cmd) = @_;
    if ($cmd eq &quot;PING&quot;) {
        return(&quot;ok&quot;, &quot;PONG&quot;);
    }
    return(&quot;error:&quot;, &quot;Unknown command&quot;);
}</pre>
<p>You can test this filter by typing the following as root:</p>

<pre>md-mx-ctrl PING</pre>
<p>The response should be:</p>

<pre>ok PONG</pre>
<p>If you extend the set of commands using <b>filter_unknown_cmd</b>, you should make all your commands start with an upper-case letter to avoid clashes with future built-in commands.</p>
 <h2>REJECTING UNKNOWN USERS EARLY</h2>
<p>A very common mail setup is to have a MIMEDefang machine act as an SMTP proxy, accepting and scanning mail and then relaying it to the real mail server. Unfortunately, this means that the MIMEDefang machine cannot know if a local address is valid or not, and will forward all mail for the appropriate domains. If a mail comes in for an unknown user, the MIMEDefang machine will be forced to generate a bounce message when it tries to relay the mail.</p>

<p>It's often desirable to have the MIMEDefang host reply with a &quot;User unknown&quot; SMTP response directly. While this can be done by copying the list of local users to the MIMEDefang machine, MIMEDefang has a built-in function called <b>md_check_against_smtp_server</b> for querying another relay host:</p>

<dl> 
<dt><b>md_check_against_smtp_server($sender, $recip, $helo, $server, $port) This</b></dt> 
<dd>function connects to the SMTP server $server and pretends to send mail from $sender to $recip. The return value is always a two-element array. If the RCPT TO: command succeeds, the return value is (&quot;CONTINUE&quot;, &quot;OK&quot;). If the RCPT fails with a permanent failure, the return value is (&quot;REJECT&quot;, $msg), where $msg is the message from the SMTP server. Any temporary failures, connection errors, etc. result in a return value of (&quot;TEMPFAIL&quot;, $msg). <p>The optional argument $port specifies the TCP port to connect to. If it is not supplied, then the default SMTP port of 25 is used.</p> <p>If the server offers STARTTLS support, TLS step-up is attempted. If TLS step-up fails, the check will fall-back to using clear text and log the failure</p>  </dd>
</dl>
<p>Suppose the machine <b>filter.domain.tld</b> is filtering mail destined for the real mail server <b>mail.domain.tld</b>. You could have a <b>filter_recipient</b> function like this:</p>

<pre>sub filter_recipient
{
    my($recip, $sender, $ip, $host, $first, $helo,
       $rcpt_mailer, $rcpt_host, $rcpt_addr) = @_;
    return md_check_against_smtp_server($sender, $recip,
					&quot;filter.domain.tld&quot;,
					&quot;mail.domain.tld&quot;);
}</pre>
<p>For each RCPT TO: command, MIMEDefang opens an SMTP connection to <b>mail.domain.tld</b> and checks if the command would succeed.</p>

<p>Please note that you should only use <b>md_check_against_smtp_server</b> if your mail server responds with a failure code for nonexistent users at the RCPT TO: level. Also, this function may impose too much overhead if you receive a lot of e-mail, and it will generate lots of useless log entries on the real mail server (because of all the RCPT TO: probes.) It may also significantly increase the load on the real mail server.</p>
 <h2>GLOBAL VARIABLES YOU CAN SET</h2>
<p>The following Perl global variables should be set in <b>mimedefang-filter</b>:</p>

<dl> 
<dt><b>$AdminAddress</b></dt> 
<dd>The e-mail address of the MIMEDefang administrator.  </dd> 
<dt><b>$DaemonAddress</b></dt> 
<dd>The e-mail address from which MIMEDefang-originated notifications come.  </dd> 
<dt><b>$AddWarningsInline</b></dt> 
<dd>If this variable is set to 0, then all MIMEDefang warnings (such as created by action_quarantine or action_drop_with_warning) are collected together and added in a separate MIME part called WARNING.TXT. If the variable is set to 1, then the warnings are added directly in the first text/plain and text/html parts of the message. If the message does not contain any text/plain or text/html parts, then a WARNING.TXT MIME part is added as before.  </dd> 
<dt><b>$MaxMIMEParts</b></dt> 
<dd>A message containing many MIME parts can cause MIME::Tools to consume large amounts of memory and bring your system to its knees. If you set $MaxMIMEParts to a positive number, then MIME parsing is terminated for messages with more than that many parts, and the message is bounced. In this case, <i>none</i> of your filter functions is called. <p>By default, $MaxMIMEParts is set to -1, meaning there is no limit on the number of parts in a message. Note that in order to use this variable, you <i>must</i> install the Roaring Penguin patched version of MIME::Tools, version 5.411a-RP-Patched-02 or newer.</p>  </dd> 
<dt><b>$Stupidity{&quot;NoMultipleInlines&quot;}</b></dt> 
<dd>Set this to 1 if your e-mail is too stupid to display multiple MIME parts in-line. In this case, a nasty hack causes the first part of the original message to appear as an attachment if warning are issued. Mail clients that are not this stupid are Netscape Communicator and Pine. On the other hand, Microsoft Exchange and Microsoft Outlook are indeed this stupid. Perhaps users of those clients should switch. <p>The following global variables may optionally be set. If they are not set, sensible defaults are used:</p>  </dd> 
<dt><b>$AddApparentlyToForSpamAssassin</b></dt> 
<dd>By default, MIMEDefang tries to pass SpamAssassin a message that looks exactly like one it would receive via procmail. This means adding a Received: header, adding a Message-ID header if necessary, and adding a Return-Path: header. If you set $AddApparentlyToForSpamAssassin to 1, then MIMEDefang also adds an Apparently-To: header with all the envelope recipients before passing the message to SpamAssassin. This lets SpamAssassin detect possibly whitelisted recipient addresses. <p>The default value for $AddApparentlyToForSpamAssassin is 0.</p>  </dd> 
<dt><b>$SyslogFacility</b></dt> 
<dd>This specifies the logging facility used by mimedefang.pl. By default, it is set to &quot;mail&quot;, but you can set it to other possibilites. See the <a href="/docs/linux/man/3-openlog/">openlog</a>(3) man page for details. You should name facilities as all-lowercase without the leading &quot;LOG_&quot;. That is, use &quot;local3&quot;, not &quot;LOG_LOCAL3&quot;.  </dd> 
<dt><b>$WarningLocation (default 0)</b></dt> 
<dd>If set to 0 (the default), non-inline warnings are placed first. If you want the warning at the end of the e-mail, set $WarningLocation to -1.  </dd> 
<dt><b>$DaemonName (default &quot;MIMEDefang&quot;)</b></dt> 
<dd>The full name used when MIMEDefang sends out notifications.  </dd> 
<dt><b>$AdminName (default &quot;MIMEDefang Administrator&quot;)</b></dt> 
<dd>The full name of the MIMEDefang administrator.  </dd> 
<dt><b>$SALocalTestsOnly (default 1)</b></dt> 
<dd>If set to 1, SpamAssassin calls will use only local tests. This is the default and recommended setting. This disables Received, RBL and Razor tests in an all or nothing fashion. To use Razor this <b>MUST</b> be set to 0. You can add 'skip_rbl_checks 1' to your SpamAssassin config file if you need to.  </dd> 
<dt><b>$NotifySenderSubject (default &quot;MIMEDefang Notification&quot;)</b></dt> 
<dd>The subject used when e-mail is sent out by action_notify_sender(). If you set this, you should set it each time you call action_notify_sender() to ensure consistency.</dd> 
<dt><b>$NotifyAdministratorSubject (default &quot;MIMEDefang Notification&quot;)</b></dt> 
<dd>The subject used when e-mail is sent out by action_notify_administrator(). If you set this, you should set it each time you call action_notify_administrator() to ensure consistency.  </dd> 
<dt><b>$QuarantineSubject (default &quot;MIMEDefang Quarantine Report&quot;)</b></dt> 
<dd>The subject used when a quarantine notice is sent to the administrator. If you set this, you should set it each time you call action_quarantine() or action_quarantine_entire_message().  </dd> 
<dt><b>$NotifyNoPreamble (default 0)</b></dt> 
<dd>Normally, notifications sent by action_notify_sender() have a preamble warning about message modifications. If you do not want this, set $NotifyNoPreamble to 1.  </dd> 
<dt><b>$CSSHost (default 127.0.0.1:7777:local)</b></dt> 
<dd>Host and port for the Symantec CarrierScan Server virus scanner. This takes the form <i>ip_addr</i>:<i>port</i>:<i>local_or_nonlocal</i>. The <i>ip_addr</i> and <i>port</i> are the host and port on which CarrierScan Server is listening. If you want to scan local files, append :local to force the use of the AVSCANLOCAL command. If the CarrierScan Server is on another host, append :nonlocal to force the file contents to be sent to the scanner over the socket.  </dd> 
<dt><b>$SophieSock (default /var/spool/MIMEDefang/sophie)</b></dt> 
<dd>Socket used for Sophie daemon calls within message_contains_virus_sophie and entity_contains_virus_sophie unless a socket is provided by the calling routine.  </dd> 
<dt><b>$ClamdSock (default /var/spool/MIMEDefang/clamd.sock)</b></dt> 
<dd>Socket used for clamd daemon calls within message_contains_virus_clamd and entity_contains_virus_clamd unless a socket is provided by the calling routine.  </dd> 
<dt><b>$TrophieSock (default /var/spool/MIMEDefang/trophie)</b></dt> 
<dd>Socket used for Trophie daemon calls within message_contains_virus_trophie and entity_contains_virus_trophie unless a socket is provided by the calling routine.   </dd>
</dl> <h2>FILTER</h2>
<p>The heart of <b>mimedefang-filter</b> is the <b>filter</b> procedure. See the examples that came with MIMEDefang to learn to write a filter. The filter is called with the following arguments:</p>

<dl> 
<dt><b>$entity</b></dt> 
<dd>The MIME::Entity object. (See the MIME::tools Perl module documentation.)  </dd> 
<dt><b>$fname</b></dt> 
<dd>The suggested attachment filename, or &quot;&quot; if none was supplied.  </dd> 
<dt><b>$ext</b></dt> 
<dd>The file extension (all characters from the rightmost period to the end of the filename.)  </dd> 
<dt><b>$type</b></dt> 
<dd>The MIME type (for example, &quot;text/plain&quot;.)  </dd>
</dl>
<p>The filename is derived as follows:</p>

<dl> 
<dt>o</dt> 
<dd>First, if the Content-Disposition header has a &quot;filename&quot; field, it is used.  </dd> 
<dt>o</dt> 
<dd>Otherwise, if the Content-Type header has a &quot;name&quot; field, it is used.  </dd> 
<dt>o</dt> 
<dd>Otherwise, the Content-Description header value is used.  </dd>
</dl>
<p>Note that the truly paranoid will check all three fields for matches. The functions <b>re_match</b> and <b>re_match_ext</b> perform regular expression matches on all three of the fields named above, and return 1 if any field matches. See the sample filters for details. The calling sequence is:</p>

<pre>	re_match($entity, &quot;regexp&quot;)
	re_match_ext($entity, &quot;regexp&quot;)</pre>
<p><b>re_match</b> returns true if any of the fields matches the regexp without regard to case. <b>re_match_ext</b> returns true if the extension in any field matches. An extension is defined as the last dot in a name and all remaining characters.</p>

<p>A third function called <b>re_match_in_zip_directory</b> will look inside zip files and return true if any of the file names inside the zip archive match the regular expression. Call it like this:</p>

<pre>	my $bh = $entity-&gt;bodyhandle();
	my $path = (defined($bh)) ? $bh-&gt;path() : undef;
	if (defined($path) and re_match_in_zip_directory($path, &quot;regexp&quot;)) {
	    # Take action...
	}</pre>
<p>You should <i>not</i> call <b>re_match_in_zip_directory</b> unless you know that the entity is a zip file attachment.</p>

<p>Another function called <b>re_match_in_rar_directory</b> will look inside rar files and return true if any of the file names inside the rar archive match the regular expression. The function is very similar to <b>re_match_in_zip_directory</b> but the unrar binary is required and must be specified in <b>$Features{&quot;unrar&quot;}</b>.</p>

<p>Another function called <b>re_match_in_7z_directory</b> will look inside 7zip files and return true if any of the file names inside the 7zip archive match the regular expression. The function is very similar to <b>re_match_in_zip_directory</b> but the 7z binary is required and must be specified in <b>$Features{&quot;7zip&quot;}</b>.</p>
 <h2>GLOBAL VARIABLES SET BY MIMEDEFANG.PL</h2>
<p>The following global variables are set by <b>mimedefang.pl</b> and are available for use in your filter. All of these variables are always available to filter_begin, filter, filter_multipart and filter_end. In addition, some of them are available in <b>filter_relay</b>, <b>filter_sender</b> or <b>filter_recipient</b>. If this is the case, it will be noted below.</p>

<dl> 
<dt><b>%Features</b></dt> 
<dd>This hash lets you determine at run-time whether certain functionality is available. This hash is available at all times assuming the detect_and_load_perl_modules() function has been called. The defined features are: <p>$Features{&quot;SpamAssassin&quot;} is 1 if SpamAssassin 1.6 or better is installed; 0 otherwise.</p> <p>$Features{&quot;HTML::Parser&quot;} is 1 if HTML::Parser is installed; 0 otherwise.</p> <p>$Features{&quot;Virus:FPROTD&quot;} is currently always 0. Set it to 1 in your filter file if you have F-Risk's FPROTD scanner earlier than version 6.</p> <p>$Features{&quot;Virus:FPROTD6&quot;} is currently always 0. Set it to 1 in your filter file if you have version 6 of F-Risk's FPROTD scanner.</p> <p>$Features{&quot;Virus:SymantecCSS&quot;} is currently always 0. Set it to 1 in your filter file if you have the Symantec CarrierScan Server virus scanner.</p> <p>$Features{&quot;Virus:NAI&quot;} is the full path to NAI uvscan if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:BDC&quot;} is the full path to Bitdefender bdc if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:NVCC&quot;} is the full path to Norman Virus Control nvcc if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:HBEDV&quot;} is the full path to H+BEDV AntiVir if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:VEXIRA&quot;} is the full path to Central Command Vexira if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:SOPHOS&quot;} is the full path to Sophos sweep if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:SAVSCAN&quot;} is the full path to Sophos savscan if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:CLAMAV&quot;} is the full path to Clam AV clamscan if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:AVP&quot;} is the full path to AVP AvpLinux if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:AVP5&quot;} is the full path to Kaspersky &quot;aveclient&quot; if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:CSAV&quot;} is the full path to Command csav if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:FSAV&quot;} is the full path to F-Secure fsav if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:FPROT&quot;} is the full path to F-Risk f-prot if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:FPSCAN&quot;} is the full path to F-Risk fpscan if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:SOPHIE&quot;} is the full path to Sophie if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:CLAMD&quot;} is the full path to clamd if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:CLAMDSCAN&quot;} is the full path to clamdscan if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:TROPHIE&quot;} is the full path to Trophie if it is installed; 0 if it is not.</p> <p>$Features{&quot;Virus:NOD32&quot;} is the full path to ESET NOD32 nod32cli if it is installed; 0 if it is not.</p> <p>$Features{&quot;Path:RSPAMC&quot;} is the full path to rspamc(1) if it is installed (deprecated); 0 if it is not.</p> <p><b>NOTE:</b> Perl-module based features such as SpamAssassin are determined at runtime and may change as these are added and removed. Most Virus features are predetermined at the time of configuration and do not adapt to runtime availability unless changed by the filter rules.</p>  </dd> 
<dt><b>$CWD</b></dt> 
<dd>This variable holds the working directory for the current message. During filter processing, <b>mimedefang.pl</b> chdir's into this directory before calling any of the filter_ functions. Note that this variable <i>is</i> set correctly in <b>filter_sender</b> and <b>filter_recipient</b>, but <i>not</i> in <b>filter_relay</b>.  </dd> 
<dt><b>$SuspiciousCharsInHeaders</b></dt> 
<dd>If this variable is true, then <b>mimedefang</b> has discovered suspicious characters in message headers. This might be an exploit for bugs in MIME-parsing routines in some badly-written mail user agents (e.g. Microsoft Outlook.) You should <i>always</i> drop such messages.  </dd> 
<dt><b>$SuspiciousCharsInBody</b></dt> 
<dd>If this variable is true, then <b>mimedefang</b> has discovered suspicious characters in the message body. This might be an exploit for bugs in MIME-parsing routines in some badly-written mail user agents (e.g. Microsoft Outlook.) You should <i>always</i> drop such messages.  </dd> 
<dt><b>$RelayHostname</b></dt> 
<dd>The host name of the relay. This is the name of the host that is attempting to send e-mail to your host. May be &quot;undef&quot; if the host name could not be determined. This variable is available in <b>filter_relay</b>, <b>filter_sender</b> and <b>filter_recipient</b> in addition to the body filtering functions.  </dd> 
<dt><b>$RelayAddr</b></dt> 
<dd>The IP address of the sending relay (as a string consisting of four dot-separated decimal numbers.) One potential use of <b>$RelayAddr</b> is to limit mailing to certain lists to people within your organization. This variable is available in <b>filter_relay</b>, <b>filter_sender</b> and <b>filter_recipient</b> in addition to the body filtering functions.  </dd> 
<dt><b>$Helo</b></dt> 
<dd>The argument given to the SMTP &quot;HELO&quot; command. This variable is available in <b>filter_sender</b> and <b>filter_recipient</b>, but <i>not</i> in <b>filter_relay</b>.  </dd> 
<dt><b>$Subject</b></dt> 
<dd>The contents of the &quot;Subject:&quot; header.  </dd> 
<dt><b>$Sender</b></dt> 
<dd>The sender of the e-mail. This variable is set in <b>filter_sender</b> and <b>filter_recipient</b> in addition to the body filtering functions.  </dd> 
<dt><b>@Recipients</b></dt> 
<dd>A list of the recipients. In <b>filter_recipient</b>, it is set to the single recipient currently under consideration. Or, after calling <b>read_commands_file</b> within <b>filter_recipient</b>, the current recipient under consideration is in the final position of the array, at <b>$Recipients[-1]</b>, while any previous (and accepted) recipients are at the beginning of the array, that is, in <b>@Recipients[0 .. $#Recipients-1]</b>.   </dd> 
<dt><b>$MessageID</b></dt> 
<dd>The contents of the &quot;Message-ID:&quot; header if one is present. Otherwise, contains the string &quot;NOQUEUE&quot;.  </dd> 
<dt><b>$QueueID</b></dt> 
<dd>The Sendmail queue identifier if it could be determined. This variable <i>is</i> set correctly in <b>filter_relay</b>, <b>filter_helo</b>, <b>filter_sender</b> and <b>filter_recipient</b>. Note, however, that Postfix may not allocate a queue ID until <b>filter_recipient</b> time. If a Queue-ID has not yet been allocated, $QueueID is set to &quot;NOQUEUE&quot;.  </dd> 
<dt><b>$MsgID</b></dt> 
<dd>Set to $QueueID if the queue ID could be determined; otherwise, set to $MessageID. This identifier should be used in logging, because it matches the identifier used by Sendmail to log messages. Note that this variable <i>is</i> set correctly in <b>filter_sender</b> and <b>filter_recipient</b>, but it is <i>not</i> available in <b>filter_relay</b>.  </dd> 
<dt><b>$VirusScannerMessages</b></dt> 
<dd>Each time a virus-scanning function is called, messages (if any) from the virus scanner are accumulated in this variable. You can use it in filter_end to formulate a notification (if you wish.)  </dd> 
<dt><b>$VirusName</b></dt> 
<dd>If a virus-scanning function found a virus, this variable will hold the virus name (if it could be determined.)  </dd> 
<dt><b>$SASpamTester</b></dt> 
<dd>If defined, this is the configured Mail::SpamAssassin object used for mail tests. It may be initialized with a call to <b>spam_assassin_init</b> which also returns it.  </dd> 
<dt><b>%SendmailMacros</b></dt> 
<dd>This hash contains the values of some Sendmail macros. The hash elements exist only for macros defined by Sendmail. See the Sendmail documentation for the meanings of the macros. <p>By default, <b>mimedefang</b> passes the values of the following macros: ${daemon_name}, ${daemon_port}, ${if_name}, ${if_addr}, $j, $_, $i, ${tls_version}, ${cipher}, ${cipher_bits}, ${cert_subject}, ${cert_issuer}, ${auth_type}, ${auth_authen}, ${auth_ssf}, ${auth_author}, ${mail_mailer}, ${mail_host} and ${mail_addr}. In addition, ${client_port} is set to the client's TCP port.</p> <p>If any macro is not set or not passed to milter, it will be unavailable. To access the value of a macro, use:</p>  <pre>	$SendmailMacros{&quot;macro_name&quot;}
    </pre> <p>Do not place curly brackets around the macro name. This variable is available in <b>filter_sender</b> and <b>filter_recipient</b> after a call to <b>read_commands_file</b>.</p>  </dd> 
<dt><b>@SenderESMTPArgs</b></dt> 
<dd>This array contains all the ESMTP arguments supplied in the MAIL FROM: command. For example:  <pre>sub print_sender_esmtp_args {
    foreach (@SenderESMTPArgs) {
        print STDERR &quot;Sender ESMTP arg: $_0;
    }
}</pre>  </dd> 
<dt><b>%RecipientESMTPArgs</b></dt> 
<dd>This hash contains all the ESMTP arguments supplied in each RCPT TO: command. For example:  <pre>sub print_recip_esmtp_args {
    foreach my $recip (@Recipients) {
        foreach(@{$RecipientESMTPArgs{$recip}}) {
            print STDERR &quot;Recip ESMTP arg for $recip: $_0;
        }
    }
}</pre>  </dd> 
<dt><b>%RecipientMailers</b></dt> 
<dd>This hash contains the Sendmail &quot;mailer-host-address&quot; triple for each recipient. Here's an example of how to use it:  <pre>sub print_mailer_info {
    my($recip, $mailer, $host, $addr);
    foreach $recip (@Recipients) {
        $mailer = ${RecipientMailers{$recip}}[0];
        $host = ${RecipientMailers{$recip}}[1];
        $addr =  ${RecipientMailers{$recip}}[2];
        print STDERR &quot;$recip: mailer=$mailer, host=$host, addr=$addr\n&quot;;
    }
}</pre> <p>In <b>filter_recipient</b>, this variable by default only contains information on the recipient currently under investigation. Information on all recipients is available after calling <b>read_commands_file</b>.</p>  </dd>
</dl> <h2>ACTIONS</h2>
<p>When the filter procedure decides how to dispose of a part, it should call one or more <b>action_</b> subroutines. The action subroutines are:</p>

<dl> 
<dt><b>action_accept()</b></dt> 
<dd>Accept the part.  </dd> 
<dt><b>action_rebuild() </b></dt> 
<dd>Rebuild the mail body, even if <b>mimedefang</b> thinks no changes were made. Normally, <b>mimedefang</b> does not alter a message if no changes were made. <b>action_rebuild</b> may be used if you make changes to entities directly (by manipulating the MIME::Head, for example.) Unless you call <b>action_rebuild</b>, <b>mimedefang</b> will be unaware of the changes. Note that all the built-in <b>action...</b> routines that change a message implicitly call <b>action_rebuild</b>.  </dd> 
<dt><b>action_add_header($hdr, $val)</b></dt> 
<dd>Add a header to the message. This can be used in <b>filter_begin</b> or <b>filter_end</b>. The $hdr component is the header name <i>without the colon</i>, and the $val is the header value. For example, to add the header:  <pre>	X-MyHeader: A nice piece of text</pre> <p>use:</p>  <pre>	action_add_header(&quot;X-MyHeader&quot;, &quot;A nice piece of text&quot;);</pre>  </dd> 
<dt><b>action_change_header($hdr, $val, $index)</b></dt> 
<dd>Changes an existing header in the message. This can be used in <b>filter_begin</b> or <b>filter_end</b>. The $hdr parameter is the header name <i>without the colon</i>, and $val is the header value. If the header does not exist, then a header with the given name and value is added. <p>The $index parameter is optional; it defaults to 1. If you supply it, then the $index'th occurrence of the header is changed, if there is more than one header with the same name. (This is common with the Received: header, for example.)</p>  </dd> 
<dt><b>action_insert_header($hdr, $val, $index)</b></dt> 
<dd>Add a header to the message int the specified position $index. A position of 0 specifies that the header should be prepended before existing headers. This can be used in <b>filter_begin</b> or <b>filter_end</b>. The $hdr component is the header name <i>without</i> <i>the colon</i>, and the $val is the header value.  </dd> 
<dt><b>action_delete_header($hdr, $index)</b></dt> 
<dd>Deletes an existing header in the message. This can be used in <b>filter_begin</b> or <b>filter_end</b>. The $hdr parameter is the header name <i>without the colon</i>. <p>The $index parameter is optional; it defaults to 1. If you supply it, then the $index'th occurrence of the header is deleted, if there is more than one header with the same name.</p>  </dd> 
<dt><b>action_delete_all_headers($hdr)</b></dt> 
<dd>Deletes all headers with the specified name. This can be used in <b>filter_begin</b> or <b>filter_end</b>. The $hdr parameter is the header name <i>without the colon</i>.  </dd> 
<dt><b>action_drop()</b></dt> 
<dd>Drop the part. If called from <b>filter_multipart</b>, drops all contained parts also.  </dd> 
<dt><b>action_drop_with_warning($msg)</b></dt> 
<dd>Drop the part, but add the warning <i>$msg</i> to the e-mail message. If called from <b>filter_multipart</b>, drops all contained parts also.  </dd> 
<dt><b>action_accept_with_warning($msg)</b></dt> 
<dd>Accept the part, but add the warning <i>$msg</i> to the e-mail message.  </dd> 
<dt><b>action_replace_with_warning($msg)</b></dt> 
<dd>Drop the part and replace it with a text part <i>$msg</i>. If called from <b>filter_multipart</b>, drops all contained parts also.  </dd> 
<dt><b>action_replace_with_url($entity, $doc_root, $base_url, $msg, [$cd_data, $salt])</b></dt> 
<dd>Drop the part, but save it in a unique location under $doc_root. The part is replaced with the text message $msg. The string &quot;_URL_&quot; in $msg is replaced with $base_url/something, that can be used to retrieve the message. <p>You should not use this function in <b>filter_multipart</b>.</p> <p>This action is intended for stripping large parts out of the message and replacing them to a link on a Web server. Here's how you would use it in filter():</p>  <pre>$size = (stat($entity-&gt;bodyhandle-&gt;path))[7];
if ($size &gt; 1000000) {
	return action_replace_with_url($entity,
		&quot;/home/httpd/html/mail_parts&quot;,
		&quot;http://mailserver.company.com/mail_parts&quot;,
		&quot;The attachment was larger than 1,000,000 bytes.\n&quot; .
		&quot;It was removed, but may be accessed at this URL:\n\n&quot; .
		&quot;\t_URL_\n&quot;);
}</pre> <p>This example moves attachments greater than 1,000,000 bytes into /home/httpd/html/mail_parts and replaces them with a link. The directory should be accessible via a Web server at http://mailserver.company.com/mail_parts.</p> <p>The generated name is created by performing a SHA1 hash of the part and adding the extension to the ASCII-HEX representation of the hash. If many different e-mails are sent containing an identical large part, only one copy of the part is stored, regardless of the number of senders or recipients.</p> <p>For privacy reasons, you <b>must</b> turn off Web server indexing in the directory in which you place mail parts, or anyone will be able to read them. If indexing is disabled, an attacker would have to guess the SHA1 hash of a part in order to read it.</p> <p>Optionally, a fifth argument can supply data to be saved into a hidden dot filename based on the generated name. This data can then be read in on the fly by a CGI script or mod_perl module before serving the file to a web client, and used to add information to the response, such as Content-Disposition data.</p> <p>A sixth optional argument, $salt, is mixed in to the SHA1 hash. This salt can be any string and should be kept confidential. The salt is designed to prevent people from guessing whether or not a particular attachment has been received on your server by altering the SHA1 hash calculation.</p>  </dd> 
<dt><b>action_defang($entity, $name, $fname, $type)</b></dt> 
<dd>Accept the part, but change its name to <i>$name</i>, its suggested filename to <i>$fname</i> and its MIME type to <i>$type</i>. If <i>$name</i> or <i>$fname</i> are &quot;&quot;, then <b>mimedefang.pl</b> generates generic names. Do not use this action in <b>filter_multipart</b>. <p>If you use <b>action_defang</b>, you must define a subroutine called <b>defang_warning</b> in your filter. This routine takes two arguments: $oldfname (the original name of an attachment) and $fname (the defanged version.) It should return a message telling the user what happened. For example:</p>  <pre>sub defang_warning {
    my($oldfname, $fname) = @_;
    return &quot;The attachment '$oldfname' was renamed to '$fname'\n&quot;;
}</pre>   </dd> 
<dt><b>action_external_filter($entity, $cmd)</b></dt> 
<dd>Run an external UNIX command <b>$cmd</b>. This command must read the part from the file <b>./FILTERINPUT</b> and leave the result in <b>./FILTEROUTPUT</b>. If the command executes successfully, returns 1, otherwise 0. You can test the return value and call another <b>action_</b> if the filter failed. Do not use this action in <b>filter_multipart</b>.  </dd> 
<dt><b>action_quarantine($entity, $msg)</b></dt> 
<dd>Drop and quarantine the part, but add the warning <i>$msg</i> to the e-mail message.  </dd> 
<dt><b>action_quarantine_entire_message($msg)</b></dt> 
<dd>Quarantines the entire message in a quarantine directory on the mail server, but does not otherwise affect disposition of the message. If &quot;$msg&quot; is non-empty, it is included in any administrator notification.  </dd> 
<dt><b>action_sm_quarantine($reason)</b></dt> 
<dd>Quarantines a message <i>in the Sendmail mail queue</i> using the new QUARANTINE facility of Sendmail 8.13. Consult the Sendmail documentation for details about this facility. If you use <b>action_sm_quarantine</b> with a version of Sendmail that lacks the QUARANTINE facility, <b>mimedefang</b> will log an error message and not quarantine the message.  </dd> 
<dt><b>action_bounce($reply, $code, $dsn)</b></dt> 
<dd>Reject the entire e-mail message with an SMTP failure code, and the one-line error message <i>$reply</i>. If the optional $code and $dsn arguments are supplied, they specify the numerical SMTP reply code and the extended status code (DSN code). If the codes you supply do not make sense for a bounce, they are replaced with &quot;554&quot; and &quot;5.7.1&quot; respectively. <p><b>action_bounce</b> merely makes a note that the message is to be bounced; remaining parts are still processed. If <b>action_bounce</b> is called for more than one part, the mail is bounced with the message in the final call to <b>action_bounce</b>. You can profitably call <b>action_quarantine</b> followed by <b>action_bounce</b> if you want to keep a copy of the offending part. Note that the message is not bounced immediately; rather, remaining parts are processed and the message is bounced after all parts have been processed.</p> <p>Note that despite its name, <b>action_bounce</b> does <i>not</i> generate a &quot;bounce message&quot;. It merely rejects the message with an SMTP failure code.</p> <p><b>WARNING:</b> <b>action_bounce()</b> may cause the sending relay to generate spurious bounce messages if the sender address is faked. This is a particular problem with viruses. However, we believe that on balance, it's better to bounce a virus than to silently discard it. It's almost never a good idea to hide a problem.</p>  </dd> 
<dt><b>action_tempfail($msg, $code, $dsn)</b></dt> 
<dd>Cause an SMTP &quot;temporary failure&quot; code to be returned, so the sending mail relay requeues the message and tries again later. The message $msg is included with the temporary failure code. If the optional $code and $dsn arguments are supplied, they specify the numerical SMTP reply code and the extended status code (DSN code). If the codes you supply do not make sense for a temporary failure, they are replaced with &quot;450&quot; and &quot;4.7.1&quot; respectively.  </dd> 
<dt><b>action_discard()</b></dt> 
<dd>Silently discard the message, notifying nobody. You can profitably call <b>action_quarantine</b> followed by <b>action_discard</b> if you want to keep a copy of the offending part. Note that the message is not discarded immediately; rather, remaining parts are processed and the message is discarded after all parts have been processed.  </dd> 
<dt><b>action_notify_sender($message)</b></dt> 
<dd>This action sends an e-mail back to the original sender with the indicated message. You may call another action after this one. If <b>action_notify_sender</b> is called more than once, the messages are accumulated into a single e-mail message -- at most one notification message is sent per incoming message. The message should be terminated with a newline. <p>The notification is delivered in deferred mode; you should run a client-queue runner if you are using Sendmail 8.12.</p> <p><i>NOTE</i>: Viruses often fake the sender address. For that reason, if a virus-scanner has detected a virus, <b>action_notify_sender</b> is <i>disabled</i> and will simply log an error message if you try to use it.</p>  </dd> 
<dt><b>action_notify_administrator($message)</b></dt> 
<dd>This action e-mails the MIMEDefang administrator the supplied message. You may call another action after this one; <b>action_notify_administrator</b> does not affect mail processing. If <b>action_notify_administrator</b> is called more than once, the messages are accumulated into a single e-mail message -- at most one notification message is sent per incoming message. The message should be terminated with a newline. <p>The notification is delivered in deferred mode; you should run a client-queue runner if you are using Sendmail 8.12.</p>  </dd> 
<dt><b>append_text_boilerplate($entity, $boilerplate, $all)</b></dt> 
<dd>This action should <i>only</i> be called from <b>filter_end</b>. It appends the text &quot;\n$boilerplate\n&quot; to the first text/plain part (if $all is 0) or to <i>all</i> text/plain parts (if $all is 1).  </dd> 
<dt><b>append_html_boilerplate($entity, $boilerplate, $all)</b></dt> 
<dd>This action should <i>only</i> be called from <b>filter_end</b>. It adds the text &quot;\n$boilerplate\n&quot; to the first text/html part (if $all is 0) or to <i>all</i> text/html parts (if $all is 1). This function tries to be smart about inserting the boilerplate; it uses HTML::Parser to detect closing tags and inserts the boilerplate before the &lt;/body&gt; tag if there is one, or before the &lt;/html&gt; tag if there is no &lt;/body&gt;. If there is no &lt;/body&gt; or &lt;/html&gt; tag, it appends the boilerplate to the end of the part. <p>Do not use append_html_boilerplate unless you have installed the HTML::Parser Perl module.</p> <p>Here is an example illustrating how to use the boilerplate functions:</p>  <pre>	sub filter_end {
		my($entity) = @_;
		append_text_boilerplate($entity,
			&quot;Lame text disclaimer&quot;, 0);
		append_html_boilerplate($entity,
			&quot;&lt;em&gt;Lame&lt;/em&gt; HTML disclaimer&quot;, 0);
	}</pre>  </dd> 
<dt><b>action_add_part($entity, $type, $encoding, $data, $fname, $disposition [, $offset])</b></dt> 
<dd>This action should <i>only</i> be called from the <b>filter_end</b> routine. It adds a new part to the message, converting the original message to mutipart if necessary. The function returns the part so that additional mime attributes may be set on it. Here's an example:  <pre>	sub filter_end {
		my($entity) = @_;
		action_add_part($entity, &quot;text/plain&quot;, &quot;-suggest&quot;,
 				&quot;This e-mail does not represent&quot; .
				&quot;the official policy of FuBar, Inc.\n&quot;,
				&quot;disclaimer.txt&quot;, &quot;inline&quot;);
        }</pre> <p>The $entity parameter <i>must</i> be the argument passed in to <b>filter_end</b>. The $offset parameter is optional; if omitted, it defaults to -1, which adds the new part at the end. See the MIME::Entity man page and the <b>add_part</b> member function for the meaning of $offset.</p> <p>Note that <b>action_add_part</b> tries to be more intelligent than simply calling $entity-&gt;add_part. The decision process is as follows:</p>  </dd> 
<dt><b>o</b></dt> 
<dd>If the top-level entity is multipart/mixed, then the part is simply added.  </dd> 
<dt><b>o</b></dt> 
<dd>Otherwise, a new top-level multipart/mixed container is generated, and the original top-level entity is made the first part of the multipart/mixed container. The new part is then added to the multipart/mixed container.  </dd> 
<dt><b>action_add_entity($entity [, $offset])</b></dt> 
<dd>This is similar to <b>action_add_part</b> but takes a pre-built MIME::Entity object rather than constructing one based on $type, $encoding, $data, $fname and $disposition arguments.  </dd>
</dl> <h2>USEFUL ROUTINES</h2>
<p><b>mimedefang.pl</b> includes some useful functions you can call from your filter:</p>

<dl> 
<dt><b>detect_and_load_perl_modules()</b></dt> 
<dd>Unless you <i>really</i> know what you're doing, this function <b>must</b> be called first thing in your filter file. It causes <b>mimedefang.pl</b> to detect and load Perl modules such as Mail::SpamAssassin, Net::DNS, etc., and to populate the %Features hash.  </dd> 
<dt><b>send_quarantine_notifications()</b></dt> 
<dd>This function should be called from <b>filter_end</b>. If any parts were quarantined, a quarantine notification is sent to the MIMEDefang administrator. Please note that if you do not call <b>send_quarantine_notifications</b>, then <i>no</i> quarantine notifications are sent.  </dd> 
<dt><b>get_quarantine_dir()</b></dt> 
<dd>This function returns the full path name of the quarantine directory. If you have not yet quarantined any parts of the message, a quarantine directory is created and its pathname returned.  </dd> 
<dt><b>change_sender($sender)</b></dt> 
<dd>This function changes the envelope sender to $sender. It can only be called from <b>filter_begin</b> or any later function. Please note that this function is <i>only</i> supported with Sendmail/Milter 8.14.0 or newer. It has <i>no effect</i> if you're running older versions.  </dd> 
<dt><b>add_recipient($recip)</b></dt> 
<dd>This function adds $recip to the list of envelope recipients. A copy of the message (after any modifications by MIMEDefang) will be sent to $recip in addition to the original recipients. Note that <b>add_recipient</b> does <i>not</i> modify the @Recipients array; it just makes a note to Sendmail to add the recipient.  </dd> 
<dt><b>delete_recipient($recip)</b></dt> 
<dd>This function deletes $recip from the list of recipients. That person will not receive a copy of the mail. $recip should exactly match an entry in the @Recipients array for delete_recipient() to work. Note that <b>delete_recipient</b> does <i>not</i> modify the @Recipients array; it just makes a note to Sendmail to delete the recipient.</dd> 
<dt><b>resend_message($recip1, $recip2, ...)</b></dt> 
<dd>or</dd> 
<dt><b>resend_message(@recips)</b></dt> 
<dd>This function <i>immediately</i> resends the <i>original, unmodified</i> mail message to each of the named recipients. The sender's address is preserved. Be very careful when using this function, because it resends the <i>original</i> message, which may contain undesired attachments. Also, you should <i>not</i> call this function from filter(), because it resends the message <i>each time</i> it is called. This may result in multiple copies being sent if you are not careful. Call from filter_begin() or filter_end() to be safe. <p>The function returns true on success, or false if it fails.</p> <p>Note that the resend_message function delivers the mail in deferred mode (using Sendmail's &quot;-odd&quot; flag.) You <i>must</i> run a client-submission queue processor if you use Sendmail 8.12. We recommend executing this command as part of the Sendmail startup sequence:</p>  <pre>	sendmail -Ac -q5m</pre>  </dd> 
<dt><b>remove_redundant_html_parts($entity)</b></dt> 
<dd>This function should only be called from <b>filter_end</b>. It removes redundant HTML parts from the message. It works by deleting any part of type text/html from the message if (1) it is a sub-part of a multipart/alternative part, and (2) there is another part of type text/plain under the multipart/alternative part.  </dd> 
<dt><b>replace_entire_message($entity)</b></dt> 
<dd>This function can only be called from <b>filter_end</b>. It replaces the entire message with $entity, a MIME::Entity object that you have constructed. You can use any of the MIME::Tools functions to construct the entity.  </dd> 
<dt><b>read_commands_file()</b></dt> 
<dd>This function should only be called from <b>filter_sender</b> and <b>filter_recipient</b>. This will read the <b>COMMANDS</b> file (as described in <a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a>(7)), and will fill or update the following global variables: $Sender, @Recipients, %RecipientMailers, $RelayAddr, $RealRelayAddr, $RelayHostname, $RealRelayHostname, $QueueID, $Helo, %SendmailMacros. <p>If you do not call <b>read_commands_file</b>, then the only information available in <b>filter_sender</b> and <b>filter_recipient</b> is that which is passed as an argument to the function.</p>  </dd> 
<dt><b>stream_by_domain()</b></dt> 
<dd><i>Do not use this function unless you have Sendmail 8.12 and locally-</i> <i>submitted e-mail is submitted using SMTP.</i> <p>This function should <i>only</i> be called at the very beginning of filter_begin(), like this:</p>  <pre>	sub filter_begin {
		if (stream_by_domain()) {
			return;
		}
		# Rest of filter_begin
	}</pre> <p>stream_by_domain() looks at all the recipients of the message, and if they belong to the same domain (e.g., joe@domain.com, jane@domain.com and sue@domain.com), it returns 0 and sets the global variable $Domain to the domain (domain.com in this example.)</p> <p>If users are in different domains, stream_by_domain() <i>resends</i> the message (once to each domain) and returns 1 For example, if the original recipients are joe@abc.net, jane@xyz.net and sue@abc.net, the original message is resent twice: One copy to joe@abc.net and sue@abc.net, and another copy to jane@xyz.net. Also, any subsequent scanning is canceled (filter() and filter_end() will <i>not</i> be called for the original message) and the message is silently discarded.</p> <p>If you have Sendmail 8.12, then locally-submitted messages are sent via SMTP, and MIMEDefang will be called for each resent message. It is possible to set up Sendmail 8.12 so locally-submitted messages are delivered directly; in this case, stream_by_domain will <i>not</i> work.</p> <p>Using stream_by_domain allows you to customize your filter rules for each domain. If you use the function as described above, you can do this in your filter routine:</p>  <pre>	sub filter {
		my($entity, $fname, $ext, $type) = @_;
		if ($Domain eq &quot;abc.com&quot;) {
			# Filter actions for abc.com
		} elsif ($Domain eq &quot;xyz.com&quot;) {
			# Filter actions for xyz.com
		} else {
			# Default filter actions
		}
	}</pre> <p>You cannot rely on $Domain being set unless you have called stream_by_domain().</p>  </dd> 
<dt><b>stream_by_recipient()</b></dt> 
<dd><i>Do not use this function unless you have Sendmail 8.12 and locally-</i> <i>submitted e-mail is submitted using SMTP.</i> <p>This function should <i>only</i> be called at the very beginning of filter_begin(), like this:</p>  <pre>	sub filter_begin {
		if (stream_by_recipient()) {
			return;
		}
		# Rest of filter_begin
	}</pre> <p>If there is more than one recipient, stream_by_recipient() resends the message once to each recipient. That way, you can customize your filter rules on a per-recipient basis. This may increase the load on your mail server considerably.</p> <p>Also, a &quot;recipient&quot; is determined before alias expansion. So &quot;all@mydomain.com&quot; is considered a single recipient, even if Sendmail delivers to a list.</p> <p>If you have Sendmail 8.12, then locally-submitted messages are sent via SMTP, and MIMEDefang will be called for each resent message. It is possible to set up Sendmail 8.12 so locally-submitted messages are delivered directly; in this case, stream_by_recipient() will <i>not</i> work.</p> <p>stream_by_recipient() allows you to customize your filter rules for each recipient in a manner similar to stream_by_domain().</p>  </dd>
</dl> <h2>LOGGING</h2>
<dl> 
<dt><b>md_graphdefang_log_enable($facility, $enum_recips)</b></dt> 
<dd>Enables the md_graphdefang_log function (described next). The function logs to syslog using the specified facility. If you omit $facility, it defaults to 'mail'. If you do not call md_graphdefang_log_enable in your filter, then any calls to md_graphdefang_log simply do nothing. <p>If you supply $enum_recips as 1, then a line of logging is output for <i>each</i> recipient of a mail message. If it is zero, then only a single line is output for each message. If you omit $enum_recips, it defaults to 1.</p>  </dd> 
<dt><b>md_graphdefang_log($event, $v1, $v2)</b></dt> 
<dd>Logs an event with up to two optional additional parameters. The log message has a specific format useful for graphing tools; the message looks like this:  <pre>	MDLOG,msgid,event,v1,v2,sender,recipient,subj</pre> <p>&quot;MDLOG&quot; is literal text. &quot;msgid&quot; is the Sendmail queue identifier. &quot;event&quot; is the event name, and &quot;v1&quot; and &quot;v2&quot; are the additional parameters. &quot;sender&quot; is the sender's e-mail address. &quot;recipient&quot; is the recipient's e-mail address, and &quot;subj&quot; is the message subject. If a message has more than one recipient, md_graphdefang_log may log an event message for <i>each</i> recipient, depending on how you called md_graphdefang_log_enable.</p> <p>Note that md_graphdefang_log should not be used in filter_relay, filter_sender or filter_recipient. The global variables it relies on are not valid in that context.</p> <p>If you want to log general text strings, <i>do not</i> use md_graphdefang_log. Instead, use md_syslog (described next).</p>  </dd> 
<dt><b>md_syslog($level, $msg)</b></dt> 
<dd>Logs the message $msg to syslog, using level $level. The level is a literal string, and should be one of 'err', 'debug', 'warning', ´emerg', 'crit', 'notice' or 'info'. (See <a href="/docs/linux/man/3-syslog/">syslog</a>(3) for details.) <p>Note that md_syslog does <i>not</i> perform %-subsitutions like <a href="/docs/linux/man/3-syslog/">syslog</a>(3) does. Depending on your Perl installation, md_syslog boils down to a call to Unix::Syslog::syslog or Sys::Syslog::syslog. See the Unix::Syslog or Sys::Syslog man pages for more details.</p>  </dd> 
<dt><b>md_openlog($tag, $facility)</b></dt> 
<dd>Sets the tag used in syslog messages to $tag, and sends the logs to the $facility facility. If you do not call md_openlog before you call md_syslog, then it is called implicitly with $tag set to <b>mimedefang.pl</b> and $facility set to <b>mail</b>.  </dd>
</dl> <h2>RBL LOOKUP FUNCTIONS</h2>
<p><b>mimedefang.pl</b> includes the following functions for looking up IP addresses in DNS-based real-time blacklists. Note that the &quot;relay_is_blacklisted&quot; functions are deprecated and may be removed in a future release. Instead, you should use the module Net::DNSBL::Client from CPAN.</p>

<dl> 
<dt><b>relay_is_blacklisted($relay, $domain)</b></dt> 
<dd>This checks a DNS-based real-time spam blacklist, and returns true if the relay host is blacklisted, or false otherwise. (In fact, the return value is whatever the blacklist returns as a resolved hostname, such as &quot;127.0.0.4&quot;) <p>Note that <b>relay_is_blacklisted</b> uses the built-in <b>gethostbyname</b> function; this is usually quite inefficient and does not permit you to set a timeout on the lookup. Instead, we recommend using one of the other DNS lookup function described in this section. (Note, though, that the other functions require the Perl Net::DNS module, whereas <b>relay_is_blacklisted</b> does not.)</p> <p>Here's an example of how to use <b>relay_is_blacklisted</b>:</p>  <pre>	if (relay_is_blacklisted($RelayAddr, &quot;rbl.spamhaus.org&quot;)) {
		action_add_header(&quot;X-Blacklist-Warning&quot;,
			  &quot;Relay $RelayAddr is blacklisted by Spamhaus&quot;);
	}</pre>  </dd> 
<dt><b>relay_is_blacklisted_multi($relay, $timeout, $answers_wanted, [$domain1, $domain2, ...], $res)</b></dt> 
<dd>This function is similar to <b>relay_is_blacklisted</b>, except that it takes a timeout argument (specified in seconds) and an array of domains to check. The function checks all domains in parallel, and is guaranteed to return in <b>$timeout</b> seconds. (Actually, it may take up to one second longer.) <p>The parameters are:</p> <p>$relay -- the IP address you want to look up</p> <p>$timeout -- a timeout in seconds after which the function should return</p> <p>$answers_wanted -- the maximum number of positive answers you care about. For example, if you're looking up an address in 10 different RBLs, but are going to bounce it if it is on four or more, you can set $answers_wanted to 4, and the function returns as soon as four &quot;hits&quot; are discovered. If you set $answers_wanted to zero, then the function does not return early.</p> <p>[$domain1, $domain2, ...] -- a reference to an array of strings, where each string is an RBL domain.</p> <p>$res -- a Net::DNS::Resolver object. This argument is optional; if you do not supply it, then <b>relay_is_blacklisted_multi</b> constructs its own resolver.</p> <p>The return value is a reference to a hash; the keys of the hash are the original domains, and the corresponding values are either SERVFAIL, NXDOMAIN, or a list of IP addresses in dotted-quad notation.</p> <p>Here's an example:</p>  <pre>    $ans = relay_is_blacklisted_multi($RelayAddr, 8, 0,
        [&quot;sbl.spamhaus.org&quot;, &quot;relays.ordb.org&quot;]);
    foreach $domain (keys(%$ans)) {
        $r = $ans-&gt;{$domain};
        if (ref($r) eq &quot;ARRAY&quot;) {
            # It's an array -- it IS listed in RBL
            print STDERR &quot;Lookup in $domain yields [ &quot;;
            foreach $addr (@$r) {
                print STDERR $addr . &quot; &quot;;
            }
            print STDERR &quot;]\n&quot;;
        } else {
            # It is NOT listed in RBL
            print STDERR &quot;Lookup in $domain yields &quot;
                         . $ans-&gt;{$domain} . &quot;\n&quot;;
        }
    }</pre> <p>You should compare each of $ans-&gt;{$domain} to &quot;SERVFAIL&quot; and &quot;NXDOMAIN&quot; to see if the relay is <i>not</i> listed. Any other return value will be an array of IP addresses indicating that the relay is listed.</p> <p>Any lookup that does not succeed within $timeout seconds has the corresponding return value set to SERVFAIL.</p>  </dd> 
<dt><b>relay_is_blacklisted_multi_list($relay, $timeout, $answers_wanted, [$domain1, $domain2, ...], $res)</b></dt> 
<dd>This function is similar to <b>relay_is_blacklisted_multi</b> except that the return value is simply an array of RBL domains in which the relay was listed.  </dd> 
<dt><b>relay_is_blacklisted_multi_count($relay, $timeout, $answers_wanted, [$domain1, $domain2, ...], $res)</b></dt> 
<dd>This function is similar to <b>relay_is_blacklisted_multi</b> except that the return value is an integer specifying the number of domains on which the relay was blacklisted.  </dd> 
<dt><b>md_get_bogus_mx_hosts($domain)</b></dt> 
<dd> <p>This function looks up all the MX records for the specified domain (or A records if there are no MX records) and returns a list of &quot;bogus&quot; IP addresses found amongst the records. A &quot;bogus&quot; IP address is an IP address in a private network (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16), the loopback network (127.0.0.0/8), local-link for auto-DHCP (169.254.0.0/16), IPv4 multicast (224.0.0.0/4) or reserved (240.0.0.0/4).</p>  </dd>
</dl>
<p>Here's how you might use the function in filter_sender:</p>

<pre>sub filter_sender {
    my ($sender, $ip, $hostname, $helo) = @_;
    if ($sender =~ /@([^&gt;]+)/) {
        my $domain = $1;
        my @bogushosts = md_get_bogus_mx_hosts($domain);
        if (scalar(@bogushosts)) {
            return('REJECT', &quot;Domain $domain contains bogus MX record(s) &quot; .
                   join(', ', @bogushosts));
        }
    }
    return ('CONTINUE', 'ok');
}</pre>
 <h2>TEST FUNCTIONS</h2>
<p><b>mimedefang.pl</b> includes some &quot;test&quot; functions:</p>

<dl> 
<dt><b>md_version()</b></dt> 
<dd>returns the version of MIMEDefang as a string (for example, &quot;3.6&quot;).  </dd> 
<dt><b>message_rejected()</b></dt> 
<dd>Returns true if any of <b>action_tempfail</b>, <b>action_bounce</b> or <b>action_discard</b> have been called for this message; returns false otherwise.  </dd>
</dl>
<p>If you have the Mail::SpamAssassin Perl module installed (see https://spamassassin.apache.org) you may call any of the spam_assassin_* functions. They should only be called from <b>filter_begin</b> or <b>filter_end</b> because they operate on the entire message at once. Most functions use an optionally provided config file. If no config file is provided, mimedefang.pl will look for one of four default SpamAssassin preference files. The first of the following found will be used:</p>

<dl> 
<dt><b>o</b></dt> 
<dd>/etc/sa-mimedefang.cf</dd> 
<dt><b>o</b></dt> 
<dd>/etc/mail/sa-mimedefang.cf</dd> 
<dt><b>o</b></dt> 
<dd>/etc/spamassassin/local.cf</dd> 
<dt><b>o</b></dt> 
<dd>/etc/spamassassin.cf  </dd>
</dl>
<p><b>Important Note</b>: MIMEDefang does <i>not</i> permit SpamAssassin to modify messages. If you want to tag spam messages with special headers or alter the subject line, you must use MIMEDefang functions to do it. Setting SpamAssassin configuration options to alter messages will not work.</p>

<dl> 
<dt><b>spam_assassin_is_spam([ $config_file ])</b></dt> 
<dd>Determine if the current message is SPAM/UCE as determined by SpamAssassin. Compares the score of the message against the threshold score (see below) and returns true if it is. Uses <b>spam_assassin_check</b> below.  </dd> 
<dt><b>spam_assassin_check([ $config_file ])</b></dt> 
<dd>This function returns a four-element list of the form ($hits, $required, $tests, $report). $hits is the &quot;score&quot; given to the message by SpamAssassin (higher score means more likely SPAM). $required is the number of hits required before SpamAssassin concludes that the message is SPAM. $tests is a comma-separated list of SpamAssassin test names, and $report is text detailing which tests triggered and their point score. This gives you insight into why SpamAssassin concluded that the message is SPAM. Uses <b>spam_assassin_status</b> below.  </dd> 
<dt><b>spam_assassin_status([ $config_file ])</b></dt> 
<dd>This function returns a Mail::SpamAssasin::PerMsgStatus object. Read the SpamAssassin documentation for details about this object. You are responsible for calling the <b>finish</b> method when you are done with it. Uses <b>spam_assassin_init</b> and <b>spam_assassin_mail</b> below.  </dd> 
<dt><b>spam_assassin_init([ $config_file ])</b></dt> 
<dd>This function returns the new global Mail::SpamAssassin object with the specified or default config (outlined above). If the global object is already defined, returns it -- does not change config files! The object can be used to perform other SpamAssassin related functions.  </dd> 
<dt><b>spam_assassin_mail()</b></dt> 
<dd>This function returns a Mail::SpamAssassin::NoMailAudit object with the current email message contained in it. It may be used to perform other SpamAssassin related functions.  </dd> 
<dt><b>rspamd_check([ $uri ]) *experimental*</b></dt> 
<dd>This function returns a six-element list of the form ($hits, $required, $tests, $report, $action, $is_spam). $hits is the &quot;score&quot; given to the message by Rspamd (higher score means more likely SPAM). $required is the number of hits required before Rspamd concludes that the message is SPAM. $tests is a list of Rspamd test names, and $report is text detailing which tests triggered and their point score. If JSON and LWP modules are present $report will be a json string; $action is the action that rspamd(8) wants to apply and $is_spam is a boolean value (true/false) that determines if the message is spam or not. This gives you insight into why Rspamd concluded that the message is SPAM.  </dd> 
<dt><b>md_copy_orig_msg_to_work_dir()</b></dt> 
<dd>Normally, virus-scanners are passed only the unpacked, decoded parts of a MIME message. If you want to pass the original, undecoded message in as well, call <b>md_copy_orig_msg_to_work_dir</b> <i>prior to</i> calling <b>message_contains_virus</b>.  </dd> 
<dt><b>md_copy_orig_msg_to_work_dir_as_mbox_file()</b></dt> 
<dd>Normally, virus-scanners are passed only the unpacked, decoded parts of a MIME message. If you want to pass the original, undecoded message in as a UNIX-style &quot;mbox&quot; file, call <b>md_copy_orig_msg_to_work_dir_as_mbox_file</b> <i>prior to</i> calling <b>message_contains_virus</b>. The only difference between this function and <b>md_copy_orig_msg_to_work_dir</b> is that this function prepends a &quot;From_&quot; line to make the message look like a UNIX-style mbox file. This is required for some virus scanners (such as Clam AntiVirus) to recognize the file as an e-mail message.  </dd> 
<dt><b>message_contains_virus()</b></dt> 
<dd>This function runs <i>every</i> installed virus-scanner and returns the scanner results. The function should be called in list context; the return value is a three-element list ($code, $category, $action). <p>$code is the actual return code from the virus scanner.</p> <p>$category is a string categorizing the return code:</p> <p>&quot;ok&quot; - no viruses detected.</p> <p>&quot;not-installed&quot; - indicated virus scanner is not installed.</p> <p>&quot;cannot-execute&quot; - for some reason, the scanner could not be executed.</p> <p>&quot;virus&quot; - a virus was found.</p> <p>&quot;suspicious&quot; - a &quot;suspicious&quot; file was found.</p> <p>&quot;interrupted&quot; - scanning was interrupted.</p> <p>&quot;swerr&quot; - an internal scanner software error occurred.</p> <p>$action is a string containing the recommended action:</p> <p>&quot;ok&quot; - allow the message through unmolested.</p> <p>&quot;quarantine&quot; - a virus was detected; quarantine it.</p> <p>&quot;tempfail&quot; - something went wrong; tempfail the message.</p>   </dd> 
<dt><b>message_contains_virus_trend()</b></dt> 
 
<dt><b>message_contains_virus_nai()</b></dt> 
 
<dt><b>message_contains_virus_bdc()</b></dt> 
 
<dt><b>message_contains_virus_nvcc()</b></dt> 
 
<dt><b>message_contains_virus_csav()</b></dt> 
 
<dt><b>message_contains_virus_fsav()</b></dt> 
 
<dt><b>message_contains_virus_hbedv()</b></dt> 
 
<dt><b>message_contains_virus_vexira()</b></dt> 
 
<dt><b>message_contains_virus_sophos()</b></dt> 
 
<dt><b>message_contains_virus_clamav()</b></dt> 
 
<dt><b>message_contains_virus_clamdscan()</b></dt> 
 
<dt><b>message_contains_virus_avp()</b></dt> 
 
<dt><b>message_contains_virus_avp5()</b></dt> 
 
<dt><b>message_contains_virus_fprot()</b></dt> 
 
<dt><b>message_contains_virus_fpscan()</b></dt> 
 
<dt><b>message_contains_virus_fprotd()</b></dt> 
 
<dt><b>message_contains_virus_fprotd_v6()</b></dt> 
 
<dt><b>message_contains_virus_nod32()</b></dt> 
<dd> <p>These functions should be called in <b>list context</b>. They use the indicated anti-virus software to scan the message for viruses. These functions are intended for use in filter_begin() to make an initial scan of the e-mail message.</p> <p>The supported virus scanners are:</p> </dd> 
<dt><b>nai</b></dt> 
<dd>NAI &quot;uvscan&quot; - http://www.nai.com/</dd> 
<dt>Bitdefender &quot;bdc&quot; - http://www.bitdefender.com/</dt> 
 
<dt><b>csav</b></dt> 
<dd>Command Anti-Virus - http://www.commandsoftware.com/</dd> 
<dt><b>fsav</b></dt> 
<dd>F-Secure Anti-Virus - http://www.f-secure.com/</dd> 
<dt><b>hbedv</b></dt> 
<dd>H+BEDV &quot;AntiVir&quot; - http://www.hbedv.com/</dd> 
<dt><b>vexira</b></dt> 
<dd>Vexira &quot;Vexira&quot; - http://www.centralcommand.com/</dd> 
<dt><b>sophos</b></dt> 
<dd>Sophos AntiVirus - http://www.sophos.com/</dd> 
<dt><b>avp</b></dt> 
<dd>Kaspersky AVP and aveclient (AVP5) - http://www.avp.ru/</dd> 
<dt><b>clamav</b></dt> 
<dd>Clam AntiVirus - https://www.clamav.net/</dd> 
<dt><b>f-prot</b></dt> 
<dd>F-RISK F-PROT - http://www.f-prot.com/</dd> 
<dt><b>nod32cli</b></dt> 
<dd>ESET NOD32 - http://www.eset.com/  </dd> 
<dt><b>message_contains_virus_carrier_scan([$host])</b></dt> 
<dd>Connects to the specified host:port:local_or_nonlocal (default <b>$CSSHost</b>), where the Symantec CarrierScan Server daemon is expected to be listening. Return values are the same as the other message_contains_virus functions.  </dd> 
<dt><b>message_contains_virus_sophie([$sophie_sock])</b></dt> 
<dd>Connects to the specified socket (default <b>$SophieSock</b>), where the Sophie daemon is expected to be listening. Return values are the same as the other message_contains_virus functions.  </dd> 
<dt><b>message_contains_virus_clamd([$clamd_sock])</b></dt> 
<dd>Connects to the specified socket (default <b>$ClamdSock</b>), where the clamd daemon is expected to be listening. Return values are the same as the other message_contains_virus functions.  </dd> 
<dt><b>message_contains_virus_trophie([$trophie_sock])</b></dt> 
<dd>Connects to the specified socket (default <b>$TrophieSock</b>), where the Trophie daemon is expected to be listening. Return values are the same as the other message_contains_virus functions.  </dd> 
<dt><b>entity_contains_virus($entity)</b></dt> 
<dd> <p>This function runs the specified MIME::Entity through <i>every</i> installed virus-scanner and returns the scanner results. The return values are the same as for <b>message_contains_virus()</b>.</p>  </dd> 
<dt><b>entity_contains_virus_trend($entity)</b></dt> 
 
<dt><b>entity_contains_virus_nai($entity)</b></dt> 
 
<dt><b>entity_contains_virus_bdc($entity)</b></dt> 
 
<dt><b>entity_contains_virus_nvcc($entity)</b></dt> 
 
<dt><b>entity_contains_virus_csav($entity)</b></dt> 
 
<dt><b>entity_contains_virus_fsav($entity)</b></dt> 
 
<dt><b>entity_contains_virus_hbedv($entity)</b></dt> 
 
<dt><b>entity_contains_virus_sophos($entity)</b></dt> 
 
<dt><b>entity_contains_virus_clamav($entity)</b></dt> 
 
<dt><b>entity_contains_virus_clamdscan($entity)</b></dt> 
 
<dt><b>entity_contains_virus_avp($entity)</b></dt> 
 
<dt><b>entity_contains_virus_avp5($entity)</b></dt> 
 
<dt><b>entity_contains_virus_fprot($entity)</b></dt> 
 
<dt><b>entity_contains_virus_fpscan($entity)</b></dt> 
 
<dt><b>entity_contains_virus_fprotd($entity)</b></dt> 
 
<dt><b>entity_contains_virus_fprotd_v6($entity)</b></dt> 
 
<dt><b>entity_contains_virus_nod32($entity)</b></dt> 
<dd>These functions, meant to be called from filter(), are similar to the message_contains_virus functions except they scan only the current part. They should be called from list context, and their return values are as described for the message_contains_virus functions.  </dd> 
<dt><b>entity_contains_virus_carrier_scan($entity[, $host])</b></dt> 
<dd>Connects to the specified host:port:local_or_nonlocal (default <b>$CSSHost</b>), where the Symantec CarrierScan Server daemon is expected to be listening. Return values are the same as the other entity_contains_virus functions.  </dd> 
<dt><b>entity_contains_virus_sophie($entity[, $sophie_sock])</b></dt> 
<dd>Connects to the specified socket (default <b>$SophieSock</b>), where the Sophie daemon is expected to be listening. Return values are the same as the other entity_contains_virus functions.  </dd> 
<dt><b>entity_contains_virus_trophie($entity[, $trophie_sock])</b></dt> 
<dd>Connects to the specified socket (default <b>$TrophieSock</b>), where the Trophie daemon is expected to be listening. Return values are the same as the other entity_contains_virus functions.  </dd> 
<dt><b>entity_contains_virus_clamd($entity[, $clamd_sock])</b></dt> 
<dd>Connects to the specified socket (default <b>$ClamdSock</b>), where the clamd daemon is expected to be listening. Return values are the same as the other entity_contains_virus functions.  </dd>
</dl> <h2>SMTP FLOW</h2>
<p>This section illustrates the flow of messages through MIMEDefang.</p>

<dl> 
<dt><b>1. INITIAL CONNECTION</b></dt> 
<dd>If you invoked <b>mimedefang</b> with the <b>-r</b> option and have defined a filter_relay routine, it is called.  </dd> 
<dt><b>2. SMTP HELO COMMAND</b></dt> 
<dd>The HELO string is stored internally, but no filter functions are called.  </dd> 
<dt><b>3. SMTP MAIL FROM: COMMAND</b></dt> 
<dd>If you invoked <b>mimedefang</b> with the <b>-s</b> option and have defined a filter_sender routine, it is called.  </dd> 
<dt><b>4. SMTP RCPT TO: COMMAND</b></dt> 
<dd>If you invoked <b>mimedefang</b> with the <b>-t</b> option and have defined a filter_recipient routine, it is called.  </dd> 
<dt><b>5. END OF SMTP DATA</b></dt> 
<dd>filter_begin is called. For each MIME part, filter is called. Then filter_end is called.  </dd>
</dl> <h2>PRESERVING RELAY INFORMATION</h2>
<p>Most organizations have more than one machine handling internet e-mail. If the primary machine is down, mail is routed to a secondary (or tertiary, etc.) MX server, which stores the mail until the primary MX host comes back up. Mail is then relayed to the primary MX host.</p>

<p>Relaying from a secondary to a primary MX host has the unfortunate side effect of losing the original relay's IP address information. MIMEDefang allows you to preserve this information. One way around the problem is to run MIMEDefang on all the secondary MX hosts and use the same filter. However, you may not have control over the secondary MX hosts. If you can persuade the owners of the secondary MX hosts to run MIMEDefang with a simple filter that only preserves relay information and does no other scanning, your primary MX host can obtain relay information and make decisions using $RelayAddr and $RelayHostname.</p>

<p>When you configure MIMEDefang, supply the &quot;--with-ipheader&quot; argument to the ./configure script. When you install MIMEDefang, a file called <b>/etc/mimedefang-ip-key</b> will be created which contains a randomly-generated header name. Copy this file to all of your mail relays. It is important that all of your MX hosts have the <b>same</b> key. The key should be kept confidential, but it's not disastrous if it leaks out.</p>

<p>On your secondary MX hosts, add this line to filter_end:</p>

<pre>	add_ip_validation_header();</pre>

<p><i>Note</i>: You should <i>only</i> add the validation header to mail destined for one of your other MX hosts! Otherwise, the validation header will leak out.</p>

<p>When the secondary MX hosts relay to the primary MX host, $RelayAddr and $RelayHostname will be set based on the IP validation header. If MIMEDefang notices this header, it sets the global variable $WasResent to 1. Since you don't want to trust the header unless it was set by one of your secondary MX hosts, you should put this code in filter_begin:</p>

<pre>	if ($WasResent) {
		if ($RealRelayAddr ne &quot;ip.of.secondary.mx&quot; and
		    $RealRelayAddr ne &quot;ip.of.tertiary.mx&quot;) {
			$RelayAddr = $RealRelayAddr;
			$RelayHostname = $RealRelayHostname;
		}
	}</pre>
<p>This resets the relay address and hostname to the actual relay address and hostname, unless the message is coming from one of your other MX hosts.</p>

<p>On the primary MX host, you should add this in filter_begin:</p>

<pre>	delete_ip_validation_header();</pre>

<p>This prevents the validation header from leaking out to recipients.</p>

<p><i>Note</i>: The IP validation header works only in message-oriented functions. It (obviously) has no effect on <b>filter_relay</b>, <b>filter_sender</b> and <b>filter_recipient</b>, because no header information is available yet. You must take this into account when writing your filter; you must defer relay-based decisions to the message filter for mail arriving from your other MX hosts.</p>
 <h2>GLOBAL VARIABLE LIFETIME</h2>
<p>The following list describes the lifetime of global variables (thanks to Tony Nugent for providing this documentation.)</p>
<p>If you set a global variable:</p>

<dl> 
<dt><b>Outside a subroutine in your filter file</b></dt> 
<dd>It is available to all functions, all the time.  </dd> 
<dt><b>In filter_relay, filter_sender or filter_recipient</b></dt> 
<dd>Not guaranteed to be available to any other function, not even from one filter_recipient call to the next, when receiving a multi-recipient email message.  </dd> 
<dt><b>In filter_begin</b></dt> 
<dd>Available to filter_begin, filter and filter_end  </dd> 
<dt><b>In filter</b></dt> 
<dd>Available to filter and filter_end  </dd> 
<dt><b>In filter_end</b></dt> 
<dd>Available within filter_end  </dd>
</dl>
<p>The &quot;built-in&quot; globals like $Subject, $Sender, etc. are always available to filter_begin, filter and filter_end. Some are available to filter_relay, filter_sender or filter_recipient, but you should check the documentation of the variable above for details.</p>
 <h2>MAINTAINING STATE</h2>
<p>There are four basic groups of filtering functions:</p>

<dl> 
<dt><b>1</b></dt> 
<dd>filter_relay  </dd> 
<dt><b>2</b></dt> 
<dd>filter_sender  </dd> 
<dt><b>3</b></dt> 
<dd>filter_recipient  </dd> 
<dt><b>4</b></dt> 
<dd>filter_begin, filter, filter_multipart, filter_end  </dd>
</dl>
<p>In general, for a given mail message, these groups of functions may be called in completely different Perl processes. Thus, there is <i>no way</i> to maintain state inside Perl between groups of functions. That is, you cannot set a variable in <b>filter_relay</b> and expect it to be available in <b>filter_sender</b>, because the <b>filter_sender</b> invocation might take place in a completely different process.</p>

<p>For a given mail message, it <i>is</i> always the case that <b>filter_begin</b>, <b>filter</b>, <b>filter_multipart</b> and <b>filter_end</b> are called in the same Perl process. Therefore, you can use global variables to carry state among those functions. You should be very careful to initialize such variables in <b>filter_begin</b> to ensure no data leaks from one message to another.</p>

<p>Also for a given mail message, the $CWD global variable holds the message spool directory, and the current working directory is set to $CWD. Therefore, you can store state in files inside $CWD. If <b>filter_sender</b> stores data in a file inside $CWD, then <b>filter_recipient</b> can retrieve that data.</p>

<p>Since <b>filter_relay</b> is called directly after a mail connection is established, there is no message context yet, no per-message mimedefang spool directory, and the $CWD global is not set. Therefore, it is not possible to share information from <b>filter_relay</b> to one of the other filter functions. The only thing that <b>filter_relay</b> has in common with the other functions are the values in the globals $RelayAddr, and $RelayHostname. These could be used to access per-remote-host information in some database.</p>

<p>Inside $CWD, we reserve filenames beginning with upper-case letters for internal MIMEDefang use. If you want to create files to store state, name them beginning with a lower-case letter to avoid clashes with future releases of MIMEDefang.</p>
 <h2>SOCKET MAPS</h2>
<p>If you have Sendmail 8.13 or later, and have compiled it with the SOCKETMAP option, then you can use a special map type that communicates over a socket with another program (rather than looking up a key in a Berkeley database, for example.)</p>

<p><b>mimedefang-multiplexor</b> implements the Sendmail SOCKETMAP protocol if you supply the <b>-N</b> option. In that case, you can define a function called <b>filter_map</b> to implement map lookups. <b>filter_map</b> takes two arguments: $mapname is the name of the Sendmail map (as given in the K sendmail configuration directive), and $key is the key to be looked up.</p>

<p><b>filter_map</b> must return a two-element list: ($code, $val) $code can be one of:</p>

<dl> 
<dt><b>OK</b></dt> 
<dd>The lookup was successful. In this case, $val must be the result of the lookup  </dd> 
<dt><b>NOTFOUND</b></dt> 
<dd>The lookup was unsuccessful -- the key was not found. In this case, $val should be the empty string.  </dd> 
<dt><b>TEMP</b></dt> 
<dd>There was a temporary failure of some kind. $val can be an explanatory error message.  </dd> 
<dt><b>TIMEOUT</b></dt> 
<dd>There was a timeout of some kind. $val can be an explanatory error message.  </dd> 
<dt><b>PERM</b></dt> 
<dd>There was a permanent failure. This is <i>not</i> the same as an unsuccessful lookup; it should be used only to indicate a serious misconfiguration. As before, $val can be an explanatory error message.  </dd>
</dl>
<p>Consider this small example. Here is a minimal Sendmail configuration file:</p>

<pre>	V10/Berkeley
	Kmysock socket unix:/var/spool/MIMEDefang/map.sock
	kothersock socket unix:/var/spool/MIMEDefang/map.sock</pre>

<p>If <b>mimedefang-multiplexor</b> is invoked with the arguments <b>-N unix:/var/spool/MIMEDefang/map.sock</b>, and the filter defines <b>filter_map</b> as follows:</p>

<pre>	sub filter_map ($$) {
	    my($mapname, $key) = @_;
	    my $ans;
	    if($mapname ne &quot;mysock&quot;) {
	        return(&quot;PERM&quot;, &quot;Unknown map $mapname&quot;);
	    }
	    $ans = reverse($key);
	    return (&quot;OK&quot;, $ans);
	}</pre>
<p>Then in Sendmail's testing mode, we see the following:</p>

<pre>	&gt; /map mysock testing123
	map_lookup: mysock (testing123) returns 321gnitset (0)
	&gt; /map othersock foo
	map_lookup: othersock (foo) no match (69)</pre>

<p>(The return code of 69 means EX_UNAVAILABLE or Service Unavailable)</p>

<p>A real-world example could do map lookups in an LDAP directory or SQL database, or perform other kinds of processing. You can even implement standard Sendmail maps like virtusertable, mailertable, access_db, etc. using SOCKETMAP.</p>
 <h2>TICK REQUESTS</h2>
<p>If you supply the <b>-X</b> option to <b>mimedefang-multiplexor</b>, then every so often, a &quot;tick&quot; request is sent to a free worker. If your filter defines a function called <b>filter_tick</b>, then this function is called with a single argument: the tick type. If you run multiple parallel ticks, then each tick has a type ranging from 0 to <i>n</i>-1, where <i>n</i> is the number of parallel ticks. If you're only running one tick request, then the argument to <b>filter_tick</b> is always 0.</p>
<p>You can use this facility to run periodic tasks from within MIMEDefang. Note, however, that you have no control over which worker is picked to run <b>filter_tick</b>. Also, at most one <b>filter_tick</b> call with a particular &quot;type&quot; argument will be active at any time, and if there are no free workers when a tick would occur, the tick is skipped.</p>
 <h2>SUPPORTED VIRUS SCANNERS</h2>
<p>The following virus scanners are supported by MIMEDefang:</p>

<dl> 
<dt><b>o</b></dt> 
<dd>Symantec CarrierScan Server (http://www.symantec.com/region/can/eng/product/scs/)  </dd> 
<dt><b>o</b></dt> 
<dd>Trend Micro vscan (http://www.antivirus.com/)  </dd> 
<dt><b>o</b></dt> 
<dd>Sophos Sweep (http://www.sophos.com/products/antivirus/savunix.html)  </dd> 
<dt><b>o</b></dt> 
<dd>H+BEDV AntiVir (http://www.hbedv.com/)  </dd> 
<dt><b>o</b></dt> 
<dd>Central Command Vexira (http://www.centralcommand.com/)  </dd> 
<dt><b>o</b></dt> 
<dd>NAI uvscan (http://www.nai.com)  </dd> 
<dt><b>o</b></dt> 
<dd>Bitdefender bdc (http://www.bitdefender.com)  </dd> 
<dt><b>o</b></dt> 
<dd>Norman Virus Control (NVCC) (http://www.norman.no/)  </dd> 
<dt><b>o</b></dt> 
<dd>Command csav (http://www.commandsoftware.com)  </dd> 
<dt><b>o</b></dt> 
<dd>F-Secure fsav (http://www.f-secure.com)  </dd> 
<dt><b>o</b></dt> 
<dd>The clamscan and clamdscan command-line scanners and the clamd daemon from Clam AntiVirus (https://www.clamav.net/)  </dd> 
<dt><b>o</b></dt> 
<dd>Kaspersky Anti-Virus (AVP) (http://www.kaspersky.com/)  </dd> 
<dt><b>o</b></dt> 
<dd>F-Risk F-Prot (http://www.f-prot.com/)  </dd> 
<dt><b>o</b></dt> 
<dd>F-Risk F-Prot v6 (http://www.f-prot.com/)   </dd> 
<dt><b>o</b></dt> 
<dd>F-Risk FPROTD (daemonized version of F-Prot)  </dd> 
<dt><b>o</b></dt> 
<dd>Symantec CarrierScan Server (http://www.symantec.ca/region/can/eng/product/scs/buymenu.html)  </dd> 
<dt><b>o</b></dt> 
<dd>Sophie (http://www.vanja.com/tools/sophie/), which uses the libsavi library from Sophos, is supported in daemon-scanning mode.  </dd> 
<dt><b>o</b></dt> 
<dd>Trophie (http://www.vanja.com/tools/trophie/), which uses the libvsapi library from Trend Micro, is supported in daemon-scanning mode.  </dd> 
<dt><b>o</b></dt> 
<dd>ESET NOD32 (http://www.eset.com/)  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>mimedefang</b> was written by Dianne Skoll &lt;dfs@roaringpenguin.com&gt;. The <b>mimedefang</b> home page is <i>https://www.mimedefang.org/</i>.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mimedefang/">mimedefang</a>(8), <a href="/docs/linux/man/8-mimedefang-pl/">mimedefang.pl</a>(8), Mail::MIMEDefang(3)</p>
