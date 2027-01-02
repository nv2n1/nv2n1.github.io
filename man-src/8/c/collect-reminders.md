---
title: "collect-reminders(8)"
name: "collect-reminders"
section: "8"
letter: "c"
url: "/docs/linux/man/8-collect-reminders/"
description: "collect-reminders – collect email reminders to be sent out"
---

<p>collect-reminders – collect email reminders to be sent out</p> <h2>SYNOPSIS</h2>
<pre><code>Collect email reminders set by users for special occasions and move them to the email-reminder spool directory.</code></pre><h2>DESCRIPTION</h2>
<p>Email-reminder allows users to define events that they want to be reminded of by email.</p>
<p>This script is meant to be invoked every day by a cron job or as the root user. It collects the reminder files from each user.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Displays basic usage message.</dd> 
<dt><b>--simulate</b></dt> 
<dd>Does not actually copy any files.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Prints out information about what the program is doing, including the full emails being sent out.</dd> 
<dt><b>--version</b></dt> 
<dd>Displays the version number.</dd>
</dl> <h2>FILES</h2>
<p><i>~/.config/email-reminder/reminders.xml</i>, <i>/etc/email-reminder.conf</i></p> <h2>AUTHOR</h2>
<p>Francois Marier &lt;francois@fmarier.org&gt;</p> <h2>SEE ALSO</h2>
<p>email-reminder-editor, send-reminders</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2025 by Francois Marier</p>
<p>Email-Reminder is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>Email-Reminder is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Email-Reminder; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
