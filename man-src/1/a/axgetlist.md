---
title: "axgetlist(1)"
name: "axgetlist"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axgetlist/"
description: "axgetlist – read the message list from the BBS"
---

<p>axgetlist – read the message list from the BBS</p> <h2>SYNOPSIS</h2>
<pre><code>axgetlist [-b bbsname] [-s startnum]</code></pre><h2>DESCRIPTION</h2>
<p><b>Axgetlist</b> works as a replacement of <b>ulistd(8)</b> for those users who don´t have permission to use the unproto lists or who find it unreliable. Axgetlist connects the home BBS, sends the commands for getting the list of new messages and adds it to the same file as ulistd does. This allows one to use all the mail utilities the same way as with ulistd.</p>
<p>Each BBS can use different format of message lists. The format for your BBS must be carefuly specified in the configuration file <b>/etc/ax25/axgetlist.conf</b> (see the example configuration file for more information).</p> <h2>AUTHORIZATION</h2>
<p>After the successful connect to the BBS <b>axgetlist</b> attempts to execute the script <b>/var/ax25/auth_agent</b> and redirects its stdin and stdout to the BBS. The BBS callsign is passed as the first command line argument. The script should take actions needed for user's authorization to the BBS. When the script execution fails, <b>axgetlist</b> continues downloading the message list without authorization.</p> <h2>FILES</h2>
<p>/etc/ax25/axgetlist.conf <br/> /etc/ax25/axports <br/> /var/ax25/auth_agent <br/> /var/ax25/ulistd/*</p> <h2>SEE ALSO</h2>
<p><b>ulistd</b>(8) <b>axgetmsg</b>(1) <b>msgcleanup</b>(1) <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4)</p> <h2>AUTHOR</h2>
<p>Radek Burget OK2JBG &lt;radkovo@centrum.cz&gt;</p>
