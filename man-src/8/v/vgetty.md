---
title: "vgetty(8)"
name: "vgetty"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vgetty/"
description: "vgetty – voice extension to the mgetty+sendfax program"
---

<p>vgetty – voice extension to the mgetty+sendfax program</p>
 <h2>SYNOPSIS</h2>
<p>vgetty [options] ttydevice</p><p>vgetty is not meant to be run from the command line. It should be run from the /etc/inittab file so it can respawn after each call. Here is a typical inittab entry:</p><p>S0:345:respawn:/usr/sbin/vgetty ttyS0</p><p>If you already have a line in your inittab file which invokes mgetty, replace it with vgetty, since it replaces/extends its functionality.</p><h2>DESCRIPTION</h2>
<p><b>vgetty</b> is an extension to the mgetty+sendfax program which provides an interface to voice-capable modems. Use it to operate your modem as a simple answering machine or build your own sophisticated voice messaging system. <b>vgetty</b> handles all the voice-modem specific protocols, giving application programs a uniform, modem-independent voice library. Supported modems include many common serial modems from 3com/USRobotics, Elsa, Multitech, ZyXEL, and others. Caller ID and Distinctive Ring are supported provided you have subscribed to these services from your phone company. Software-based modems (winmodems) are not supported.</p>
<p><b>vgetty</b> comes with tools to convert au/wav/voc sound files to/from the format used by most supported modems. Basic editing and filtering of sound files is included as well. See <b><a href="/docs/linux/man/1-pvf/">pvf</a>(1)</b> for more information.</p> <h2>OPTIONS</h2>
<p><b>vgetty</b> accepts the same options as <b>mgetty.</b> The one's relevant to voice mode are given here. See <b><a href="/docs/linux/man/8-mgetty/">mgetty</a>(8)</b> for other options related to data and fax modes.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Use autobauding (change port speed to modem CONNECT speed). There is no voice modem that needs this, the option is just documented for completeness.</dd> 
<dt><b>-m 'expect send ...'</b></dt> 
<dd>Set the chat sequence that is used to initialize the modem. For an empty expect part, use empty double quotes (&quot;&quot;). Since the sequence contains spaces, you will have to enclose all of it in single quotes (''). Example: <p>vgetty -m '&quot;&quot; ATH0 OK'</p> </dd> 
<dt><b>-n &lt;rings&gt;</b></dt> 
<dd>Set the number of rings after which <b>vgetty</b> will answer the phone</dd> 
<dt><b>-s &lt;speed&gt;</b></dt> 
<dd>Set the serial port speed to use, e.g. &quot;-s 38400&quot;. This is the speed of communication between the computer and modem in bits/sec (baud).</dd> 
<dt><b>-x &lt;log level&gt;</b></dt> 
<dd>Set the log verbosity level. Zero (0) means no logging, six (6) is really noisy. Use level six (6) when sending problem reports to the maintainer. The log file is <i>/var/log/vgetty.ttyXX.</i></dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>vgetty</b> sets the following environment variables when calling external programs:</p>
<dl> 
<dt><b>CALLER_ID</b></dt> 
<dd>The caller's telephone number.</dd> 
<dt><b>CALLED_ID</b></dt> 
<dd>The number the caller has dialed. Useful for ISDN with multiple incoming phone numbers on the same physical line.</dd> 
<dt><b>CONNECT</b></dt> 
<dd>The connect string as reported by the modem (e.g. &quot;38400/V.32bis/V.42bis ... &quot;, etc.).</dd> 
<dt><b>DEVICE</b></dt> 
<dd>The tty device being used (e.g. &quot;ttyS0&quot;). Useful for handling multiple devices (&quot;messages on this line are for work, messages on the other line are personal&quot;).</dd>
</dl> <h2>RESOURCES</h2>
<p><b>vgetty</b> is included in the <b>mgetty+sendfax</b> distribution. For the latest release, go to:</p>
<p>ftp://alpha.greenie.net/mgetty/source</p>
<p>The <b>vgetty</b> maintainer's home page is at:</p>
<p>http://www-internal.alphanet.ch/~schaefer/vgetty.html</p>
<p>Send problem reports to:</p>
<p>vgetty-maintainer@alphanet.ch</p>
<p>For information on <b>mgetty,</b> go to:</p>
<p>http://alpha.greenie.net/mgetty</p>
<p>The <b>mgetty</b> mailing list is at mgetty@muc.de. The mailing list is mirrored to the de.alt.comm.mgetty newsgroup.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/mgetty+sendfax/voice.conf</i></dt> 
<dd>Main configuration file for <b>vgetty.</b> Many options here override the equivalents found in <i>/etc/mgetty+sendfax/mgetty.config</i></dd> 
<dt><i>/etc/nologin.ttyXX</i></dt> 
<dd>If this file exists, <b>vgetty</b> will not answer calls on device ttyXX.</dd> 
<dt><i>/var/log/vgetty.ttyXX</i></dt> 
<dd>Debug log file for <b>vgetty.</b></dd> 
<dt><i>/var/spool/voice/messages/Index</i></dt> 
<dd>List of greeting messages to use.</dd> 
<dt><i>/var/spool/voice/.code</i></dt> 
<dd>Access code for remote playback of messages using the dtmf.sh script</dd> 
<dt><i>/var/spool/voice/.flag</i></dt> 
<dd><b>vgetty</b> touches this file when a new message is received</dd> 
<dt><i>/var/spool/voice/.timestamp</i></dt> 
<dd>Used by the dtmf.sh script to record last time of message playback  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If <b>vgetty</b> doesn't work they way you think it should, check the log file. By default, it is located in <i>/var/log/vgetty.ttyXX</i> (for the vgetty process handling device ttyXX, e.g. ttyS0).</p> <h2>BUGS</h2>
<p><b>vgetty</b> supports most standard voice modems, but many modems are not fully compliant with relevant standards or contain firmware bugs. If you have problems, try upgrading your modem to the latest firmware revision. If you discover a bug with how <b>vgetty</b> reacts to your modem, please email the maintainer (vgetty-maintainer@alphanet.ch) describing your problem. Include relevant excerpts from the log file (set log level to six first), and details about your modem (including firmware revision) and operating system.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mgetty/">mgetty</a>(8), <a href="/docs/linux/man/1-pvf/">pvf</a>(1)</b></p> <h2>COPYRIGHT</h2>
<p><b>vgetty</b> is Copyright (c) 1997-2001 Marc Schaefer (schaefer@alphanet.ch) and many others, before and after.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This man page was written by Barry Stewart &lt;bstewart@smyrnacable.net&gt;, and has CVS version: $Id: vgetty.8,v 1.1 2001/12/22 18:43:22 marcs Exp $</p>
