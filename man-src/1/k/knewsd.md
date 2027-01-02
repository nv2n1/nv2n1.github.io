---
title: "knewsd(1)"
name: "knewsd"
section: "1"
letter: "k"
url: "/docs/linux/man/1-knewsd/"
description: "knewsd – a tiny nntp demon"
---

<p>knewsd – a tiny nntp demon</p> <h2>SYNOPSIS</h2>
<pre><code>knewsd [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>Knewsd is intended to be used with knews(1) to read news (in)directly from the spool directory or even from a mail folder hierarchy. It reads NNTP commands from standard input and writes replies to standard output. The following commands are implemented:</p>

<pre><b>ARTICLE [number]</b>
<b>BODY [number]</b>
<b>HEAD [number]</b></pre>
<p>Return the head and/or body of the current or the specified article. Message-id lookups are not supported.</p>
<p><b>GROUP newsgroup</b></p>
<p>Enters the given newsgroup.</p>
<p><b>HELP</b></p>
<p>Gives a list of the implemented commands.</p>
<p><b>LIST [active | newsgroups]</b></p>
<p>Lists the active file or the newsgroups file.</p>
<p><b>NEXT</b></p>
<p>Changes the current article pointer to the next article</p>
<p><b>POST</b></p>
<p>Post an article via the specified posting agent. If none has been specified, the reply will be '440 Posting not implemented.'</p>
<p><b>QUIT</b></p>
<p>Makes knewsd exit.</p>
<p><b>STAT number</b></p>
<p>Sets the current article pointer.</p>
<p><b>XOVER range</b></p>
<p>Returns the overview data for the specified range of articles.</p>
<p>Knewsd implements the 'xover' command either by using the overview files if present, or creating overview records on the fly, or a combination of both if the overview file is incomplete. In the latter case, if the -update flag is given, knewsd will update the overview files.</p>
 <h2>OPTIONS</h2>
<p>There is no need to spell out the entire option name, it is sufficient to give a unique prefix, such as -a for -active.</p>

<dl> 
<dt><b>-spool directory</b></dt> 
<dd>This is the spool directory. It must be specified, either at compile time or at run time.</dd> 
<dt><b>-active file</b></dt> 
<dd>This is the active file containing the newsgroups and the high and low article counts. If this is not specified, knews must be told not to try to read the active file.</dd> 
<dt><b>-newsgroups file</b></dt> 
<dd>This is the newsgroups file containing the group descriptions. It's entirely optional.</dd> 
<dt><b>-overview dir</b></dt> 
<dd>This can be used if the overview files reside in a different directory hierarchy than the spool directory.</dd> 
<dt><b>-update</b></dt> 
<dd>If this is set, knewsd will (try to) update any incomplete overview files it encounters. Not a good idea if you're reading a system wide spool directory.</dd> 
<dt><b>-postingagent agent</b></dt> 
<dd>If this is set, the 'agent' will be used to post articles. A possible agent is 'exec inews -h'. This command is interpreted by the shell, and it is important that it is exec'ed, so that knewsd may kill it on a broken pipe to prevent posting of duplicate or truncated articles. Knewsd will warn about this on startup.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This software is Copyright 1995, 1996 by Karl-Johan Johnsson.</p>
 <h2>SEE ALSO</h2>
<p>knews(1), <a href="/docs/linux/man/1-inews/">inews</a>(1)</p>
