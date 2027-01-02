---
title: "RT::Extension::SMSNotify(3)"
name: "rt-extension-smsnotify"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-extension-smsnotify/"
description: "RT::Extension::SMSNotify – Send SMS notifications from RT via SMS::Send"
---

<p>RT::Extension::SMSNotify – Send SMS notifications from RT via SMS::Send</p> <h2>SYNOPSIS</h2>
<p>You don't generally use this module directly from your own code, it's an RT extension. See "CONFIGURATION"</p><h2>DESCRIPTION</h2>
<p>Use RT::Extension::SMSNotify to send text message notifications to mobile phones when events occur in RT, or via RT Crontool to do time-based alerting for things like SLA warnings.</p>
<p>Useful in conjunction with the RT::Extension::SLA module.</p>
<p>SMSes are sent using the SMS::Send module; this has been tested with SMS::Send::RedOxygen. You will need an SMS::Send driver module installed to use the SMSNotify extension. Writing them is easy if you can't find one for your provider.</p>
<p><b>Most SMS providers only offer asynchronous non-guaranteed delivery</b> and there's no provision for asynchronous delivery status notification in the SMS::Send API. If a text message isn't immediately rejected by the provider this plugin will report that the message was dispatched successfully. SMSNotify can make no guarantees about whether the message was delivered. If you need reliable, guaranteed-delivery messaging you should look elsewhere - but remember that no message is truly received until a human has read and acknowledged it.</p>
<p>If SMSes fail to send the resulting exception is reported to the address by default. You can provide your own error reporting function to override it; see CONFIGURATION below.</p> <h2>INSTALLATION</h2>
<p>Install RT::Extension::SMSNotify using CPAN or using the usual:</p>

<pre>  perl Makefile.PL
  make
  sudo make install
</pre>
<p>process.</p>
<p>This extension can optionally install some scrip actions in your RT database. If you do not install them, you can't create scrips via the RT web UI, but you can still use &quot;RT::Action::SMSNotify&quot; via &quot;rt-crontool&quot; etc. You can add scrip actions manually if you prefer, or run:</p>

<pre>  make initdb
</pre>
<p>as a user that has read permission to your &quot;RT_SiteConfig.pm&quot;. <b>Do not run</b> <b></b><b>&quot;make initdb&quot;</b><b> multiple times; this will result in duplicate entries in your RT</b> <b>database</b>. If you have created duplicates you can carefully delete the duplicates manually. Alternately, delete all scrips that use the actions then delete them all from your database's &quot;scripactions&quot; table with something like:</p>

<pre>    DELETE FROM scripactions WHERE name LIKE '[SMSNotify]%';
</pre>
<p>and add them back in by running &quot;make initdb&quot; <i>once</i>.</p> <h2>CONFIGURATION</h2>
<pre> # Add the plugin to your RT_SiteConfig.pm's plugin list. (Append to any existing
 # @Plugins setting rather than adding a new one).
 Set(@Plugins, qw(RT::Extension::SMSNotify));
 # In RT_SiteConfig.pm, add entries for your SMS::Send provider and its setup
 # argument hash, eg:
 
 Set($SMSNotifyProvider, 'RedOxygen');
 Set($SMSNotifyArguments, {
        _accountid  =&gt; 'XXXXXXXXXXX'
        _email      =&gt; 'xxxxx@xxxxxxxxxxxxxxx',
        _password   =&gt; 'xxxxxxxx'
 });
 
 # Then use RT-crontool to invoke the action or register it in the RT DB and use
 # it in scrips.
</pre> <h3>$SMSNotifyProvider</h3>
<p>The $SMSNotifyProvider parameter must be set to the name of an installed &quot;SMS::Send&quot; module as a string, without the &quot;SMS::Send&quot; qualifier. For example, to use SMS::Send::RedOxygen you'd use:</p>

<pre>  Set($SMSNotifyProvider, 'RedOxygen');
</pre> <h3>$SMSNotifyArguments</h3>
<p>The $SMSNotifyArguments parameter must be set to a hash reference with the parameters the SMS:Send driver expects. The exact parameters will vary from driver to driver. The sample given in &quot;CONFIGURATION&quot; shows settings for &quot;SMS::Send::RedSMS&quot;.</p> <h3>$SMSNotifyGetPhoneForUserFn</h3>
<p>This config-overridable method is useful for filtering users to limit the recipients of a message. For example, you might want to return a user's phone number only when their local time is between 08:00 and 17:00.</p>
<p>If set, this variable must be either a function reference or a string that names a module with a function named GetPhoneForUser. In either case the variable is set in RT_SiteConfig.pm.</p>
<p>If defined this function must take an RT::User as the 1st argument and returns a phone number as a string. The default implementation looks up the RT::User's PagerPhone attribute, which is shown as Pager in the RT UI, but you can replace this with an LDAP query or whatever you want.</p>
<p>Two additional arguments are passed: the Ticket being operated on or undef if no ticket, and a user-defined hint extracted from the action argument if found as documented in SMS::Action::SMSNotify.</p>
<p>Return undef or the empty string if no phone number exists for a user. More than one phone number may be returned by returning an array (not an arrayref); all of them will be notified.</p>
<p>To set it as an anonymous function reference:</p>

