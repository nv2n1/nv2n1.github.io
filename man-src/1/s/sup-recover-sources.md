---
title: "sup-recover-sources(1)"
name: "sup-recover-sources"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-recover-sources/"
description: "sup-recover-sources – rebuild a lost Sup source configuration file"
---

<p>sup-recover-sources – rebuild a lost Sup source configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>sup-recover-sources [options] [source uri...]</code></pre><h2>DESCRIPTION</h2>
<p>Rebuilds a lost sources.yaml file by reading messages from a list of sources and determining, for each source, the most prevalent 'source_id' field of messages from that source in the index.</p>
<p>The only non-deterministic component to this is that if the same message appears in multiple sources, those sources may be mis-diagnosed by this program.</p>
<p>If the first N messages (--scan-num below) all have the same source_id in the index, the source will be added to sources.yaml. Otherwise, the distribution will be printed, and you will have to add it by hand.</p>
<p>The offset pointer into the sources will be set to the end of the source, so you will have to run sup-import --rebuild for each new source after doing this.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--unusual</b></dt> 
<dd>Mark sources as 'unusual'. Only usual sources will be polled by hand (default: false)</dd>
</dl>

<dl> 
<dt><b>--archive</b></dt> 
<dd>Mark sources as 'archive'. New messages from these sources will not appear in the inbox (default: false)</dd>
</dl>

<dl> 
<dt><b>--scan-num N</b></dt> 
<dd>Number of messages to scan per source (default: 10)</dd>
</dl>

<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message</dd>
</dl>
 <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.sup/sources.yaml</b></dt> 
<dd>Configuration file for Sup mail sources</dd>
</dl>
 <h2>SEE ALSO</h2>
<p>sup(1), sup-config(1), sup-add(1), sup-import(1)</p> <h2>REPORTING BUGS</h2>
<p>You are welcome to submit bug reports to the Sup issue tracker, located at</p>
<p>&lt;https://github.com/sup-heliotrope/sup/issues&gt;</p> <h2>CONTACT INFORMATION</h2>
<dl> 
<dt><b>The Sup web page:</b></dt> 
<dd>&lt;http://supmua.org/&gt;</dd>
</dl>

<dl> 
<dt><b>Code repository:</b></dt> 
<dd>&lt;https://github.com/sup-heliotrope/sup/&gt;</dd>
</dl>

<dl> 
<dt><b>Sup Wiki:</b></dt> 
<dd>&lt;https://github.com/sup-heliotrope/sup/wiki/&gt;</dd>
</dl>

<dl> 
<dt><b>Sup IRC channel:</b></dt> 
<dd>#sup @ freenode.net</dd>
</dl>

<dl> 
<dt><b>Mailing list:</b></dt> 
<dd>supmua@googlegroups.com</dd>
</dl> <p>supmua+subscribe@googlegroups.com</p>
<p>Archives: &lt;https://groups.google.com/d/forum/supmua/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2009 William Morgan &lt;mworgan-sup@masanjin.net&gt;</p>
<p>Copyright @ 2013-2014 Sup developers</p>
<p>Permission is granted to copy and distribute this manual under the terms of the GNU General Public License; either version 2 or (at your option) any later version.</p> <h2>AUTHORS</h2>
<p>Sup was originally written by William Morgan &lt;wmorgan-sup@masanjin.net&gt; and is now developed and maintained by the Sup developers.</p>
