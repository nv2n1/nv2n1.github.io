---
title: "RT::Extension::RepeatTicket(3)"
name: "rt-extension-repeatticket"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rt-extension-repeatticket/"
description: "RT::Extension::RepeatTicket – Repeat tickets based on schedule"
---

<p>RT::Extension::RepeatTicket – Repeat tickets based on schedule</p> <h2>DESCRIPTION</h2>
<p>The RepeatTicket extension allows you to set up recurring tickets so new tickets are automatically created based on a schedule. The new tickets are populated with the subject and initial content of the original ticket in the recurrence.</p>
<p>After you activate the plugin by adding it to your RT_SiteConfig.pm file, all tickets will have a Recurrence tab on the create and edit pages. To set up a repeating ticket, click the checkbox to &quot;Enable Recurrence&quot; and fill out the schedule for the new tickets.</p>
<p>New tickets are created when you initially save the recurrence, if new tickets are needed, and when your daily cron job runs the rt-repeat-ticket script.</p> <h2>RT VERSION</h2>
<p>Works with RT 5.0. Check out 1.* versions if you are still using RT 4.</p> <h2>INSTALLATION</h2>
<dl> 
<dt>&quot;perl Makefile.PL&quot;</dt> 
 
<dt>&quot;make&quot;</dt> 
 
<dt>&quot;make install&quot;</dt> 
<dd>May need root permissions</dd> 
<dt>&quot;make initdb&quot;</dt> 
<dd>Only run this the first time you install this module. <p>If you run this twice, you may end up with duplicate data in your database.</p> <p>If you are upgrading this module, check for upgrading instructions in case changes need to be made to your database.</p> </dd> 
<dt>&quot;patch RT&quot;</dt> 
<dd>Apply for 5.0.0:  <pre>    patch -p1 -d /opt/rt5 &lt; patches/0001-Fix-radio-checkbox-inputs-for-click-panel-behavior-o.patch
    </pre> </dd> 
<dt>Edit your <i>/opt/rt5/etc/RT_SiteConfig.pm</i></dt> 
<dd>Add this line:  <pre>    Plugin('RT::Extension::RepeatTicket');
    </pre> </dd> 
<dt>Clear your mason cache</dt> 
<dd> <pre>    rm -rf /opt/rt5/var/mason_data/obj
    </pre> </dd> 
<dt>Add <i>bin/rt-repeat-ticket</i> to the daily cron job.</dt> 
 
<dt>Restart your webserver</dt> 