<pre>  Set($SMSNotifyGetPhoneForUserFn, sub {
    my ($user, $ticket, $hint) = @_;
    return $user-&gt;PagerPhone;
  });
</pre>
<p>Alternately and preferably if the above code were put in a function named GetPhoneForUser in a module named 'My::Module' with a matching 'package' declaration the configuration would be:</p>

<pre>  Set($SMSNotifyGetPhoneForUserFn, 'My::Module');
</pre>
<p>Note that this method has full access to the RT system so write it carefully and don't trust user-supplied code.</p> <h3>$SMSNotifyErrorAlertFn</h3>
<p>This config-overridable method lets you change this extension's error reporting for when SMSes fail to send. You might want this if you're using a pre-paid service and want to alert when you're out of credit, for example.</p>
<p>It works like $SMSNotifyGetPhoneForUserFn in that it can be set to a function reference or to the string name of a module with a function named 'ErrorAlert'.</p>
<p>The function (whether in a module or a func ref) must accept four arguments:</p>
<p>* The SMS::Send result code (non-zero) * The SMS::Send error message * The destination phone number * The destination RT::User or undef if none</p>
<p>The default implementation sends an email to the rt owner address.</p> <h3>Use with rt-crontool</h3>
<p>This is an example of RT::Extension::SMSNotify use with rt-crontool in /etc/crontab format. The example presumes the existence of a template named 'SLA Alert SMS' and assumes that your local RT user is named 'requesttracker4'. There must be a user in the RT database with 'gecos' set to the local RT user Cron uses. The action argument specifies that notifications should be sent to all ticket AdminCc users/groups and queue AdminCc watchers. Action arguments are documented in RT::Action::SMSNotify.</p>
<p>The search filter is a TicketSQL expression. You can use the RT query builder to generate TicketSQL, but it's very limited so you will usually want to write your own. You can test it by pasting it into the Advanced search in RT. This search sends SMSes for any ticket with a due date set that's due 24-25 mins, 11-12 mins, or 3-5 mins from now. Since it runs every minute (&quot;*/1&quot;; could just be written as &quot;*&quot;) this will generate one message for each of the first time ranges and two for the 2nd.</p>
<p>The crontab entry:</p>

<pre>  */1 * *   *   *   requesttracker4   rt-crontool --transaction last --search RT::Search::FromSQL --search-arg &quot;(Status='new' OR Status='open') AND (Due &gt; 'Jan 1, 1970') AND ((Due &lt; '25 minutes' AND Due &gt;= '24 minutes') OR (Due &lt; '12 minutes' AND Due &gt;= '11 minutes') OR (Due &lt; '5 minutes' AND Due &gt;= '3 minutes'))&quot; --action RT::Action::SMSNotify --action-arg &quot;TicketAdminCc,QueueAdminCc&quot; --template 'SLA Alert SMS'
</pre>
<p>If you want to test sending messages from cron use a simple search for ticket ID, eg:</p>

<pre>    rt-crontool --search RT::Search::FromSQL --search-arg 'Id = 1033' --action RT::Action::SMSNotify --action-arg &quot;TicketAdminCc,QueueAdminCc&quot; --template 'SLA Alert SMS'
</pre>
<p>or to send direct to a specified phone number:</p>

<pre>    rt-crontool --search RT::Search::FromSQL --search-arg 'Id = 1033' --action RT::Action::SMSNotify --action-arg &quot;p:+1234123132&quot; --template 'SLA Alert SMS'
</pre> <h2>TEMPLATES</h2>
<p>Unlike email templates, your SMS templates don't need a header. RT will complain if you don't leave the first line blank in your template as it thinks you still need headers.</p>
<p>Your template may use the following variables:</p>

<pre>    Argument       The argument to this invocation of RT::Extension::SMSNotify
    TicketObj      The ticket object (undef if none) this action is acting on
    TransactionObj The current transaction
    PhoneNumber    The phone number this template invocation will be sent to
    UserObj        The RT::User whose pager number this is, or undef if it
                   was supplied by other means like the argument.
</pre>
<p>The template is executed once per SMS. If a user has more than one phone number it'll be executed once per phone number so you'll see the same UserObj more than once. Remember that UserObj can be &quot;undef&quot;.</p>
<p>For example, a template for due date alerting could be:</p>

<pre>  RT alert: {$Ticket-&gt;SubjectTag} is due in { $Ticket-&gt;DueObj-&gt;AgeAsString() }
</pre> <h2>AUTHOR</h2>
<p>Craig Ringer &lt;craig@2ndquadrant.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013 Craig Ringer</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
