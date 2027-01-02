---
title: "ecaccess-event-delete(1)"
name: "ecaccess-event-delete"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-event-delete/"
description: "ecaccess-event-delete – Delete an ECaccess Event"
---

<p>ecaccess-event-delete – Delete an ECaccess Event</p> <h2>SYNOPSIS</h2>
<p>ecaccess-event-delete -version|-help|-manual</p><p>ecaccess-event-delete [-debug] event-id</p><h2>DESCRIPTION</h2>
<p>Allow deleting the event specified by its <i>event-id</i>.</p>
<p>All the Job Subscritions to this Event will be also deleted which mean that any Job in the STDBY status will be deleted (the previous instances of these Jobs will not be affected).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event-id</i></dt> 
<dd>The identifier of the Event to delete.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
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
<p><b>ecaccess-event-delete</b> <i>167</i></p>
<p>Delete the event <i>167</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-event-grant</b>, <b>ecaccess-event-clear</b>, <b>ecaccess-event-send</b>, <b>ecaccess-event-list</b>, <b>ecaccess-event-create</b> and <b>ecaccess</b>.</p>
