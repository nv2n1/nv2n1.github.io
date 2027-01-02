---
title: "bntext(5)"
name: "bntext"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bntext/"
description: "bnmotd.txt, bnnews.txt bnissue.txt – messages for the Unix Battle.net daemon"
---

<p>bnmotd.txt, bnnews.txt bnissue.txt – messages for the Unix Battle.net daemon</p> <h2>DESCRIPTION</h2>
<p>The file <i>bnmotd.txt</i> contains text displayed by <b>bnetd</b>(1), when users first log into the server.</p>
<p>The file <i>bnnews.txt</i> contains text displayed when the user uses the /news chat command.</p>
<p>The files consist of raw text with printf-style formatting escapes. Each line of a file can contain a type formatter from the following list:</p> <dl> 
<dt><b>%B</b></dt> 
<dd>Use the broadcast attribute (???).</dd> 
<dt><b>%C</b></dt> 
<dd>Execute the line as if the user entered it as a command.</dd> 
<dt><b>%E</b></dt> 
<dd>Use the error attribute (red).</dd> 
<dt><b>%I</b></dt> 
<dd>Use the info attribute (yellow). This is the same was <b>%W.</b></dd> 
<dt><b>%M</b></dt> 
<dd>Normal chat message (white). This will appear as if the user said it.</dd> 
<dt><b>%T</b></dt> 
<dd>Emote chat message (???). This will appear as if the user said it.</dd> 
<dt><b>%W</b></dt> 
<dd>Use the warning attribute (yellow). This is the same was <b>%I.</b></dd>
</dl> <p>Within a line, any of the following format formatters may be used:</p> <dl> 
<dt><b>%%</b></dt> 
<dd>Expand to a literal percent sign (%).</dd> 
<dt><b>%a</b></dt> 
<dd>Expand to the number of accounts on the server.</dd> 
<dt><b>%c</b></dt> 
<dd>Expand to the number of channels on the server. This includes all permanent and current temporary channels.</dd> 
<dt><b>%g</b></dt> 
<dd>Expand to the number of games on the server. This includes both public and private (passworded) games.</dd> 
<dt><b>%h</b></dt> 
<dd>Expand to the hostname of the server (as returned by <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2)).</dd> 
<dt><b>%i</b></dt> 
<dd>Expand to this user's account ID number, formatted with a leading pound (#) sign and leading zeros.</dd> 
<dt><b>%l</b></dt> 
<dd>Expand to this user's current chat name which is usually the same</dd> 
<dt><b>%r</b></dt> 
<dd>Expand to the IP of the remote machine (the client).</dd> 
<dt><b>%t</b></dt> 
<dd>Expand to four character client tag.</dd> 
<dt><b>%u</b></dt> 
<dd>Expand to the number of users logged into the server.</dd> 
<dt><b>%v</b></dt> 
<dd>Expand to the version number of the server.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b>bnetd</b>(1)</dt> 

</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Ross Combs (<i>ross@bnetd.org</i>)</dt> 

</dl>
