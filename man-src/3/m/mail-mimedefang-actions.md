---
title: "Mail::MIMEDefang::Actions(3)"
name: "mail-mimedefang-actions"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-actions/"
description: "Mail::MIMEDefang::Actions – actions methods for email filters"
---

<p>Mail::MIMEDefang::Actions – actions methods for email filters</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::Actions are a set of methods that can be called from <i>mimedefang-filter</i> to accept or reject the email message.</p> <h2>METHODS</h2>
<dl> 
<dt>action_rebuild</dt> 
<dd>Sets a flag telling MIMEDefang to rebuild message even if it is unchanged.</dd> 
<dt>action_add_entity</dt> 
<dd>Makes a note to add a part to the message. Parts are *actually* added at the end, which lets us correctly handle non-multipart messages or multipart/foo where &quot;foo&quot; != &quot;mixed&quot;. Sets the rebuild flag.</dd> 
<dt>action_add_part</dt> 
<dd>Makes a note to add a part to the message. Parts are *actually* added at the end, which lets us correctly handle non-multipart messages or multipart/foo where &quot;foo&quot; != &quot;mixed&quot;. Sets the rebuild flag.</dd> 
<dt>process_added_parts</dt> 
<dd>Actually adds requested parts to entity. Ensures that entity is of type multipart/mixed.</dd> 
<dt>action_insert_header</dt> 
<dd>Makes a note for milter to insert a header in the message in the specified position. May not be supported on all versions of Sendmail; on unsupported versions, the C milter falls back to action_add_header.</dd> 
<dt>action_add_header</dt> 
<dd>Makes a note for milter to add a header to the message.</dd> 
<dt>action_change_header</dt> 
<dd>Makes a note for milter to change a header in the message.</dd> 
<dt>action_delete_header</dt> 
<dd>Makes a note for milter to delete a header in the message.</dd> 
<dt>action_delete_all_headers</dt> 
<dd>Makes a note for milter to delete all instances of header.</dd> 
<dt>action_accept</dt> 
<dd>Makes a note for milter to accept the current part.</dd> 
<dt>action_accept_with_warning</dt> 
<dd>Makes a note for milter to accept the current part, but add a warning to the message.</dd> 
<dt>message_rejected</dt> 
<dd>Method that returns True if message has been rejected (with action_bounce or action_tempfail), false otherwise.</dd> 
<dt>action_drop</dt> 
<dd>Makes a note for milter to drop the current part without any warning.</dd> 
<dt>action_drop_with_warning</dt> 
<dd>Makes a note for milter to drop the current part and add a warning to the message.</dd> 
<dt>action_replace_with_warning</dt> 
<dd>Makes a note for milter to drop the current part and replace it with a warning.</dd> 
<dt>action_defang</dt> 
<dd>Makes a note for milter to defang the current part by changing its name, filename and possibly MIME type.</dd> 
<dt>action_external_filter</dt> 
<dd>Pipes the part through the UNIX command $cmd, and replaces the part with the result of running the filter.</dd> 
<dt>action_quarantine</dt> 
<dd>Makes a note for milter to drop the current part, emails the MIMEDefang administrator a notification, and quarantines the part in the quarantine directory.</dd> 
<dt>action_sm_quarantine</dt> 
<dd>Asks Sendmail to quarantine message in mqueue using Sendmail's smfi_quarantine facility.</dd> 
<dt>get_quarantine_dir</dt> 
<dd>Method that returns the configured quarantine directory.</dd> 
<dt>action_greylist($dbh, $sender, $recipient, $ip, $min_retry, $max_retry)</dt> 
<dd>$dbh is a DBI handle connected to the greylist database. $dbh object should be initialized in filter_initialize sub. $min_delay and $max_delay are the minimum and maximum retry delays respectively, those parameters are optional (default values are 300 and 14400 seconds). If an SMTP client tries to deliver email faster, it will continue to be greylisted. $ip, $sender and $recipient are used to identify a unique connection. If it waits longer, it will begin the greylisting test from scratch. $ip is the IP address of the connecting SMTP client, to greylist an entire subnet you can pass the subnet instead. In &quot;filter_cleanup&quot; sub, the database connection should be closed. <p>Returns &quot;tempfail&quot; if a new sender sends the email from a new ip address, &quot;continue&quot; if the email is allowed to pass or &quot;reject&quot; if the email has been greylisted for too much time.</p> </dd> 
<dt>action_quarantine_entire_message</dt> 
<dd>Method that puts a copy of the entire message in the quarantine directory.</dd> 
<dt>action_bounce</dt> 
<dd>Method that Causes the SMTP transaction to fail with an SMTP 554 failure code and the specified reply text. If code or DSN are omitted or invalid, use 554 and 5.7.1.</dd> 
<dt>action_discard</dt> 
<dd>Method that causes the entire message to be silently discarded without notifying anyone.</dd> 
<dt>action_notify_sender</dt> 
<dd>Method that sends an email to the sender containing the $msg.</dd> 
<dt>action_notify_administrator</dt> 
<dd>Method that sends an email to MIMEDefang administrator containing the $msg.</dd> 
<dt>action_tempfail</dt> 
<dd>Method that sends a temporary failure with a 4.x.x SMTP code. If code or DSN are omitted or invalid, use 451 and 4.3.0.</dd> 
<dt>add_recipient</dt> 
<dd>Signals to MIMEDefang to add a recipient to the envelope.</dd> 
<dt>delete_recipient</dt> 
<dd>Signals to MIMEDefang to delete a recipient from the envelope.</dd> 
<dt>change_sender</dt> 
<dd>Signals to MIMEDefang to change the envelope sender.</dd> 
<dt>action_replace_with_url</dt> 
<dd>Method that places the part in doc_root/{sha1_of_part}.ext and replaces it with a text/plain part giving the URL for pickup.</dd>
</dl>
