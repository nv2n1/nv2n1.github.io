---
title: "pts-unsubscribe(1)"
name: "pts-unsubscribe"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts-unsubscribe/"
description: "pts-subscribe – time-limited subscription to the PTS"
---

<p>pts-subscribe – time-limited subscription to the PTS</p> <h2>SYNOPSIS</h2>
<p>pts-subscribe [options] package</p><p>pts-unsubscribe [options] package</p><h2>DESCRIPTION</h2>
<p><b>pts-subscribe</b> sends a subscription request for <i>package</i> to the Package Tracking System at pts@qa.debian.org, and cancels the subscription 30 days later.</p>
<p>If called as <b>pts-unsubscribe</b>, send an unsubscription request for <i>package</i> to the Package Tracking System.</p>
<p>This utility is useful if a developer has made an NMU and wants to track the package for a limited period of time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--until </b><i>time</i>, <b>-u</b> <i>time</i></dt> 
<dd>When <b><a href="/docs/linux/man/1-at/">at</a></b>(1) should cancel the subscription. <i>time</i> must be specified using <b>at</b>'s syntax. Default is 'now + 30 days'. This option will probably require quoting!</dd> 
<dt><b>--forever</b></dt> 
<dd>Don't cancel the subscription automatically. This can also be specified as <b>--until forever</b>.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display a help message and exit successfully.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright information and exit successfully.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>DEBEMAIL</b>, <b>EMAIL</b></dt> 
<dd>If one of these is set (with preference give to <b>DEBEMAIL</b>), then this will be used for the subscription address. If neither is set, then the email will be sent without a specified subscription address, and the email's From: line will be used to determine the sender's address. This will be determined by <b><a href="/docs/linux/man/1-mail/">mail</a></b>(1).</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced in that order to set configuration variables. Command line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variables are:</p>
<dl> 
<dt><b>PTS_UNTIL</b></dt> 
<dd>Setting this is equivalent to giving a <b>--until</b> option.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-at/">at</a></b>(1), information about the Package Tracking System in the Developer's Reference at https://www.debian.org/doc/developers-reference/resources.html#pkg-tracking-system</p> <h2>AUTHOR</h2>
<p>This program was written by Julian Gilbey &lt;jdg@debian.org&gt; based on a public domain prototype by Raphael Hertzog &lt;hertzog@debian.org&gt; and is copyright under the GPL, version 2 or later.</p>
