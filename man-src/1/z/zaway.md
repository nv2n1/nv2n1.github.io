---
title: "zaway(1)"
name: "zaway"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zaway/"
description: "zaway – tell other people via Zephyr that you aren't around"
---

<p>zaway – tell other people via Zephyr that you aren't around</p> <h2>SYNOPSIS</h2>
<pre><code>zaway [ OPTIONS ] [ FILE ]</code></pre><h2>DESCRIPTION</h2>
<p><i>zaway</i> provides a way for you to automatically send replies when other people contact you using <i>zwrite(1). zaway</i> subscribes itself to class &quot;MESSAGE&quot;, instance &quot;*&quot;, so that it can monitor your incoming messages. It does not affect the operation of any other client receiving messages. <i>zaway</i> is typically run when you are leaving your terminal or display temporarily. <i>zaway</i> usually never exits; when you return to your terminal you should type the interrupt character (usually ^C) in order to make <i>zaway</i> exit.</p> <h3>OPTIONS</h3>
<dl> 
<dt><i>-m STRING</i></dt> 
<dd>Use STRING as the body of the auto-reply message. Any message file (specified on the command line or the default) is ignored.</dd> 
<dt><i>-w</i></dt> 
<dd>Watch the invoking user's location status. If the user is locatable anywhere, no auto-replies will be sent.</dd> 
<dt><i>-h</i></dt> 
<dd>Displays a short usage message and exits.</dd>
</dl>
<p><i>zaway</i> uses a message file (which defaults to $HOME/.away) to describe what reponses should be sent to which senders. The general format of this file is:</p>

<pre>	&gt;name
	&gt;name
	message
	&gt;name
	message</pre>
<p>Any number of user names may be specified preceding the message to send to those senders. If a user name appears more than once, the message will be a concatenation of each of the appropriate messages. There are two special names: &quot;*&quot; indicates that the following message should be sent to all senders and &quot;%&quot; indicates that the following message should only be sent if the user name has not matched yet.</p>
<p>If no file is specified, and no default file can be found, the following message is returned:</p>
<p> <br/> I'm sorry, but I am currently away from the terminal and am not able to receive your message. <br/>
</p>
<p>If a user name does not match any of those listed in the file, and no &quot;*&quot; or &quot;%&quot; field is specified, no return message is sent. All messages are preceded by a signature &quot;Automated reply:&quot;. To avoid loops, messages are not sent in response to messages beginning with an &quot;Automated reply:&quot; signature or sent by the same Kerberos principal as the user running <i>zaway.</i></p>
 <h2>SAMPLE FILE</h2>
<pre>&gt;eichin
&gt;tony
Hi there guys!  I'm in the other room right now.
I'll be back in 5 minutes or so.
&gt;jruser
Sorry, but I'm gone for the day...
&gt;%
Hello...I'm not sure who you are.  I'll be back soon,
though.
&gt;*
This message comes to you compliments of zaway!</pre>
<p>The final &quot;compliments&quot; message will be included in all messages, whereas the &quot;I'm not sure&quot; message will only be included in messages that are not from &quot;eichin&quot;, &quot;tony&quot;, or &quot;jruser&quot;.</p> <h2>FILES</h2>
<p>$HOME/.away</p> <h2>SEE ALSO</h2>
<p>zephyr(1), zwgc(1), zwrite(1), zhm(8), zephyrd(8) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>AUTHOR</h2>
<p>Robert S. French (MIT-Project Athena)</p> <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>
