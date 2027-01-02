---
title: "CiderWebmail::Model::IMAPClient(3)"
name: "ciderwebmail-model-imapclient"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-model-imapclient/"
description: "CiderWebmail::Model::IMAPClient – Catalyst Model"
---

<p>CiderWebmail::Model::IMAPClient – Catalyst Model</p> <h2>DESCRIPTION</h2>
<p>Interface to the IMAP Server</p>
<p>You should *really* read rfc3501 if you want to use this.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>creates a new CiderWebmail::Model::IMAPClient</p> <h3><b>_die_on_error()</b></h3>
<p>die if the last IMAP command sent to the server caused an error this sould be called after every command sent to the imap server.</p> <h3>disconnect</h3>
<p>disconnect from IMAP Server, if connected</p> <h3><b>separator()</b></h3>
<p>Returnes the folder separator</p> <h3><b>folder_tree()</b></h3>
<p>Return all folders as hash-tree.</p> <h3>folder_sort</h3>
<p>custom sort for folders always put INBOX on top</p> <h3>select({ mailbox =&gt; $mailbox })</h3>
<p>selects a folder</p> <h3>message_count({ mailbox =&gt; $mailbox })</h3>
<p>returnes the number of messages in a mailbox</p> <h3>unseen_count({ mailbox =&gt; $mailbox })</h3>
<p>returnes the number of unseen messages in a mailbox</p> <h3>check_sort($sort)</h3>
<p>Checks if the given sort criteria is valid.</p> <h3>get_folder_uids({ mailbox =&gt; $mailbox, sort =&gt; $sort, range =&gt; $range })</h3>
<p>Returns a MessageSet object representing all UIDs in a mailbox The range option accepts a range of UIDs (for example 1:100 or 1:*), if you specify a range containing '*' the last (highest UID) message will always be returned.</p> <h3>get_headers_hash({ uids =&gt; [qw/ 1 .. 10 /], sort =&gt; [qw/ date /], headers =&gt; [qw/ date subject /], mailbox =&gt; 'INBOX' })</h3>
<p>returnes a array of hashes for messages in a mailbox</p>
<ul> <li>uids (arrayref): a list of uids (as described in RFC2060) to fetch</li> <li>sort (arrayref): sort criteria (as described in RFC2060). for example: [ qw/ date / ] will sort by date, [ qw/ reverse date / ] will sort by reverse date</li> <li>headers (arrayref, required): a list of mail-headers to fetch.</li> <li>mailbox (required)</li>
</ul> <h3><b>search()</b></h3>
<p>searches a mailbox returns a arrayref containing a list of UIDs</p> <h3>all_headers({ mailbox =&gt; $mailbox, uid =&gt; $uid })</h3>
<p>fetch all headers for a message and updates the local headercache</p> <h3>get_headers({ mailbox =&gt; $mailbox })</h3>
<p>fetch headers for a single message from the server or (if available) the local headercache</p> <h3>mark_read({ mailbox =&gt; $mailbox, uid =&gt; $uid })</h3>
<p>mark a messages as read</p> <h3>mark_answered({ mailbox =&gt; $mailbox, uid =&gt; $uid })</h3>
<p>mark a message as answered</p> <h3>toggle_important({ mailbox =&gt; $mailbox, uid =&gt; $uid })</h3>
<p>toggle the important/flagged IMAP flag. returnes 'flagged' if the flag is now set, otherwise returnes undef.</p> <h3>get_flags({ mailbox =&gt; $mailbox, uid =&gt; $uid })</h3>
<p>fetches the flags of a message, returnes a hashref with the lowercased flag names as keys</p> <h3>bodypart_as_string({ mailbox =&gt; $mailbox, uid =&gt; $uid, parts =&gt; [ $part ] })</h3>
<p>fetches body part(s) of a message - part IDs according to the bodystructure of the message</p> <h3>get_bodystructure({ mailbox =&gt; $mailbox, uid =&gt; $uid })</h3>
<p>fetches bodystructure of a message. returns a Mail::IMAPClient::BodyStructure object - this might change when we parse this into something more usefull</p> <h3>message_as_string({ mailbox =&gt; $mailbox, uid =&gt; $uid })</h3>
<p>return a full message body as string</p> <h3>delete_messages({ mailbox =&gt; $mailbox, uid =&gt; $uid })</h3>
<p>delete message(s) form the server and expunge the mailbox</p> <h3>append_message({ mailbox =&gt; $mailbox, message_text =&gt; $message_text })</h3>
<p>low level method to append an RFC822-formatted message to a mailbox</p> <h3>move_message({ mailbox =&gt; $mailbox, target_mailbox =&gt; $target_mailbox, uid =&gt; $uid })</h3>
<p>Move a message to another mailbox</p> <h3>create_mailbox({ mailbox =&gt; $mailbox, name =&gt; $name })</h3>
<p>Create a subfolder</p> <h3>delete_mailbox({ mailbox =&gt; $mailbox })</h3>
<p>Delete a complete folder</p> <h3>get_quotas({ mailbox =&gt; $mailbox })</h3>
<p>Get a list of quotaroots that apply to the specified mailbox</p> <h2>AUTHOR</h2>
<p>Stefan Seifert and Mathias Reitinger &lt;mathias.reitinger@loop0.org&gt;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
