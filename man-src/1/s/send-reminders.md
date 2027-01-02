---
title: "send-reminders(1)"
name: "send-reminders"
section: "1"
letter: "s"
url: "/docs/linux/man/1-send-reminders/"
description: "send-reminders – send email reminders for special occasions"
---

<p>send-reminders – send email reminders for special occasions</p> <h2>SYNOPSIS</h2>
<pre><code>Send email reminders set by users for special-occasion email reminders.</code></pre><h2>DESCRIPTION</h2>
<p>Email-reminder allows users to define events that they want to be reminded of by email. Possible events include birthdays, anniversaries, and yearly events. Reminders can be sent on the day of the event and a few days beforehand.</p>
<p>This script is meant to be invoked every day by a cron job. It mails the actual reminders out.</p>
<p>When run by the root user, it processes all of the spooled reminders. When run by a specific user, it only processes reminders set by that user.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Displays basic usage message.</dd> 
<dt><b>--simulate</b></dt> 
<dd>Does not actually send any emails out.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Prints out information about what the program is doing, including the full emails being sent out.</dd> 
<dt><b>--version</b></dt> 
<dd>Displays the version number.</dd>
</dl> <h2>FILES</h2>
<p><i>~/.config/email-reminder/reminders.xml</i>, <i>/etc/email-reminder.conf</i></p> <h2>AUTHOR</h2>
<p>Francois Marier &lt;francois@fmarier.org&gt;</p> <h2>SEE ALSO</h2>
<p>email-reminder-editor, collect-reminders</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2025 by Francois Marier</p>
<p>Email-Reminder is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>Email-Reminder is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Email-Reminder; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
