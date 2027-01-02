---
title: "axgetmail(1)"
name: "axgetmail"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axgetmail/"
description: "axgetmail – automatically download messages from the F6FBB BBS"
---

<p>axgetmail – automatically download messages from the F6FBB BBS</p> <h2>SYNOPSIS</h2>
<pre><code>axgetmail &lt;bbs_callsign&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>Axgetmail</b> scans the message list of specified BBS and downloads all new messages that have a destination which belongs to the list of interesting bulletins. There can be a list for each BBS.</p>
<p>Bulletins are stored into <br/> <b>/var/ax25/mail/&lt;bbs_callsign&gt;/&lt;message_number&gt;</b> <br/> For downloading personal mail each callsign we want download mail for must have an entry in the <b>/etc/ax25/logins</b> file to enable axgetmail to determine the user whose home directory will be used for storing personal messages. The <b>HOMEDIR</b> argument in <b>axgetmail.conf</b> specifies the path relative to user's home directory where the personal mail will be stored. Personal messages are stored into the directory <br/> <b>$HOME/HOMEDIR/&lt;bbs_callsign&gt;</b> <br/> If the subdirectory for any BBS doesn't exist, no personal mail is downloaded for such user from the BBS.</p>
<p><b>Axgetmail</b> can be run automatically by <b>ulistd</b> utility. See ulistd(8).</p> <h2>AUTHORIZATION</h2>
<p>After the successful connect to the BBS <b>axgetmail</b> attempts to execute the script <b>/var/ax25/auth_agent</b> and redirects its stdin and stdout to the BBS. The BBS callsign is passed as the first command line argument. The script should take actions needed for user's authorization to the BBS. When the script execution fails, <b>axgetmail</b> continues downloading the messages without authorization.</p> <h2>FILES</h2>
<p>/etc/ax25/axgetmail.conf <br/> /etc/ax25/logins <br/> /etc/ax25/axports <br/> /var/ax25/auth_agent <br/> /var/ax25/ulistd/* <br/> /var/ax25/mail/*</p> <h2>SEE ALSO</h2>
<p><b>ulistd</b>(8) <b>axgetmsg</b>(1) <b>msgcleanup</b>(1) <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4)</p> <h2>AUTHOR</h2>
<p>Radek Burget OK2JBG &lt;radkovo@centrum.cz&gt;</p>
