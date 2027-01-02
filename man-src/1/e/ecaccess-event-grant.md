---
title: "ecaccess-event-grant(1)"
name: "ecaccess-event-grant"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-event-grant/"
description: "ecaccess-event-grant – Grant usage of an ECaccess Event"
---

<p>ecaccess-event-grant – Grant usage of an ECaccess Event</p> <h2>SYNOPSIS</h2>
<p>ecaccess-event-grant -version|-help|-manual</p><p>ecaccess-event-grant [-debug] [-subscribe] [-notify] event-id user-list</p><h2>DESCRIPTION</h2>
<p>Allow managing the Event permissions for a list of user(s).</p>
<p>The permissions can be either subscribe, notify, both or none. In order to remove permissions to an Event for a list of users use this command with no <b>-subscribe</b> and <b>-notify</b> options.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event-id</i></dt> 
<dd>The identifier of the Event to grant.</dd> 
<dt><i>user-list</i></dt> 
<dd>The user(s) to give/remove the permissions. Multiple users should be separated by a column (e.g. abc,def).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-subscribe</b></dt> 
<dd>The user(s) specified in the <i>user-list</i> will be allowed to subscribe to the <i>event-id</i> (e.g. with the <b>-eventIds</b> option of the <b>ecaccess-job-submit</b> command).</dd> 
<dt><b>-notify</b></dt> 
<dd>The user(s) specified in the <i>user-list</i> will be allowed to send notifications to the <i>event-id</i> (e.g. with the <b>ecaccess-event-send</b> command).</dd> 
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
<p><b>ecaccess-event-grant -subscribe</b> <i>167</i> <i>abc,def,jhi</i></p>
<p>Allow the users <i>abc</i>, <i>def</i> and <i>jhi</i> to subscribe to this Event.</p>
<p><b>ecaccess-event-grant</b> <i>167</i> <i>jkl</i></p>
<p>Remove all rights to the Event for the user <i>jkl</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-event-clear</b>, <b>ecaccess-event-delete</b>, <b>ecaccess-event-send</b>, <b>ecaccess-event-list</b>, <b>ecaccess-event-create</b> and <b>ecaccess</b>.</p>
