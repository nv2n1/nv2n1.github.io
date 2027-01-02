---
title: "xadump(1)"
name: "xadump"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xadump/"
description: "xadump – low level access to a Recoll Xapian index."
---

<p>xadump – low level access to a Recoll Xapian index.</p> <h2>SYNOPSIS</h2>
<p>xadump [ -d &lt;dbdir&gt; ] [ -e &lt;outputencoding&gt; ] -i &lt;docid&gt; -D xadump [ -d &lt;dbdir&gt; ] [ -e &lt;outputencoding&gt; ] -i &lt;docid&gt; -X xadump [ -d &lt;dbdir&gt; ] [ -e &lt;outputencoding&gt; ] -i &lt;docid&gt; [ -x ] -T xadump [ -d &lt;dbdir&gt; ] [ -e &lt;outputencoding&gt; ] -i &lt;docid&gt; [ -x ] -r</p><p>xadump [ -d &lt;dbdir&gt; ] [ -e &lt;outputencoding&gt; ] -t &lt;term&gt; -E xadump [ -d &lt;dbdir&gt; ] [ -e &lt;outputencoding&gt; ] -t &lt;term&gt; -F xadump [ -d &lt;dbdir&gt; ] [ -e &lt;outputencoding&gt; ] -t &lt;term&gt; -P</p><p>xadump -T [ -f ] [ -n ] [ -l ]</p><p>xadump -q term [term ...]</p><h2>DESCRIPTION</h2>
<p>The <b>xadump</b> command is a low-level access and diagnostic tool for a Xapian index as organized by the Recoll indexer. The index directory to be used is specified with option <b>-d.</b></p>
<p>Options -D, -X, -T and -r take a single <b>docid</b> argument specified with option <b>-i.</b> <b>-D</b> displays the document data record. <b>-X</b> deletes all index data for the document. <b>-T</b> prints the term list for the document. Without a docid argument, this option will list the whole index term list. <b>-f</b> can be set to precede each term with its occurrence count (only if no docid is specified). <b>-n</b> can be set to omit the enclosing brackets. <b>-l</b> can be set to skip prefixed terms. <b>-r</b> prints the document text as reconstructed from index data.</p>
<p>When option <b>-x</b> is set, terms are printed with each character separated by a space, which can be useful to check some encoding issues.</p>
<p>Options -E, -F and -P all need a term argument, specified with <b>-t</b> &lt;term&gt;. <b>-E</b> performs a term existence test. <b>-F</b> retrieves the term frequency for the given term. <b>-P</b> displays the postings for the given term.</p>
<p>With option <b>-q,</b> xadump performs a simple AND query on the index, using the given term arguments.</p>
