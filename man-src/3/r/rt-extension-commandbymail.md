---
title: "RT::Extension::CommandByMail(3)"
name: "rt-extension-commandbymail"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-extension-commandbymail/"
description: "RT::Extension::CommandByMail – Change ticket metadata via email"
---

<p>RT::Extension::CommandByMail – Change ticket metadata via email</p> <h2>RT VERSION</h2>
<p>Works with RT 4.0, 4.2, 4.4, 5.0</p> <h2>SYNOPSIS</h2>
<pre><code>    (Send email with content that looks like the following.)
    Status: stalled
    Subject: change subject
    AddAdminCc: boss@example.com
    AddCc: dev1@example.com
    AddCc: dev2@example.com
    The comment/reply text goes here</code></pre><h2>IMPORTANT</h2>
<p>For users of versions of this extension prior to 3.0: Please note that now you will not receive an unknown command error email for unknown commands. There will be a warning in the logs whenever an unknown command is encountered. A setting was added to restore the previous behavior. See the setting $CommandByMailErrorOnUnknown under &quot;Configuration&quot; for more information.</p> <h2>INSTALLATION</h2>
<dl> 
<dt>&quot;perl Makefile.PL&quot;</dt> 
 
<dt>&quot;make&quot;</dt> 
 
<dt>&quot;make install&quot;</dt> 
<dd>May need root permissions</dd> 
<dt>Edit your <i>/opt/rt5/etc/RT_SiteConfig.pm</i></dt> 
<dd>If you are using RT 4.2 or greater, add this line:  <pre>    Plugin('RT::Extension::CommandByMail');
    </pre> <p>For RT 4.0, add this line:</p>  <pre>    Set(@Plugins, qw(RT::Extension::CommandByMail));
    </pre> <p>or add &quot;RT::Extension::CommandByMail&quot; to your existing @Plugins line.</p> <p>For RT 4.2 or older, also add &quot;Filter::TakeAction&quot; to your @MailPlugins configuration, as follows:</p>  <pre>    Set(@MailPlugins, qw(Auth::MailFrom Filter::TakeAction));
    </pre> <p>For RT 4.4 or newer, the plugin code is in &quot;Action::CommandByMail&quot;, so add this:</p>  <pre>    Set(@MailPlugins, qw(Auth::MailFrom Action::CommandByMail));
    </pre> <p>Be sure to include &quot;Auth::MailFrom&quot; in the list as well.</p> <p><b>Note:</b> The plugin name has changed for RT 4.4, so after upgrading you must also update your &quot;RT_SiteConfig.pm&quot; file to change &quot;Filter::TakeAction&quot; to the new &quot;Action::CommandByMail&quot;.</p> </dd> 
<dt>Patch RT</dt> 
<dd>For RT 4.4.0, apply the included patch:  <pre>    cd /opt/rt4  # Your location may be different
    patch -p1 &lt; /download/dir/RT-Extension-CommandByMail/etc/handle_action_pass_currentuser.patch
    </pre> </dd> 
<dt>Restart your webserver</dt> 

</dl> <h2>CONFIGURATION</h2>
<p>In addition to adding the configuration above to activate the extension in RT, the following options are available.</p> <h3>$CommandByMailGroup</h3>
<p>You may set a $CommandByMailGroup to a particular group ID in RT_SiteConfig. If set, only members of this group may perform commands by mail.</p> <h3>$CommandByMailHeader</h3>
<p>You may set this configuration value to the name of a header to examine as well. For example:</p>

<pre>    Set($CommandByMailHeader, &quot;X-RT-Command&quot;);
</pre> <h3>$CommandByMailOnlyHeaders</h3>
<p>If set, the body will not be examined, only the header defined by the previous configuration option.</p> <h3>$CommandByMailErrorOnUnknown</h3>
<p>Prior to 2.02, this extension throws an error if it finds an unknown command. This is no longer the case. Setting this option will restore that legacy behavior.</p> <h2>CAVEATS</h2>
<p>This extension is incompatible with &quot;UnsafeEmailCommands&quot; RT option.</p> <h2>DESCRIPTION</h2>
<p>This extension allows you to manage ticket metadata via email. You may put commands into the beginning of an email, and the extension will apply them. The list of commands is detailed below.</p>
<p><b>CAVEAT:</b> commands are line oriented, so you can't expand to multiple lines for each command, i.e. values can't contains new lines. The module also currently expects and parses text, not HTML.</p> <h3>FORMAT</h3>
<p>This extension parses the body, and optionally a header, in incoming messages for commands to update ticket metadata. The format of commands is:</p>

<pre>    Command: value
    Command: value
    ...
</pre>
<p>You can find list of &quot;COMMANDS&quot; below.</p>
<p>Some commands (like Status, Queue and other) can be used only once. Commands that manage lists can be used multiple times, for example link, custom fields and watchers commands. Also, the latter can be used with &quot;Add&quot; and &quot;Del&quot; prefixes to add/delete values from the current list of the ticket you reply to or comment on.</p> <h3>COMMANDS</h3>
<p><i>Basic</i></p>
<dl> 
<dt>Queue: &lt;name&gt;</dt> 
<dd>Set new queue for the ticket</dd> 
<dt>Subject: &lt;string&gt;</dt> 
<dd>Set new subject to the given string</dd> 
<dt>Status: &lt;status&gt;</dt> 
<dd>Set new status, one of new, open, stalled, resolved, rejected or deleted</dd> 
<dt>Owner: &lt;username&gt;</dt> 
<dd>Set new owner using the given username</dd> 
<dt>Priority: &lt;#&gt;</dt> 
<dd>Set new priority to the given value</dd> 
<dt>FinalPriority: &lt;#&gt;</dt> 
<dd>Set new final priority to the given value</dd>
</dl>
<p><i>Dates</i></p>
<p>Set new date/timestamp, or 0 to unset:</p>

