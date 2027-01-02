---
title: "ecaccess-event-list(1)"
name: "ecaccess-event-list"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-event-list/"
description: "ecaccess-event-list – List available events"
---

<p>ecaccess-event-list – List available events</p> <h2>SYNOPSIS</h2>
<p>ecaccess-event-list -version|-help|-manual</p><p>ecaccess-event-list [-debug] [event-id|event-name]</p><h2>DESCRIPTION</h2>
<p>List all the ECaccess Events which are available to your ECMWF user identifier. If an <i>event-id</i> or <i>event-name</i> is specified as an argument then this command will display all the information related to this event.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event-id</i>|<i>event-name</i> (optional)</dt> 
<dd>The identifier or name of the Event to retrieve the details.</dd>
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
<p><b>ecaccess-event-list</b> <i>an00h000</i></p>
<p>Gives the information related to the <i>event-name</i> <i>an00h000</i>.</p>
<p><b>ecaccess-event-list</b></p>
<p>List all the events available to your ECMWF user identifier.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-event-grant</b>, <b>ecaccess-event-clear</b>, <b>ecaccess-event-send</b>, <b>ecaccess-event-delete</b>, <b>ecaccess-event-create</b> and <b>ecaccess</b>.</p>
