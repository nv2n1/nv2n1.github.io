---
title: "x2gocleansessions(8)"
name: "x2gocleansessions"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gocleansessions/"
description: "x2gocleansessions – X2Go Server Cleanup Daemon"
---

<p>x2gocleansessions – X2Go Server Cleanup Daemon</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>x2gocleansessions</b> <b>--help</b>|<b>-h</b>|<b>-?</b></dt> 
 
<dt><b>x2gocleansessions</b> <b>--man</b></dt> 
 
<dt><b>x2gocleansessions</b> [<b>--debug</b>|<b>-d</b>]</dt> 
 
<dt><b>x2gocleansessions</b> [<b>--nofork</b>|<b>-d</b>]</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>x2gocleansessions</b> is run as a service on X2Go servers to handle the cleanup of stale sessions and synchronizing database state with on-disk state.</p>
<p><b>x2gocleansessions</b> must be run (as a service) with root privileges.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>|<b>-h</b>|<b>-?</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--debug</b>|<b>-d</b></dt> 
<dd>Override debugging setting in global config; implies <b>--nofork</b>.</dd> 
<dt><b>--nofork</b>|<b>-n</b></dt> 
<dd>Keep application in foreground instead of daemonizing.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
