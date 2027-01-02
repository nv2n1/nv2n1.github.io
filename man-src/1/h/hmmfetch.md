---
title: "hmmfetch(1)"
name: "hmmfetch"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmfetch/"
description: "hmmfetch – retrieve profiles from a file"
---

<p>hmmfetch – retrieve profiles from a file</p>
 <h2>SYNOPSIS</h2>
<pre><code>hmmfetch [options] hmmfile key
 (retrieve HMM named key)
hmmfetch -f [options] hmmfile keyfile
 (retrieve all HMMs listed in keyfile)
hmmfetch --index [options] hmmfile
 (index hmmfile for fetching)</code></pre><h2>DESCRIPTION</h2>
<p>Quickly retrieves one or more profile HMMs from an <i>hmmfile</i> (a large Pfam database, for example).</p>

<p>For maximum speed, the <i>hmmfile</i> should be indexed first, using <b>hmmfetch --index</b>. The index is a binary file named <i>hmmfile</i>.ssi. However, this is optional, and retrieval will still work from unindexed files, albeit much more slowly.</p>

<p>The default mode is to retrieve a single profile by name or accession, called the <i>key</i>. For example:</p>

<pre>    <b>% hmmfetch Pfam-A.hmm Caudal_act</b>
    <b>% hmmfetch Pfam-A.hmm PF00045</b></pre>

<p>With the <b>-f</b> option, a <i>keyfile</i> containing a list of one or more keys is read instead. The first whitespace-delimited field on each non-blank non-comment line of the <i>keyfile</i> is used as a <i>key</i>, and any remaining data on the line is ignored. This allows a variety of whitespace delimited datafiles to be used as a <i>keyfile</i>.</p>

<p>When using <b>-f</b> and a <i>keyfile</i>, if <b>hmmfile</b> has been indexed, the keys are retrieved in the order they occur in the <i>keyfile</i>, but if <b>hmmfile</b> isn't indexed, keys are retrieved in the order they occur in the <b>hmmfile</b>. This is a side effect of an implementation that allows multiple keys to be retrieved even if the <b>hmmfile</b> is a nonrewindable stream, like a standard input pipe.</p>

<p>In normal use (without <b>--index</b> or <b>-f</b> options), <i>hmmfile</i> may be '-' (dash), which means reading input from stdin rather than a file. With the <b>--index</b> option, <i>hmmfile</i> may not be '-'; it does not make sense to index a standard input stream. With the <b>-f</b> option, either <i>hmmfile</i> or <i>keyfile</i> (but not both) may be '-'. It is often particularly useful to read <i>keyfile</i> from standard input, because this allows use to use arbitrary command line invocations to create a list of HMM names or accessions, then fetch them all to a new file, just with one command.</p>

<p>By default, fetched HMMs are printed to standard output in HMMER3 format.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-f</b></dt> 
<dd>The second commandline argument is a <i>keyfile</i> instead of a single <i>key</i>. The first field on each line of the <i>keyfile</i> is used as a retrieval <i>key</i> (an HMM name or accession). Blank lines and comment lines (that start with a # character) are ignored.  </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Output HMM(s) to file <i>&lt;f&gt;</i> instead of to standard output.  </dd> 
<dt><b>-O</b></dt> 
<dd>Output one retrieved HMM (by <i>key</i>) to a file named <i>key</i>. This is a convenience for saving some typing: instead of <pre> <b>% hmmfetch -o RRM_1 hmmfile RRM_1</b></pre> you can just type <pre> <b>% hmmfetch -O hmmfile RRM_1</b></pre> The <b>-O</b> option only works if you're retrieving a single profile; it is incompatible with <b>-f.</b>     </dd> 
<dt><b>--index</b></dt> 
<dd>Instead of retrieving one or more profiles from <i>hmmfile</i>, index the <i>hmmfile</i> for future retrievals. This creates a <i>hmmfile</i>.ssi binary index file.    </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