<pre>    Due: &lt;new timestamp&gt;
    Starts: &lt;new timestamp&gt;
    Started: &lt;new timestamp&gt;
</pre>
<p><i>Time</i></p>
<p>Set new times to the given value in minutes. Note that on correspond/comment <b>&quot;TimeWorked&quot;</b><b> add time</b> to the current value.</p>

<pre>    TimeWorked: &lt;minutes&gt;
    TimeEstimated: &lt;minutes&gt;
    TimeLeft: &lt;minutes&gt;
</pre>
<p><i>Watchers</i></p>
<p>Manage watchers: requestors, ccs and admin ccs. This commands can be used several times and/or with &quot;Add&quot; and &quot;Del&quot; prefixes, for example &quot;Requestor&quot; command set requestor(s) and the current requestors would be deleted, but &quot;AddRequestor&quot; command adds to the current list.</p>

<pre>    Requestor: &lt;address&gt; Set requestor(s) using the email address
    AddRequestor: &lt;address&gt; Add new requestor using the email address
    DelRequestor: &lt;address&gt; Remove email address as requestor
    Cc: &lt;address&gt; Set Cc watcher(s) using the email address
    AddCc: &lt;address&gt; Add new Cc watcher using the email address
    DelCc: &lt;address&gt; Remove email address as Cc watcher
    AdminCc: &lt;address&gt; Set AdminCc watcher(s) using the email address
    AddAdminCc: &lt;address&gt; Add new AdminCc watcher using the email address
    DelAdminCc: &lt;address&gt; Remove email address as AdminCc watcher
</pre>
<p><i>Links</i></p>
<p>Manage links. These commands are also could be used several times in one message.</p>

<pre>    DependsOn: &lt;ticket id&gt;
    DependedOnBy: &lt;ticket id&gt;
    RefersTo: &lt;ticket id&gt;
    ReferredToBy: &lt;ticket id&gt;
    Members: &lt;ticket id&gt;
    MemberOf: &lt;ticket id&gt;
</pre>
<p><i>Custom field values</i></p>
<p>Manage custom field values. Could be used multiple times. (The curly braces are literal.)</p>

<pre>    CustomField.{&lt;CFName&gt;}: &lt;custom field value&gt;
    AddCustomField.{&lt;CFName&gt;}: &lt;custom field value&gt;
    DelCustomField.{&lt;CFName&gt;}: &lt;custom field value&gt;
</pre>
<p>Short forms:</p>

<pre>    CF.{&lt;CFName&gt;}: &lt;custom field value&gt;
    AddCF.{&lt;CFName&gt;}: &lt;custom field value&gt;
    DelCF.{&lt;CFName&gt;}: &lt;custom field value&gt;
</pre>
<p><i>Transaction Custom field values</i></p>
<p>Manage custom field values of transactions. Could be used multiple times. (The curly braces are literal.)</p>

<pre>    TransactionCustomField.{&lt;CFName&gt;}: &lt;custom field value&gt;
</pre>
<p>Short forms:</p>

<pre>    TxnCustomField.{&lt;CFName&gt;}: &lt;custom field value&gt;
    TransactionCF.{&lt;CFName&gt;}: &lt;custom field value&gt;
    TxnCF.{&lt;CFName&gt;}: &lt;custom field value&gt;
</pre> <h2>SECURITY</h2>
<p>This extension has no extended auth system; so all security issues that apply to the RT in general also apply to the extension.</p> <h2>METHODS</h2> <h3>ProcessCommands</h3>
<p>This method provides the main email processing functionality. It supports both RT 4.2 and earlier and 4.4 and later. To do this, the return hashes contain some values used by 4.2 code and some used by 4.4. The return values coexist and unused values are ignored by the different versions.</p>
<p>For 4.4, returning &quot;{ DeferToRT =&gt; 1 }&quot; invokes the normal RT mail processing flow. This allows CommandByMail to pass on processing an email message for cases like a user not being a member of &quot;CommandByMailGroup&quot;.</p> <h3>ParseCcAddressesFromHead HASH</h3>
<p>Takes a hash containing QueueObj, Head and CurrentUser objects. Returns a list of all email addresses in the To and Cc headers b&lt;except&gt; the current Queue's email addresses, the CurrentUser's email address and anything that the configuration sub RT::IsRTAddress matches.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>BUGS</h2>
<p>All bugs should be reported via email to</p>

<pre>    L&lt;bug-RT-Extension-CommandByMail@rt.cpan.org|mailto:bug-RT-Extension-CommandByMail@rt.cpan.org&gt;
</pre>
<p>or via the web at</p>

<pre>    L&lt;rt.cpan.org|http://rt.cpan.org/Public/Dist/Display.html?Name=RT-Extension-CommandByMail&gt;.
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is Copyright (c) 2014-2020 by Best Practical Solutions</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
