---
title: "crashwrite(1)"
name: "crashwrite"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashwrite/"
description: "crashwrite – Creates PKT file from text file"
---

<p>crashwrite – Creates PKT file from text file</p> <h2>SYNOPSIS</h2>
<pre><code>crashwrite DIR directory [FROMNAME string] [FROMADDR node] [TONAME string] [TOADDR node] [SUBJECT string] [AREA area] [ORIGIN origin] [TEXT filename] [NOMSGID] [FILEATTACH] [PKTFROMADDR node] [PKTTOADDR node] PASSWORD [string]</code></pre><h2>DESCRIPTION</h2>
<p>CrashWrite reads a text file and creates a .pkt file that can be processed by CrashMail. This can be used to post announcements and other messages in areas. The best way to use CrashWrite is to let it generate packets in a separate directory and then toss them with TOSSDIR NOSECURITY.</p>
<p>There are many keywords for CrashWrite. All keywords are optional except for DIRECTORY. If you do not enter a keyword, a default value will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>FROMNAME string</i></dt> 
 
<dt><i>FROMADDR node</i></dt> 
 
<dt><i>TONAME string</i></dt> 
 
<dt><i>TOADDR node</i></dt> 
 
<dt><i>SUBJECT string</i></dt> 
<dd>Use these keywords to set the header of the message. You only need to enter TONAME and TOADDR for netmails.</dd> 
<dt><i>PKTFROMADDR node</i></dt> 
 
<dt><i>PKTTOADDR node</i></dt> 
<dd>Use these if you want to set the origin and destination address of the packet to something other than the origin and destination address of the message inside the packet. If you do not specify these keywords, FROMADDR and TOADDR will be used for the packet as well.</dd> 
<dt><i>PASSWORD string</i></dt> 
<dd>You can use this keyword to set a password for the packet. The maximum length of the password is eight characters.</dd> 
<dt><i>AREA area</i></dt> 
<dd>The area the message should be posted in. If you do not enter an area, the message will be sent as a netmail.</dd> 
<dt><i>ORIGIN origin</i></dt> 
<dd>The origin line for the message. This keyword has no effect for netmail messages.</dd> 
<dt><i>DIR directory</i></dt> 
<dd>The directory where the packet should be placed.</dd> 
<dt><i>TEXT filename</i></dt> 
<dd>The name of a text file that should be included as the message text.</dd> 
<dt><i>NOMSGID</i></dt> 
<dd>Prevents CrashWrite from adding a MSGID line.</dd> 
<dt><i>FILEATTACH</i></dt> 
<dd>Sets the file-attach flag for netmails. The filename should be put in the subject line.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crashmail</b>(1)</p> <h2>AUTHOR</h2>
<p>CrashMail is written by Johan Billing &lt;billing@df.lth.se&gt;</p>
<p>This manual page was written by Peter Karlsson &lt;peter@softwolves.pp.se&gt;</p>
