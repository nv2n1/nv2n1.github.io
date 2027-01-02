---
title: "Debbugs::CGI::Bugreport(3)"
name: "debbugs-cgi-bugreport"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-cgi-bugreport/"
description: "Debbugs::CGI::Bugreport – specific routines for the bugreport cgi script"
---

<p>Debbugs::CGI::Bugreport -- specific routines for the bugreport cgi script</p>   <h2>BUGS</h2>
<p>None known.</p> <h3>display_entity</h3>
<pre>     display_entity(entity      =&gt; $entity,
                    bug_num     =&gt; $ref,
                    outer       =&gt; 1,
                    msg_num     =&gt; $msg_num,
                    attachments =&gt; \@attachments,
                    output      =&gt; \$output);
</pre>
<dl> 
<dt>entity -- MIME::Parser entity</dt> 
 
<dt>bug_num -- Bug number</dt> 
 
<dt>outer -- Whether this is the outer entity; defaults to 1</dt> 
 
<dt>msg_num -- message number in the log</dt> 
 
<dt>attachments -- arrayref of attachments</dt> 
 
<dt>output -- scalar reference for output</dt> 

</dl> <h3>handle_email_message</h3>
<pre>     handle_email_message($record-&gt;{text},
                          ref        =&gt; $bug_number,
                          msg_num =&gt; $msg_number,
                         );
</pre>
<p>Returns a decoded e-mail message and displays entities/attachments as appropriate.</p> <h3>handle_record</h3>
<pre>     push @log, handle_record($record,$ref,$msg_num);
</pre>
<p>Deals with a record in a bug log as returned by Debbugs::Log::read_log_records; returns the log information that should be output to the browser.</p>