</dl> <h2>MODES</h2> <h3>Simple Mode VS Concurrent Tickets Mode</h3>
<p>This extension supports two different modes for the repeat ticket configurations. The extension originally only supported Concurrent Tickets Mode but many users found the logic counter intuitive.</p>
<p>Any existing repeat ticket configurations from previous versions will be in Concurrent Tickets Mode unless the definition is changed.</p>
<p>The default for new repeat ticket configurations is Simple Mode.</p>
<p><i>Simple Mode</i></p>
<p>In this mode tickets are created and start on the recurring date. If the lead time field is filled out the ticket will be due that many days after the recurring date. There is no check for existing active tickets and if the rt-repeat-ticket script is run multiple times for the same day it will create a new ticket for each run.</p>
<p><i>Concurrent Tickets Mode</i></p>
<p>In this mode the tickets are created with the due date as the recurring date. The tickets start on the due date minus the lead time. You can specify the max number of concurrent active tickets. If the rt-repeat-ticket script is run multiple times for the same day it will only create new tickets if there are fewer active tickets than the max number of concurrent active tickets.</p> <h2>CONFIGURATION</h2> <h3>$RepeatTicketCoexistentNumber</h3>
<p>Only used in Concurrent Tickets Mode.</p>
<p>The $RepeatTicketCoexistentNumber determines how many tickets can be in an active status for a recurrence at any time. A value of 1 means one ticket at a time can be active. New tickets will not be created until the current active ticket is resolved or set to some other inactive status. You can also set this value per recurrence, overriding this config value. The extension default is 1 ticket.</p> <h3>$RepeatTicketLeadTime</h3>
<p>When in Simple Mode the $RepeatTicketLeadTime is the number of days to add to the recurring date for the Due date of the ticket.</p>
<p>When in Concurrent Tickets Mode the $RepeatTicketLeadTime becomes the ticket Starts value and sets how far in advance of a ticket's Due date you want the ticket to be created. This essentially is how long you want to give people to work on the ticket.</p>
<p>For example, if you create a weekly recurrence scheduled on Mondays and set the lead time to 7 days, each Monday a ticket will be created with the Starts date set to that Monday and a Due date of the following Monday.</p>
<p>When in Concurrent Tickets Mode, with a number of concurrent active tickets greater than 1, if you set the lead time to be larger than the interval between recurring tickets it can result in strange behavior. It is recommended that the ticket lead time be smaller or equal to the interval between tickets.</p>
<p>The value you set in RT_SiteConfig.pm becomes the system default, but you can set this value on each ticket as well. The extension default is 14 days.</p> <h3>$RepeatTicketSubjectFormat</h3>
<p>By default, repeated tickets will have the same subject as the original ticket. You can modify this subject by setting a format with the $RepeatTicketSubjectFormat option. This option accepts formats in the same form as formats for RT searches. The placeholders take values from the repeated ticket, not the original ticket, so you can use the format to help differentiate the subjects in repeated tickets.</p>
<p>For example, if you wanted to put the due date in the subject, you could set the format to:</p>

<pre>    Set($RepeatTicketSubjectFormat, '__Due__ __Subject__');
</pre>
<p>You'll want to use values that you don't expect to change since the subject won't change if the ticket value (e.g., Due) is changed.</p>
<p>Since this uses RT formats, you can create a custom format by creating a new RT ColumnMap. You can see the available formats by looking at the columns available in the Display Columns portlet on the RT ticket search page.</p> <h3>$RepeatTicketPreviewNumber</h3>
<p>By default, the Recurrence Preview will show the next 5 tickets that will be created. You can modify the number of tickets to show by setting the $RepeatTicketPreviewNumber option:</p>

<pre>    Set($RepeatTicketPreviewNumber, 10);
</pre>
<p>Set the $RepeatTicketPreviewNumber option to 0 to hide the Recurrence Preview.</p> <h3>@RepeatTicketSkipCustomFields</h3>
<p>By default, all custom field values are carried over to the new ticket. Use this config option to skip some custom fields from being copied to the new ticket:</p>

<pre>    Set(@RepeatTicketSkipCustomFields, ('My Custom Field', 'Another Custom Field'));
</pre> <h3>rt-repeat-ticket</h3>
<p>The rt-repeat-ticket utility evaluates all of your repeating tickets and creates any new tickets that are needed. With no parameters, it runs for &quot;today&quot; each day. You can also pass a --date value in the form YYYY-MM-DD to run the script for a specific day.</p>

