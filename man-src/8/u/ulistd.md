---
title: "ulistd(8)"
name: "ulistd"
section: "8"
letter: "u"
url: "/docs/linux/man/8-ulistd/"
description: "ulistd – collect FBB BBS messages list sent via unproto frames"
---

<p>ulistd – collect FBB BBS messages list sent via unproto frames</p> <h2>SYNOPSIS</h2>
<pre><code>ulistd -c callsign [-n] [-l] [-g] [-m number] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ulistd</b> is a daemon that comunicates with one or more F6FBB BBSs using the unproto (UI) frames and gathers the information about messages available in the BBS. Ulistd can act in two modes. In <b>active</b> mode it automatically sends the requests to keep the lists up to date. In <b>passive</b> mode it uses only the list entries transmitted by the BBS. When some missing messages are detected it calls the script <i>/var/ax25/complete_agent</i> that will complete the list. Typically this script runs <b>axgetlist (1)</b> to read the missing messages. Each home BBS must be specified in configuration file <i>/etc/ax25/ulistd.conf</i></p>
<p>The unproto listing must be enabled on each BBS (ask sysop to do this for your callsign). When BBS rejects a request, daemon stops sending requests to this BBS. When a BBS doesn't respond, request sending is stopped and daemon waits until the BBS sends an unproto frame.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c callsign</b></dt> 
<dd>Specifies the callsign for sending requests.</dd> 
<dt><b>-l</b></dt> 
<dd>Enables logging to the system log file. The default is off.</dd> 
<dt><b>-g</b></dt> 
<dd>Try to exec <b>/var/ax25/list_agent</b> script each time BBS reports the end of list. This script contains by default commands for downloading selected messages using the <b>axgetmail (1)</b> utility and deleting the old messages using the <b>msgcleanup (1)</b> utility.</dd> 
<dt><b>-m number</b></dt> 
<dd>Sets the first message number to request. This is useful when running the daemon for the first time.</dd> 
<dt><b>-n</b></dt> 
<dd>Disables sending requests to each home BBS when daemon starts. The default is on.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>FILES</h2>
<p>/var/ax25/ulistd/* <br/> /etc/ax25/ulistd.conf <br/> /etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4) <b>axgetlist</b>(1) <b>axgetmail</b>(1) <b>msgcleanup</b>(1)</p> <h2>AUTHOR</h2>
<p>Radek Burget OK2JBG &lt;radkovo@centrum.cz&gt;</p>
