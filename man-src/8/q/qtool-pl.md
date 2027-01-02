---
title: "qtool.pl(8)"
name: "qtool-pl"
section: "8"
letter: "q"
url: "/docs/linux/man/8-qtool-pl/"
description: "qtool – manipulate sendmail queues"
---

<p>qtool – manipulate sendmail queues</p> <h2>SYNOPSIS</h2>
<p>qtool.pl [options] target_directory source [source ...]</p><p>qtool.pl [-Q][-d|-b] [options] source [source ...]</p><h2>DESCRIPTION</h2>
<p><b>Qtool</b> moves the queue files used by sendmail between queues. It uses the same locking mechanism as sendmail so can be safely used while sendmail is running. However, it should not be used when queue groups have been configured to move queue files into directories to which they do not belong according to the queue group selections made in the sendmail.cf file. Unless you are absolutely sure you do not interfere with the queue group selection mechanism, do not move queue files around.</p>
<p>With no options, <b>qtool</b> will move any queue files as specified by <i>source</i> into <i>target_directory</i>. <i>Source</i> can be either an individual queue control file, a queue file id, or a queue directory.</p>
<p>If the -d option is specified, qtool will delete the messages specified by source instead of moving them.</p>
<p>If the -b option is specified, the selected messages will be bounced by running sendmail with the -OTimeout.queuereturn=now option.</p> <h3>Options</h3>
<dl> 
<dt><b>-b</b></dt> 
<dd>Bounce all of the messages specified by source. The messages will be bounced immediately. No attempt will be made to deliver the messages.</dd> 
<dt><b>-C</b> configfile</dt> 
<dd>Specify the sendmail config file. Defaults to /etc/mail/sendmail.cf.</dd> 
<dt><b>-d</b></dt> 
<dd>Delete all of the messages specified by source.</dd> 
<dt><b>-e</b> <i>perl_expression</i></dt> 
<dd>Evaluate <i>perl_expression</i> for each queue file as specified by <i>source</i>. If <i>perl_expression</i> evaluates to true, then that queue file is moved. See below for more detail on <i>perl_expression</i>.</dd> 
<dt><b>-Q</b></dt> 
<dd>Operate on quarantined items (queue control file begins with hf instead of qf).</dd> 
<dt><b>-s</b> <i>seconds</i></dt> 
<dd>Move only the queue files specified by <i>source</i> that have a modification time older than <i>seconds</i>.</dd>
</dl> <h3>Perl Expressions</h3>
<p>You can use any valid perl expression. Inside the expression you have access to a hash that contains many of the fields in the control file as well as some other data about that queued message. The hash is called <i>%msg</i>. If a field has multiple values (e.g. 'Recipient'), it will be returned as an array, otherwise it will be returned as a scalar. Through <i>%msg</i>, you can access the following variables:</p>
<dl> 
<dt><b>auth</b></dt> 
<dd>AUTH= parameter.</dd> 
<dt><b>body_type</b></dt> 
<dd>Body type (<b>8BITMIME</b>, <b>7BIT</b>, or undefined).</dd> 
<dt><b>body_last_mod_time</b></dt> 
<dd>The last time the body was modified since the epoch in seconds.</dd> 
<dt><b>body_size</b></dt> 
<dd>The size of the body file in bytes.</dd> 
<dt><b>content-length</b></dt> 
<dd>Content-Length: header value (Solaris sendmail only).</dd> 
<dt><b>controlling_user</b></dt> 
<dd>The controlling user.</dd> 
<dt><b>control_last_mod_time</b></dt> 
<dd>The last time the control file was modified since the epoch in seconds.</dd> 
<dt><b>control_size</b></dt> 
<dd>The size of the control file in bytes.</dd> 
<dt><b>creation_time</b></dt> 
<dd>The time when the control file was created.</dd> 
<dt><b>data_file_name</b></dt> 
<dd>The data file name (deprecated).</dd> 
<dt><b>deliver_by</b></dt> 
<dd>Deliver by flag and deadline for DELIVERBY ESMTP extension.</dd> 
<dt><b>envid</b></dt> 
<dd>Original envelope id form ESMTP.</dd> 
<dt><b>error_recipient</b></dt> 
<dd>The error recipient (deprecated).</dd> 
<dt><b>final_recipient</b></dt> 
<dd>Final recipient (for DSNs).</dd> 
<dt><b>flags</b></dt> 
<dd>Array of characters that can be the following values:</dd>
</dl> <dl> 
<dt>w</dt> 
<dd>warning message has been sent</dd> 
<dt>r</dt> 
<dd>This is an error response or DSN</dd> 
<dt>8</dt> 
<dd>has 8 bit data in body</dd> 
<dt>b</dt> 
<dd>delete Bcc: headers</dd> 
<dt>d</dt> 
<dd>envelope has DSN RET= parameter</dd> 
<dt>n</dt> 
<dd>don't return body</dd>
</dl> <dl> 
<dt><b>headers</b></dt> 
<dd>This is a Perl hash where the keys are rfc822 field names and the values are rfc822 field values. If a field has only one value it will be returned as a string. If a field has more than one value (e.g. 'Received') it will be returned as a list of strings.</dd> 
<dt><b>inode_number</b></dt> 
<dd>The inode number for the data (body) file.</dd> 
<dt><b>next_delivery_time</b></dt> 
<dd>Earliest time of next delivery attempt.</dd> 
<dt><b>num_delivery_attempts</b></dt> 
<dd>Number of delivery attempts that have been made.</dd> 
<dt><b>macro</b></dt> 
<dd>Defined macro.</dd> 
<dt><b>message</b></dt> 
<dd>Envelope status message.</dd> 
<dt><b>original_recipient</b></dt> 
<dd>Original recipient (ORCPT= parameter).</dd> 
<dt><b>priority</b></dt> 
<dd>Adjusted priority of message.</dd> 
<dt><b>quarantine_reason</b></dt> 
<dd>Quarantine reason for quarantined (held) envelopes.</dd> 
<dt><b>recipient</b></dt> 
<dd>Array of character flags followed by colon and recipient name. Flags:</dd>
</dl> <dl> 
<dt>N</dt> 
<dd>Has NOTIFY= parameter.</dd> 
<dt>S</dt> 
<dd>Success DSN requested.</dd> 
<dt>F</dt> 
<dd>Failure DSN requested.</dd> 
<dt>D</dt> 
<dd>Delay DSN requested.</dd> 
<dt>P</dt> 
<dd>Primary address (not the result of alias/forward expansion).</dd>
</dl> <dl> 
<dt><b>sender</b></dt> 
<dd>Sender</dd> 
<dt><b>version</b></dt> 
<dd>Version of control file.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>qtool.pl q2 q1</b></dt> 
<dd>Moves all of the queue files in queue q1 to queue q2.</dd> 
<dt><b>qtool.pl q2 q1/d6CLQh100847</b></dt> 
<dd>Moves the message with id d6CLQh100847 in queue q1 to queue q2.</dd> 
<dt><b>qtool.pl q2 q1/qfd6CLQh100847</b></dt> 
<dd>Moves the message with id d6CLQh100847 in queue q1 to queue q2.</dd> 
<dt><b>qtool.pl -e '$msg{num_delivery_attempts} == 3' /q2 /q1</b></dt> 
<dd>Moves all of the queue files that have had three attempted deliveries from queue q1 to queue q2.</dd>
</dl> <h2>BUGS</h2>
<p>In sendmail 8.12, it is possible for a message's queue and data files (df) to be stored in different queues. In this situation, you must give qtool the pathname of the queue file, not of the data file (df). To be safe, never feed qtool the pathname of a data file (df).</p> <h2>SEE ALSO</h2>
<p>sendmail(8)</p> <h2>HISTORY</h2>
<p>The <b>qtool</b> command appeared in sendmail 8.10.</p>
