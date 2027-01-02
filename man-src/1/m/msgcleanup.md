---
title: "msgcleanup(1)"
name: "msgcleanup"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgcleanup/"
description: "msgcleanup – delete the messages with their lifetime exceeded"
---

<p>msgcleanup – delete the messages with their lifetime exceeded</p> <h2>SYNOPSIS</h2>
<pre><code>msgcleanup &lt;BBS_callsign&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This tool checks the date of all the messages downloaded from specified BBS and deletes the messages older than the specified lifetime. The lifetime of messages can be specified for each BBS in the configuration file <i>/etc/ax25/bulletins.BBS_CALL</i></p>
<p>Each line of this file contains the name of the bulletin and the lifetime in days. When the bulletin name is <b>DEFAULT</b> the lifetime value is used for all the bulletins which are not contained in the list. Example of configuration file:</p>
<p># Bulletin lifetimes for BBS in days <br/> DEFAULT 30 <br/> MEET 10 <br/> LINUX 90</p>
<p>In this case the messages for MEET are stored 10 days, messages for LINUX are stored 90 days and all other messages are stored for 30 days.</p> <h2>FILES</h2>
<p>/var/ax25/mail_routes</p> <h2>SEE ALSO</h2>
<p><b>axgetmail</b>(1)</p> <h2>AUTHOR</h2>
<p>Radek Burget OK2JBG &lt;radkovo@centrum.cz&gt;</p>
