---

title: "nntpget(1)"
name: "nntpget"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nntpget/"
description: "nntpget – Get Usenet articles from a remote NNTP server"
---

<p>nntpget – Get Usenet articles from a remote NNTP server</p> <h2>SYNOPSIS</h2>
<pre><code>nntpget [-ov] [-f file] [-n newsgroups] [-t timestring] [-u file] host</code></pre><h2>DESCRIPTION</h2>
<p><b>nntpget</b> connects to the NNTP server at the specified <i>host</i> and retrieves articles from it. The Message-IDs of the desired articles are read from standard input. The articles are sent to standard output.</p>
<p>Instead of reading Message-IDs from standard output, the <b>-f</b>, <b>-n</b>, <b>-t</b> and <b>-u</b> options make use of the &quot;NEWNEWS&quot; command, which may not be available on the remote server. Only one of the <b>-f</b>, <b>-t</b> or <b>-u</b> option may be given at the same time; <b>-n</b> can be specified only if one of the other three options is in use.</p>
<p>If authentication credentials are present for the remote server in the <i>passwd.nntp</i> file in <i>pathetc</i>, then <b>nntpget</b> will use them to authenticate.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>The list of article Message-IDs is normally read from standard input. If this option is used, then a &quot;NEWNEWS&quot; command is used to retrieve all articles newer than the modification date of the specified <i>file</i>.</dd> 
<dt><b>-n</b> <i>newsgroups</i></dt> 
<dd>If either the <b>-f</b>, <b>-t</b> or <b>-u</b> options are used, then this option may be used to limit the responses to only the newsgroups (if any) whose names match the list. The default is &quot;*&quot;, that is to say all newsgroups are wanted. <p>The <i>newsgroups</i> list can contain several patterns and wildmat characters. For instance &quot;misc.*,!*.test&quot; is a valid list that will be given to the &quot;NEWNEWS&quot; command.</p> </dd> 
<dt><b>-o</b></dt> 
<dd>This option may be used only if the command is executed on the host where the <b>innd</b> server is running. If this option is used, <b>nntpget</b> connects to the specified remote <i>host</i> to retrieve articles. Any article not present in the local <i>history</i> database is then fetched from the remote site and offered to the local server. <p>Articles are not written to standard output. Only processed Message-IDs are, if the <b>-v</b> option is also used.</p> </dd> 
<dt><b>-t</b> <i>timestring</i></dt> 
<dd>If this option is used, then the specified <i>timestring</i> is used as the time and date parameter to the &quot;NEWNEWS&quot; command. Only the articles arrived in the remote server since that timestamp are retrieved. <p>The <i>timestring</i> is specified as &quot;yyyymmdd hhmmss GMT&quot; where &quot;yyyy&quot; is the year, &quot;mm&quot; the month, &quot;dd&quot; the day of the month, &quot;hh&quot; the hours in the 24-hour clock, &quot;mm&quot; the minutes, and &quot;ss&quot; the seconds. The token &quot;GMT&quot; specifies that the date and time are given in Coordinated Universal Time.</p> </dd> 
<dt><b>-u</b> <i>file</i></dt> 
<dd>This option is like <b>-f</b> except that if the transfer succeeds, the file will be updated with a statistics line, modifying its timestamp so that it can be used in later invocations.</dd> 
<dt><b>-v</b></dt> 
<dd>If this option is used with <b>-o</b>, then the Message-ID of each article will be sent to standard output as it is processed.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; for InterNetNews. Rewritten into POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-innd/">innd</a>(8), <a href="/docs/linux/man/5-passwd-nntp/">passwd.nntp</a>(5).</p>
