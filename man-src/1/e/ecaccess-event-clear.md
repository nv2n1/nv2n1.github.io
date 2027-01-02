---
title: "ecaccess-event-clear(1)"
name: "ecaccess-event-clear"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-event-clear/"
description: "ecaccess-event-clear – Clear an ECaccess Event"
---

<p>ecaccess-event-clear – Clear an ECaccess Event</p> <h2>SYNOPSIS</h2>
<p>ecaccess-event-clear -version|-help|-manual</p><p>ecaccess-event-clear event-id</p><h2>DESCRIPTION</h2>
<p>Allow clearing the event specified by its <i>event-id</i>. Delete all the subscritions to this event and reset the sequence number.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event-id</i></dt> 
<dd>The identifier of the Event to clear.</dd>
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
<p><b>ecaccess-event-clear</b> <i>167</i></p>
<p>Clear the event <i>167</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-event-grant</b>, <b>ecaccess-event-delete</b>, <b>ecaccess-event-send</b>, <b>ecaccess-event-list</b>, <b>ecaccess-event-create</b> and <b>ecaccess</b>.</p>
