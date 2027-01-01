---
title: "mhical(1)"
name: "mhical"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhical/"
description: "mhical – nmh's manipulator of iCalendar event requests"
---

<p>mhical – nmh's manipulator of iCalendar event requests</p> <h2>SYNOPSIS</h2>
<pre><code>mhical [-help] [-version] [-form formatfile] [-format formatstring] [[-reply accept | decline | tentative] | -cancel] [-attendee address] [-contenttype] [-infile infile] [-outfile outfile] [-unfold] [-debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>mhical</b> manipulates an iCalendar (.ics) event request, to display it, generate a reply to it, or cancel it. iCalendar event requests and replies are defined by RFC 5545.</p>
<p>The default operation is to display the iCalendar event request in a human-readable format.</p>
<p>For the display operation, the <b>-format</b> <i>string</i> and <b>-form</b> <i>formatfile</i> switches may be used to specify a format string or a format file to read. If given a format string, it must be specified as a single argument to the <b>-format</b> switch. If given a format file name with <b>-form</b>, the file is searched for using the normal <b>nmh</b> rules: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked. <b>mhical</b> defaults to using a format file named <b>mhical.24hour</b>, and will use the one installed in the “<i>/etc/nmh</i>” directory if not found elsewhere.</p>
<p>The following format components are supported:</p>
 <pre><b>^method~^</b>
<b>^organizer~^</b>
<b>^summary~^</b>
<b>^description~^</b>
<b>^location~^</b>
<b>^dtstart~^</b>
<b>^dtend~^</b>
<b>^attendees~^</b></pre> <p>Those format names are case-sensitive. Each corresponds to the iCalendar property of the same name as defined in RFC 5545, with the exception of <b>attendees</b>. That is a comma-delimited list of the common name (CN), if available, or email address of Attendee properties. A maximum of 20 will be displayed.</p> <h3>Timezone</h3>
<p><b>mhical</b> will display the event with times converted to the timezone specified by the <b>TZ</b> environment variable, if it is set, see <a href="/docs/linux/man/3-tzset/">tzset</a>(3). If not set, its behavior is implementation defined, but may use the user's local timezone.</p> <h3>Reply</h3>
<p>The <b>-reply</b> switch generates a reply from the event request. The required action parameter must be one of <i>accept</i>, <i>decline</i>, or <i>tentative</i>. Delegation is not supported.</p>
<p>If one of your mailboxes matches more than one attendee in the request, the <b>-attendee</b> switch must be used to select the one to use in the reply. The <b>-attendee</b> switch can also be used to specify the attendee address if no attendees match any of your mailboxes.</p> <h3>Cancel</h3>
<p>The <b>-cancel</b> switch generates an iCalendar event that can be used to cancel the event request.</p> <h3>Input/Output</h3>
<p>By default, <b>mhical</b> reads from standard input and writes to standard output. The <b>-infile</b> and <b>-outfile</b>, respectively, switches can be used to override these defaults.</p> <h3>Miscellaneous Switches</h3>
<p>The <b>-contenttype</b> switch instructs <b>mhical</b> to insert a Content-Type header at the beginning of its output, for use by <b>mhbuild</b>. It can only be used with <b>-reply</b> and <b>-cancel</b>.</p>
<p>The <b>-unfold</b> switch echoes the event request, but with all lines unfolded.</p>
<p>The <b>-debug</b> switch reveals minute details of the parse process.</p> <h2>FILES</h2>
<p><b>mhical</b> looks for format files in multiple locations: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p>

<pre>^/etc/nmh/mhical.24hour~^The default display template
^/etc/nmh/mhical.12hour~^Display template that uses 12-hour clock</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5), <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5), <i><a href="/docs/linux/man/3-tzset/">tzset</a></i>(3), <i><a href="/docs/linux/man/1-repl/">repl</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>-form</b>' defaults to mhical.24hour
`<b>-infile</b>' defaults to standard input
`<b>-outfile</b>' defaults to standard output</pre> <h2>BUGS</h2>
<p><b>mhical</b> supports only a very limited subset of RRULE formats. Specifically, only a frequency of YEARLY and an interval of 1 are supported.</p>
<p><b>mhical</b> produces output with just newlines instead of carriage return-newline combinations. This is intentional, to fit with typical <b>nmh</b> convention.</p>
