---
title: "procbatch(8)"
name: "procbatch"
section: "8"
letter: "p"
url: "/docs/linux/man/8-procbatch/"
description: "procbatch – Process an INN funnel file or innfeed-dropped file"
---

<p>procbatch – Process an INN funnel file or innfeed-dropped file</p> <h2>SYNOPSIS</h2>
<pre><code>procbatch [-hquv] [-c [-s spooldir]] [-d outdir] [-e peer] [-m [-t backlogdir]] batchfile</code></pre><h2>DESCRIPTION</h2>
<p><b>procbatch</b> will take an INN funnel or <i>innfeed-dropped</i> file and split it up by host for direct processing with <b>innfeed</b> or <b>innxmit</b>.</p>
<p>While funnel files will normally only be of interest after a crash, <b>innfeed</b> may drop articles for a variety of reasons, not all of which indicate a fundamental problem. For example, <b>innfeed</b> may drop articles when started and stopped in quick succession while INN processes a large number of control messages (a temporary indisposition), or when INN feeds it articles for a site that isn't in <i>innfeed.conf</i> (a misconfiguration).</p>
<p>Every running <b>innfeed</b> opens a file named <i>innfeed-dropped.&lt;id&gt;</i>, which should normally always be zero length and deleted on exit. If there are non-zero length files, <b>innfeed</b> has dropped some articles, and those dropped article files have to be processed or those articles will never be sent to peers. Though <b>news.daily</b> automatically process these files (invoking <b>procbatch</b>), it is also possible to do that manually. First make sure that the file doesn't correspond to a currently running <b>innfeed</b>, for example by calling &quot;ctlinnd flush innfeed!&quot;.</p>
<p>An INN funnel file, or an <i>innfeed-dropped</i> file, will usually be of the format:</p>

<pre>    pathname message-id peer1 peer2 peer3 ...
</pre>
<p>where <i>pathname</i> can alternatively be a storage API token.</p>
<p><b>procbatch</b> will break this file up into files named <i>peer1.tmp</i>, <i>peer2.tmp</i>, <i>peer3.tmp</i>, etc. of the format:</p>

<pre>    pathname message-id
</pre>
<p>These tape files will be sorted and stripped of duplicate entries. Simply renaming them to <i>peer1</i>, <i>peer2</i>, <i>peer3</i>, etc. in a running <b>innfeed</b>'s backlog directory will cause them to be picked up automatically by <b>innfeed</b> every <i>backlog-newfile-period</i> seconds (as set in <i>innfeed.conf</i>). Use the <b>-m</b> flag to have <b>procbatch</b> rename and move them into place automatically.</p>
<p>After running <b>procbatch</b>, you may want to make sure that every generated backlog file has a corresponding &quot;.lock&quot; file. Otherwise, <b>innfeed</b> doesn't have that site configured as a peer, meaning your <i>innfeed.conf</i> may need fixing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Check for the existence of an article before writing references to it to the tape files. Currently, this option can only be used with a tradspool article store. Using it with any other spool format will lead to all articles being dropped.</dd> 
<dt><b>-d</b> <i>outdir</i></dt> 
<dd>Put the output file(s) into the directory <i>outdir</i> (defaults to <i>pathtmp</i> as set in <i>inn.conf</i>). When also specifying <b>-m</b>, the temporary output files will still be put here before being moved into their final location.</dd> 
<dt><b>-e</b> <i>peer</i></dt> 
<dd>Only process entries for <i>peer</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a short help screen.</dd> 
<dt><b>-m</b></dt> 
<dd>Directly append to tape files in <b>innfeed</b>'s backlog directory.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode: only display error messages.</dd> 
<dt><b>-s</b> <i>spooldir</i></dt> 
<dd>Use <i>spooldir</i> as the location of the article spool (defaults to <i>patharticles</i> as set in <i>inn.conf</i>). This option has an effect only on a tradspool storage system when also specifying <b>-c</b>.</dd> 
<dt><b>-t</b> <i>backlogdir</i></dt> 
<dd>Use <i>backlogdir</i> as the location of the <b>innfeed</b> backlog directory (the directory where the created tape files will be put). Defaults to <i>pathspool</i>/innfeed. This option has an effect only when also specifying <b>-m</b>.</dd> 
<dt><b>-u</b></dt> 
<dd>Unlink the input batchfile after processing.</dd> 
<dt><b>-v</b></dt> 
<dd>Add verbosity.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Take the file <i>innfeed-dropped.B012345</i>, process its lines appending to tapefiles in <b>innfeed</b>'s backlog directory, and remove it when done. Be verbose while doing so:</p>

<pre>    procbatch -umv innfeed-dropped.B012345
</pre>
<p>Go through <i>innfeed-dropped.B012345</i> saving entries for &quot;peer1&quot; in <i>/tmp/peer1.tmp</i>, but only if the articles are still available in the local tradspool:</p>

<pre>    procbatch -e peer1 -d /tmp -c innfeed-dropped.B012345
</pre> <h2>BUGS</h2>
<p><b>procbatch</b> should be able to check for the existence of articles with any kind of article store, possibly using <b>grephistory</b>.</p> <h2>HISTORY</h2>
<p><b>procbatch</b> was written by James Brister and improved for speed by Clayton O'Neill.</p>
<p>This manual page was written by Florian Schlichting, with the help of a memo by Russ Allbery.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-innfeed/">innfeed</a>(8), <a href="/docs/linux/man/8-innxmit/">innxmit</a>(8), <a href="/docs/linux/man/8-news-daily/">news.daily</a>(8).</p>