<pre>    bin/rt-repeat-ticket --date 2012-07-25
</pre>
<p>This can be handy if your cron job doesn't run for some reason and you want to make sure no repeating tickets have been missed. Just go back and run the script for the days you missed. You can also pass dates in the future which might be handy if you want to experiment with recurrences in a test environment.</p>
<p><i>WARNING</i></p>
<p>If you run the script multiple times for the same day then it is possible multiple tickets will be created for the same repeat ticket configuration.</p> <h2>USAGE</h2> <h3>Initial Tickets</h3>
<p>The initial ticket you create for a recurrence stores the schedule and other details for the recurrence. If you need to change the recurrence in the future, to make it more frequent or less frequent or anything else, make the changes on the original ticket. To help you find this initial ticket, which may have been resolved long ago, a custom field is created on each ticket in the recurrence with link called &quot;Original Ticket.&quot;</p>
<p>When setting up the recurrence, you can use the original ticket as an actual work ticket. When doing this, you'll need to set the Starts and Due dates when you create the ticket. Scheduled tickets created subsequently will set these values based on the recurrence. Resolving the original ticket does not cancel the recurrence.</p> <h3>Start Value</h3>
<p>You can set a Start date for a new recurrence. If you don't, it defaults to the day you create the recurrence.</p> <h3>Cancelling Recurrences</h3>
<p>You can cancel or end a recurrence in two ways:</p>
<ul> <li>Go to the original ticket in the recurrence and uncheck the Enable Recurrence checkbox.</li> <li>Set ending conditions on the recurrence with either a set number of recurrences or an end date.</li>
</ul> <h3>Recursive Recurrences</h3>
<p>Creating recurrences on recurrences isn't supported and may do strange things.</p> <h2>FAQ</h2>
<dl> 
<dt>I'm not seeing new recurrences. Why not?</dt> 
<dd>A few things to check:</dd>
</dl> <ul> <li>Do you have rt-repeat-tickets scheduled in cron? Is it running?</li> <li>If the repeat configuration is in Concurrent Tickets Mode do you have previous tickets still in an active state? Resolve those tickets or increase the concurrent active tickets value.</li> <li>Is it the right day? If the repeat configuration is in Concurrent Tickets Mode remember to subtract the lead time value to determine the day new tickets should be created.</li> <li>If you set a start date and another criteria like day of the week, the new ticket will be created on the first time that day of the week occurs after the start date you set (if the start date isn't on that day of the week).</li>
</ul> 
<dl> 
<dt>I want to enable the repeat function only on some queues</dt> 
<dd>To do this, insetad of applying the &quot;Original Ticket&quot; custom field globally, you can apply it to the chosen queues and that's it.</dd> 
<dt>some users can't see or use this feature successfully.</dt> 
<dd>Make sure those users have &quot;SeeCustomField&quot; and &quot;ModifyCusotmField&quot; rights granted for &quot;Original Ticket&quot; custom field.</dd>
</dl> <h2>SEARCHING</h2>
<p>To search for tickets that have recurrence enabled use the following in a Ticket Search:</p>

<pre>    HasAttribute = 'RepeatTicketSettings'
</pre>
<p>This will need to be added on the Advanced tab so build the rest of your search as desired and then add the clause on the Advanced tab.</p> <h2>METHODS</h2> <h3>Run( RT::Attribute $attr, DateTime $checkday )</h3>
<p>Repeat the ticket if $checkday meets the repeat settings. It also tries to repeat more to meet config &quot;RepeatTicketCoexistentNumber&quot;.</p>
<p>Return ids of new created tickets.</p> <h3>Repeat ( RT::Attribute $attr, DateTime $checkday_1, DateTime $checkday_2, ... )</h3>
<p>Repeat the ticket for the check days that meet repeat settings.</p>
<p>Return ids of new created tickets.</p> <h3>MaybeRepeatMore ( RT::Attribute $attr )</h3>
<p>Try to repeat more tickets to meet the coexistent ticket number.</p>
<p>Return ids of new created tickets.</p> <h3>SetRepeatAttribute ( RT::Ticket $ticket, %args )</h3>
<p>Save %args to the ticket's &quot;RepeatTicketSettings&quot; attribute.</p>
<p>Return ( RT::Attribute, UPDATE MESSAGE )</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>BUGS</h2>
<p>All bugs should be reported via email to</p>

<pre>    L&lt;bug-RT-Extension-RepeatTicket@rt.cpan.org|mailto:bug-RT-Extension-RepeatTicket@rt.cpan.org&gt;
</pre>
<p>or via the web at</p>

<pre>    L&lt;rt.cpan.org|http://rt.cpan.org/Public/Dist/Display.html?Name=RT-Extension-RepeatTicket&gt;.
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is Copyright (c) 2014-2020 by Best Practical Solutions</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
