---
title: "bpm-graph(1)"
name: "bpm-graph"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bpm-graph/"
description: "bpm-tools – calculate the tempo of music files"
---

<p>bpm-tools – calculate the tempo of music files</p>
 <h2>SYNOPSIS</h2>
<p>bpm-tag [options] file</p><p>bpm-graph file</p><p>bpm [options] &lt; file.raw</p><h2>DESCRIPTION</h2>
<p>The <b>bpm-tools</b> commands are used to automatically calculate the tempo (in beats-per-minute) of music, optionally displaying an analysis and adding it to file 'tags'. The data from these tags can be especially useful for navigating a music library in DJ software such as <b>xwax(1).</b></p>
<p>The <b>bpm</b> command implements the algorithm on raw data, but the most commonly used command is <b>bpm-tag.</b></p>
 <h2>OPTIONS</h2>
<p>Options are described by the commands themselves. Use one of the following for more information:</p>

<p>bpm-tag -h</p><p>bpm-graph -h</p>
<p>bpm -h</p>  <h2>EXAMPLES</h2>
<p>Tag a file with its tempo:</p>

<p>bpm-tag &quot;Daft Punk - Get Lucky.mp3&quot;</p>

<p>Calculate and display the tempo of a file without modifying it:</p>

<p>bpm-tag -f -n &quot;Gwen Guthrie - Padlock.flac&quot;</p>

<p>Tag a file, with a hint to look for a fast tempo:</p>

<p>bpm-tag -m 120 -x 200 &quot;Roni Size - Brown Paper Bag.oga&quot;</p>
 <h2>HOMEPAGE</h2>
<p>http://www.pogo.org.uk/~mark/bpm-tools/</p>
 <h2>AUTHOR</h2>
<p>Mark Hills &lt;mark@xwax.org&gt;</p>
