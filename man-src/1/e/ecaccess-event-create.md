---
title: "ecaccess-event-create(1)"
name: "ecaccess-event-create"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-event-create/"
description: "ecaccess-event-create – Create an ECaccess Event"
---

<p>ecaccess-event-create – Create an ECaccess Event</p> <h2>SYNOPSIS</h2>
<p>ecaccess-event-create -version|-help|-manual</p><p>ecaccess-event-create [-debug] [-overwrite] [-public] [-comment string] event-name</p><h2>DESCRIPTION</h2>
<p>Allow creating an ECaccess Event. As a result the <i>event-id</i> is displayed.</p>
<p>If an event already exists with the same <i>event-name</i> then by default the request is rejected (please check the <b>-overwrite</b> option).</p>
<p>By default an event is private and restricted to its owner. Access can however be shared with other users thanks to the <b>ecaccess-event-grant</b> command or with the <b>-public</b> option which make it visible to all.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event-name</i></dt> 
<dd>The name of the Event to create.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-overwrite</b></dt> 
<dd>Allow deleting an existing event with the same name and create a new one (the identifier will be however different to the original one).</dd> 
<dt><b>-public</b></dt> 
<dd>Allow creating a public event which can be used by everybody. In order to have a better tunning of the permissions please keep the event private and use the <b>ecaccess-event-grant</b> command instead.</dd> 
<dt><b>-comment</b> <i>string</i></dt> 
<dd>Specify the <i>string</i> to display as a comment for the event.</dd> 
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
<p><b>ecaccess-event-create -public -comment</b> <i>&quot;My Comment&quot;</i> <i>&quot;My Event Name&quot;</i></p>
<p>Create the new event with the name <i>&quot;My Event Name&quot;</i> and the comment <i>&quot;My Comment&quot;</i>. This new event is public and other users can subscribe to it.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-event-grant</b>, <b>ecaccess-event-clear</b>, <b>ecaccess-event-send</b>, <b>ecaccess-event-list</b>, <b>ecaccess-event-delete</b> and <b>ecaccess</b>.</p>
