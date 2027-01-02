---
title: "VUser::Google::EmailSettings(3)"
name: "vuser-google-emailsettings"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vuser-google-emailsettings/"
description: "VUser::Google::ProvisioningAPI::EmailSettings – Manage user email settings in Google Apps for Your Domain."
---

<p>VUser::Google::ProvisioningAPI::EmailSettings – Manage user email settings in Google Apps for Your Domain.</p> <h2>SYNOPSIS</h2>
<pre><code> use VUser::Google::ApiProtocol::V2_0;
 use VUser::Google::EmailSettings::V2_0;
 
 ## Create a new connection
 my $google = VUser::Google::ApiProtocol::V2_0-&gt;new(
     domain   =&gt; 'your.google-apps-domain.com',
     admin    =&gt; 'admin_user',
     password =&gt; 'admin_user password',
 );
 
 my $settings = VUser::Google::EmailSettings::V2_0-&gt;new(
     google =&gt; $google,
     user   =&gt; 'username',
 );
 
 ## Create a new label
 $settings-&gt;CreateLabel('label' =&gt; 'newLabel');
 
 ## Create a new filter
 $settings-&gt;CreateFilter(
     'from'          =&gt; 'sender@example.com',
     'label'         =&gt; 'newLabel',
     'shouldArchive' =&gt; 1,
 );
 
 ## Create a new send-as alias
 $settings-&gt;CreateSendAsAlias(
     'name'     =&gt; 'Tech Support',
     'address'  =&gt; 'support@example.com',
 );
 
 ## Update the user's web clip setting
 $settings-&gt;UpdateWebClip('enable' =&gt; 0); # Turn off
 $settings-&gt;UpdateWebClip('enable' =&gt; 1); # Turn on
 
 ## Update forwarding
 $settings-&gt;UpdateForwarding(
     'enable'    =&gt; 1,
     'forwardTo' =&gt; 'someoneelse@example.com',
     'action'    =&gt; 'KEEP',
 );
 
 ## Update POP3 settings
 $settings-&gt;UpdatePOP(
     'enable'    =&gt; 1,
     'enableFor' =&gt; 'MAIL_FROM_NOW_ON',
     'action'    =&gt; 'KEEP',
 );
 
 ## Update IMAP settings
 $settings-&gt;UpdateIMAP('enable' =&gt; 1);
 
 ## Update user's vacation message
 $settings-&gt;UpdateVacationResponder(
     'enable'   =&gt; 1,
     'subject'  =&gt; "I'm not here right now",
     'message'  =&gt; "I've lost my mind and have gone to search for it.",
     'contactsOnly' =&gt; 1,
 );
 
 ## Update the user's signature
 $settings-&gt;UpdateSignature(
     'signature' =&gt; 'Joe Cool
555-5555'
 );
 $settings-&gt;UpdateSignature('signature' =&gt; ''); # clear sig
 
 ## Update the display language
 $settings-&gt;UpdateLanguage('language' =&gt; 'en-US');
 
 ## Update the user's general settings
 $settings-&gt;UpdateGeneral('pageSize' =&gt; 50);
 
 # You can set more than one at a time
 $settings-&gt;UpdateGeneral(
     'arrows'    =&gt; 1,
     'shortcuts' =&gt; 0,
 );</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for the Email Settings API. It is not meant to be used directly. Instead see the sub class for each version of the email settings API.</p> <h2>MEMBERS</h2> <h3>Read-write members</h3>
