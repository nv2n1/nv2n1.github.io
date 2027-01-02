---
title: "ecaccess-event-send(1)"
name: "ecaccess-event-send"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-event-send/"
description: "ecaccess-event-send – Trigger an ECaccess Event"
---

<p>ecaccess-event-send – Trigger an ECaccess Event</p> <h2>SYNOPSIS</h2>
<p>ecaccess-event-send -version|-help|-manual</p><p>ecaccess-event-send [-debug] [-environment variables] [-delay duration] [-at date] event-id sequence</p><h2>DESCRIPTION</h2>
<p>Allow triggering the event specified by its <i>event-id</i>. The <i>sequence</i> number should always be greater than the last <i>sequence</i> submitted. The specified environment parameters are passed to the jobs before submissions. The triggering of the event can also be delayed or started at a later time if required. As a result the number of notification(s) updated is displayed.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event-id</i></dt> 
<dd>The identifier of the Event to trigger.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number for the triggering (must be an integer between 0 and 2147483647).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-environment</b> <i>variables</i></dt> 
<dd>Specify which environment <i>variables</i> to pass to the jobs. Multiple variables should be separated by a semi-column (e.g. <i>&quot;PARAM1=xxx;PARAM2=yyy&quot;</i>).</dd> 
<dt><b>-delay</b> <i>duration</i></dt> 
<dd>Allow delaying the submission of the event (default: no delay). The <i>duration</i> is specified in [w]eeks, [d]ays, [h]ours, [m]inutes or [s]econds (e.g. <i>1w</i> or <i>2d</i>).</dd> 
<dt><b>-at</b> <i>date</i></dt> 
<dd>Specify the starting <i>date</i> for the event (default: immediate submission). The format of the date is &quot;yyyy-MM-dd HH:mm&quot; (e.g. <i>&quot;2011-01-19 12:17&quot;</i>).</dd> 
<dt><b>-version</b></dt> 
<dd>Display version number and exits.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>-manual</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>-retry</b> <i>count</i></dt> 
<dd>Number of SSL connection retries per 5s to ECMWF. This parameter only apply to the initial SSL connection initiated by the command to the ECMWF server. It does not apply to all the subsequent requests made afteward as it is mainly targeting errors that can happen from time to time during the SSL handshake. Default is no retry.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display the SOAP and SSL messages exchanged.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>ecaccess-event-send</b> <i>167</i> <i>2000</i></p>
<p>Trigger the event <i>167</i> with a sequence number of <i>2000</i>.</p>
<p><b>ecaccess-event-send -delay</b> <i>1d</i> <i>167</i> <i>2000</i></p>
<p>Trigger the same event as in the previous example in 24 hours.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-event-grant</b>, <b>ecaccess-event-clear</b>, <b>ecaccess-event-list</b>, <b>ecaccess-event-delete</b>, <b>ecaccess-event-create</b> and <b>ecaccess</b>.</p>
