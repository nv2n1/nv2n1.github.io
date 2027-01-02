---
title: "profanity-time(1)"
name: "profanity-time"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-time/"
description: "/time – the Profanity /time command."
---

<p>/time – the Profanity /time command.</p>
 <h2>DESCRIPTION</h2>
<p>Configure time display preferences. Time formats are strings supported by g_date_time_format. See https://developer.gnome.org/glib/stable/glib-GDateTime.html#g-date-time-format for more details. Setting the format to an unsupported string, will display the string. If the format contains spaces, it must be surrounded with double quotes. It is possible to pass format as 'iso8601' in order to set the time format according to ISO-8601 (only local time, without Time zone designator).</p>
 <h2>SYNOPSIS</h2>
<p>/time all|console|chat|muc|config|private|xml set &lt;format&gt;</p><p>/time all|console|chat|muc|config|private|xml off</p><p>/time statusbar set &lt;format&gt;</p><p>/time statusbar off</p><p>/time lastactivity set &lt;format&gt;</p><p>/time vcard set &lt;format&gt;</p><h2>ARGUMENTS</h2>
<p><b>console set &lt;format&gt;</b></p>
<p>Set time format for console window.</p>
<p><b>console off</b></p>
<p>Do not show time in console window.</p>
<p><b>chat set &lt;format&gt;</b></p>
<p>Set time format for chat windows.</p>
<p><b>chat off</b></p>
<p>Do not show time in chat windows.</p>
<p><b>muc set &lt;format&gt;</b></p>
<p>Set time format for chat room windows.</p>
<p><b>muc off</b></p>
<p>Do not show time in chat room windows.</p>
<p><b>config set &lt;format&gt;</b></p>
<p>Set time format for config windows.</p>
<p><b>config off</b></p>
<p>Do not show time in config windows.</p>
<p><b>private set &lt;format&gt;</b></p>
<p>Set time format for private chat windows.</p>
<p><b>private off</b></p>
<p>Do not show time in private chat windows.</p>
<p><b>xml set &lt;format&gt;</b></p>
<p>Set time format for XML console window.</p>
<p><b>xml off</b></p>
<p>Do not show time in XML console window.</p>
<p><b>statusbar set &lt;format&gt;</b></p>
<p>Change time format in statusbar.</p>
<p><b>statusbar off</b></p>
<p>Do not show time in status bar.</p>
<p><b>lastactivity set &lt;format&gt;</b></p>
<p>Change time format for last activity.</p>
<p><b>vcard set &lt;format&gt;</b></p>
<p>Change the time format used to display time/dates in vCard (such as birthdays)</p>
<p><b>all set &lt;format&gt;</b></p>
<p>Set time for: console, chat, muc, config, private, and xml windows.</p>
<p><b>all off</b></p>
<p>Do not show time for: console, chat, muc, config, private and xml windows.</p>
 <h2>EXAMPLES</h2>
<p>/time console set %H:%M:%S</p>

<p>/time chat set &quot;%d-%m-%y %H:%M:%S&quot;</p>

<p>/time xml off</p>

<p>/time statusbar set %H:%M</p>

<p>/time lastactivity set &quot;%d-%m-%y %H:%M:%S&quot;</p>

<p>/time all set &quot;%d-%m-%y %H:%M:%S&quot;</p>

<p>/time all set iso8601</p>