<dl> 
<dt>base_url</dt> 
<dd>The &quot;base_url&quot; for the Email settings API calls. For example, <i>https://apps-apis.google.com/a/feeds/emailsettings/2.0/</i>.</dd> 
<dt>debug</dt> 
<dd>Turn on debugging output.</dd> 
<dt>google</dt> 
<dd>A VUser::Google::ApiProtocol object.</dd> 
<dt>user</dt> 
<dd>The user name of user to modify.</dd>
</dl> <h2>METHODS</h2>
<p>All of the calls to the Google API take a hash with the options specified by Google. The keys for the hash and what is expected are listed below. Specific versions my use different keys. In general, the keys will match the names of the attributes in the API docs. See the docs for the API version you are using for any differences.</p>
<p><b>Note:</b> Values that are &quot;true&quot;/&quot;false&quot; are set using Perl values for true and false, i.e. zero for false and anything else for true.</p> <h3>new (%defaults)</h3>
<p>Create a new EmailSettings object. Any read-write member may be set in the call to new().</p> <h3>dprint ($message)</h3>
<p>Prints $message to STDERR if &quot;debug&quot; is set to a true value.</p> <h3>CreateLabel (%options)</h3>
<p>Create a new label.</p>
<dl> 
<dt>label</dt> 
<dd>The label to create in Google Mail.</dd>
</dl> <h3>CreateFilter</h3>
<p>Create a new mail filter.</p>
<dl> 
<dt>from</dt> 
<dd>The email must come from this address in order to be filtered.</dd> 
<dt>to</dt> 
<dd>The email must be sent to this address in order to be filtered.</dd> 
<dt>subject</dt> 
<dd>A string the email must have in its subject line to be filtered.</dd> 
<dt>hasTheWord</dt> 
<dd>A string the email can have anywhere in it's subject or body.</dd> 
<dt>doesNotHaveTheWord</dt> 
<dd>A string that the email cannot have anywhere in its subject or body.</dd> 
<dt>hasAttachment</dt> 
<dd>A boolean representing whether or not the email contains an attachment.</dd> 
<dt>label</dt> 
<dd>The name of the label to apply if a message matches the specified filter criteria.</dd> 
<dt>shouldMarkAsRead</dt> 
<dd>Whether to automatically mark the message as read if it matches the specified filter criteria</dd> 
<dt>shouldArchive</dt> 
<dd>Whether to automatically move the message to &quot;Archived&quot; state if it matches the specified filter criteria.</dd>
</dl> <h3>CreateSendAsAlias</h3>
<p>Create a gmail &quot;Send-as alias.&quot;</p>
<dl> 
<dt>name</dt> 
<dd>The name that will appear in the &quot;From&quot; field for this user.</dd> 
<dt>address</dt> 
<dd>The email address that appears as the origination address for emails sent by this user.</dd> 
<dt>replyTo</dt> 
<dd><i>(Optional)</i> If set, this address will be included as the reply-to address in emails sent using the alias.</dd> 
<dt>makeDefault</dt> 
<dd><i>(Optional)</i> If set to true, this alias will be become the new default alias to send-as for this user.</dd>
</dl> <h3>UpdateWebClip</h3>
<p>Update the user's &quot;web clip&quot; setting.</p>
<dl> 
<dt>enable</dt> 
<dd>Whether to enable showing Web clips.</dd>
</dl> <h3>UpdateForwarding</h3>
<p>Update gmail forwarding settings.</p>
<dl> 
<dt>enable</dt> 
<dd>Whether to enable forwarding of incoming mail.</dd> 
<dt>forwardTo</dt> 
<dd>The email will be forwarded to this address.</dd> 
<dt>action</dt> 
<dd>What Google Mail should do with its copy of the email after forwarding it on. <p><b>Allowed values:</b> &quot;KEEP&quot; (in inbox), &quot;ARCHIVE&quot;, or &quot;DELETE&quot; (send to trash)</p> </dd>
</dl> <h3>UpdatePOP</h3>
<p>Update the user's POP3 settings.</p>
<dl> 
<dt>enable</dt> 
<dd>Whether to enable POP3 access.</dd> 
<dt>enableFor</dt> 
<dd>Whether to enable POP3 for all mail, or mail from now on. <p><b>Allowed values:</b> &quot;ALL_MAIL&quot;, &quot;MAIL_FROM_NOW_ON&quot;</p> </dd> 
<dt>action</dt> 
<dd>What Google Mail should do with its copy of the email after it is retrieved using POP. <p><b>Allowed values:</b> &quot;KEEP&quot; (in inbox), &quot;ARCHIVE&quot;, or &quot;DELETE&quot; (send to trash)</p> </dd>
</dl> <h3>UpdateIMAP</h3>
<p>Update the user's IMAP settings.</p>
<dl> 
<dt>enable</dt> 
<dd>Whether to enable IMAP access.</dd>
</dl> <h3>UpdateVactionResponder</h3>
<p>Update the user's vacation auto-responder.</p>
<dl> 
<dt>enable</dt> 
<dd>Whether to enable the vacation responder.</dd> 
<dt>subject</dt> 
<dd>The subject line of the vacation responder autoresponse.</dd> 
<dt>message</dt> 
<dd>The message body of the vacation responder autoresponse.</dd> 
<dt>contactsOnly</dt> 
<dd>Whether to only send the autoresponse to known contacts.</dd>
</dl> <h3>UpdateSignature</h3>
<p>Update the user's signature.</p>
<dl> 
<dt>signature</dt> 
<dd>The signature to be appended to outgoing messages. Set the signature to '' (the empty string) to clear the signature.</dd>
</dl> <h3>UpdateLanguage</h3>
<p>Update the display language.</p>
<dl> 
<dt>language</dt> 
<dd>Google Mail's display language. This should be a language tag defined in RFC 3066. See http://code.google.com/apis/apps/email_settings/developers_guide_protocol.html#GA_email_language_tags for a list of supported languages.</dd>
</dl> <h3>UpdateGeneral</h3>
<p>Update the user's general settings.</p>
<dl> 
<dt>pageSize</dt> 
<dd>The number of conversations to be shown per page. <p><b>Allowed values:</b> 25, 50, 100</p> </dd> 
<dt>shortcuts</dt> 
<dd>Whether to enable keyboard shortcuts.</dd> 
<dt>arrows</dt> 
<dd>Whether to display arrow-shaped personal indicators next to emails that were sent specifically to the user.</dd> 
<dt>snippets</dt> 
<dd>Whether to display snippets of messages in the inbox and when searching.</dd> 
<dt>unicode</dt> 
<dd>Whether to use UTF-8 (unicode) encoding for all outgoing messages, instead of the default text encoding.</dd>
</dl> <h2>SEE ALSO</h2>
<p>VUser::Google::EmailSettings::V2_0, VUser::Google::ApiProtocol</p>
<dl> 
<dt>Google Email Settings API</dt> 
<dd>http://code.google.com/apis/apps/email_settings/developers_guide_protocol.html</dd>
</dl> <h2>BUGS</h2>
<p>Report bugs at http://code.google.com/p/vuser/issues/list.</p> <h2>AUTHOR</h2>
<p>Randy Smith, perlstalker at vuser dot net</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
<p>If you make useful modification, kindly consider emailing then to me for inclusion in a future version of this module.</p>
