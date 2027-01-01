---
title: "Mail::MIMEDefang(3)"
name: "mail-mimedefang"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang/"
description: "Mail::MIMEDefang – email filtering milter"
---

<p>Mail::MIMEDefang – email filtering milter</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang is a framework for filtering e-mail. It uses Sendmail's &quot;Milter&quot; API, some C glue code, and some Perl code to let you write high-performance mail filters in Perl.</p>
<p>People use MIMEDefang to:</p>

<pre>    Block viruses
    Block or tag spam
    Remove HTML mail parts
    Add boilerplate disclaimers to outgoing mail
    Remove or alter attachments
    Replace attachments with URL's
    Implement sophisticated access controls.
</pre>
<p>You're limited only by your imagination. If you can think of it and code it in Perl, you can do it with MIMEDefang.</p> <h2>METHODS</h2>
<dl> 
<dt>init_globals</dt> 
<dd>Initialize global variables used across MIMEDefang instance and filter.</dd> 
<dt>print_and_flush(text)</dt> 
<dd>Prints to stdout and flush buffer.</dd> 
<dt>md_openlog(tag, facility)</dt> 
<dd>Initialize e syslog object using Sys::Syslog or Unix::Syslog as appropriate.</dd> 
<dt>md_syslog(facility, msg)</dt> 
<dd>Prints a message to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) using the specified facility</dd> 
<dt>md_graphdefang_log</dt> 
<dd>This is called to log events that occur during mimedefang processing. It should be called from mimedefang-filter with appropriate event names and values. <p>Possible examples:</p> <p>&quot;md_graphdefang_log('virus',$VirusName,$filename);&quot;</p> <p>&quot;md_graphdefang_log('spam',$hits);&quot;</p> <p>&quot;md_graphdefang_log('bad_filename',$filename,$extension);&quot;</p> <p>If you need to log UTF-8 strings you can call the sub as:</p> <p>&quot;md_graphdefang_log('spam',$hits, undef, 1);&quot;</p> </dd> 
<dt>detect_and_load_perl_modules</dt> 
<dd>Automatically detect and load Perl modules needed for some features like SpamAssassin, rbl checks, zip file listing and HTML parsing.</dd> 
<dt>detect_antivirus_support</dt> 
<dd>Check if antivirus support should be loaded by looking at %Features</dd> 
<dt>init_status_tag</dt> 
<dd>Open the status file descriptor</dd> 
<dt>set_status_tag(depth, tag)</dt> 
<dd>Sets the status tag for this worker inside the multiplexor.</dd> 
<dt>push_status_tag(tag)</dt> 
<dd>Updates status tag inside multiplexor and pushes onto stack.</dd> 
<dt>pop_status_tag</dt> 
<dd>Pops previous status of stack and sets tag in multiplexor.</dd> 
<dt>percent_encode(str)</dt> 
<dd>Encode a string with unsafe chars as &quot;%XY&quot; where X and Y are hex digits.</dd> 
<dt>percent_encode_for_graphdefang(str)</dt> 
<dd>Encode a string with unsafe chars as &quot;%XY&quot; where X and Y are hex digits. <p>Quotes or spaces are not encoded but commas are encoded.</p> </dd> 
<dt>percent_decode(str)</dt> 
<dd>Decode a string previously encoded by <b>percent_encode()</b>.</dd> 
<dt>write_result_line ( $cmd, @args )</dt> 
<dd>Writes a result line to the RESULTS file. <p>$cmd should be a one-letter command for the RESULTS file</p> <p>@args are the arguments for $cmd, if any. They will be <b>percent_encode()</b>'ed before being written to the file.</p> <p>Returns 0 or 1 and an optional warning message.</p> </dd> 
<dt>signal_unchanged</dt> 
<dd>Tells mimedefang C program message has not been altered.</dd> 
<dt>signal_changed</dt> 
<dd>Tells mimedefang C program message has been altered.</dd> 
<dt>in_message_context(name)</dt> 
<dd>Returns 1 if we are processing a message; 0 otherwise.</dd> 
<dt>in_filter_wrapup(name)</dt> 
<dd>Returns 1 if we are not in filter wrapup; 0 otherwise.</dd> 
<dt>in_filter_context</dt> 
<dd>Returns 1 if we are inside filter or filter_multipart, 0 otherwise.</dd> 
<dt>in_filter_end(name)</dt> 
<dd>Returns 1 if we are inside filter_end 0 otherwise.</dd> 
<dt>send_quarantine_notifications</dt> 
<dd>Sends quarantine notification message, if anything was quarantined.</dd> 
<dt>signal_complete</dt> 
<dd>Tells mimedefang C program Perl filter has finished successfully. <p>Also mails any quarantine notifications and sender notifications.</p> </dd> 
<dt>send_mail(fromAddr, fromFull, recipient, body, deliverymode)</dt> 
<dd>Sends a mail message using Sendmail. <p>Invokes Sendmail without involving the shell, so that shell metacharacters won't cause security problems.</p> <p>Delivery mode parameter is the optional sendmail delivery mode arg (default &quot;-odd&quot;).</p> </dd> 
<dt>send_multipart_mail(fromAddr, fromName, recipient, subject, body_text, body_html, extra_headers)</dt> 
<dd>Sends a multipart mail message using Sendmail. <p>Invokes Sendmail without involving the shell, so that shell metacharacters won't cause security problems.</p> </dd> 
<dt>send_admin_mail(subject, body)</dt> 
<dd>Sends a mail message to the administrator</dd> 
<dt><b>read_commands_file()</b></dt> 
<dd>This function should only be called from &quot;filter_sender&quot; and &quot;filter_recipient&quot;. This will read the &quot;COMMANDS&quot; file (as described in <b><a href="/docs/linux/man/7-mimedefang-protocol/">mimedefang-protocol</a></b>(7)), and will fill or update the following global variables: $Sender, @Recipients, %RecipientMailers, $RelayAddr, $RealRelayAddr, $RelayHostname, $RealRelayHostname, $QueueID, $Helo, %SendmailMacros. <p>If you do not call &quot;read_commands_file&quot;, then the only information available in &quot;filter_sender&quot; and &quot;filter_recipient&quot; is that which is passed as an argument to the function.</p> </dd>
</dl> <h3>SEE ALSO</h3>
<p><b>Mail::MIMEDefang::Actions</b>(3)</p>
<p><b>Mail::MIMEDefang::Antispam</b>(3)</p>
<p><b>Mail::MIMEDefang::Antivirus</b>(3)</p>
<p><b>Mail::MIMEDefang::DKIM</b>(3)</p>
<p><b>Mail::MIMEDefang::DKIM::ARC</b>(3)</p>
<p><b>Mail::MIMEDefang::Authres</b>(3)</p>
<p><b>Mail::MIMEDefang::Mail</b>(3)</p>
<p><b>Mail::MIMEDefang::MIME</b>(3)</p>
<p><b>Mail::MIMEDefang::Net</b>(3)</p>
<p><b>Mail::MIMEDefang::RFC2822</b>(3)</p>
<p><b>Mail::MIMEDefang::Unit</b>(3)</p>
<p><b>Mail::MIMEDefang::Utils</b>(3)</p>
