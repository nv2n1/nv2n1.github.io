---
title: "cmfetch(1)"
name: "cmfetch"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmfetch/"
description: "cmfetch – retrieve covariance model(s) from a file"
---

<p>cmfetch – retrieve covariance model(s) from a file</p>
 <h2>SYNOPSIS</h2>
<pre><code>cmfetch [options] &lt;cmfile&gt; &lt;key&gt;
(retrieves CM named &lt;key&gt;)
cmfetch -f [options] &lt;cmfile&gt; &lt;keyfile&gt;
(retrieves all CMs listed in &lt;keyfile&gt;)
cmfetch --index [options] &lt;cmfile&gt;
(indexes &lt;cmfile&gt; for fetching)</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves one or more CMs from an <i>&lt;cmfile&gt;</i> (a large Rfam database, for example).</p>

<p>To enable very fast retrieval, index the <i>&lt;cmfile&gt;</i> first, using <b>cmfetch --index.</b> The index is a binary file named <i>&lt;cmfile&gt;.ssi.</i></p>

<p>The default mode is to retrieve a single CM by name or accession, called the <i>&lt;key&gt;.</i> For example:</p>

<pre>  % cmfetch Rfam.cm tRNA
  % cmfetch Rfam.cm RF00005</pre>

<p>With the <i>-f</i> option, a <i>&lt;keyfile&gt;</i> containing a list of one or more keys is read instead. The first whitespace-delimited field on each non-blank non-comment line of the <i>&lt;keyfile&gt;</i> is used as a <i>&lt;key&gt;,</i> and any remaining data on the line is ignored. This allows a variety of whitespace delimited datafiles to be used as <i>&lt;keyfile&gt;s.</i></p>

<p>When using <i>-f</i> and a <i>&lt;keyfile&gt;,</i> if <b>&lt;cmfile&gt;</b> has been indexed, the keys are retrieved in the order they occur in the <i>&lt;keyfile&gt;,</i> but if <b>&lt;cmfile&gt;</b> isn't indexed, keys are retrieved in the order they occur in the <b>&lt;cmfile&gt;.</b> This is a side effect of an implementation that allows multiple keys to be retrieved even if the <b>&lt;cmfile&gt;</b> is a nonrewindable stream, like a standard input pipe.</p>

<p>In normal use (without <i>--index</i> or <i>-f</i> options), <i>&lt;cmfile&gt;</i> may be '-' (dash), which means reading input from <i>stdin</i> rather than a file. With the <i>--index</i> option, <i>&lt;cmfile&gt;</i> may not be '-'; it does not make sense to index a standard input stream. With the <i>-f</i> option, either <i>&lt;cmfile&gt;</i> or <i>&lt;keyfile&gt;</i> (but not both) may be '-'. It is often particularly useful to read <i>&lt;keyfile&gt;</i> from standard input, because this allows use to use arbitrary command line invocations to create a list of CM names or accessions, then fetch them all to a new file, just with one command.</p>

<p>By default, the CM is printed to standard output in Infernal-1.1 format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-f</b></dt> 
<dd>The second commandline argument is a <i>&lt;keyfile&gt;</i> instead of a single <i>&lt;key&gt;.</i> The first field on each line of the <i>&lt;keyfile&gt;</i> is used as a retrieval <i>&lt;key&gt;</i> (a CM name or accession). Blank lines and comment lines (that start with a # character) are ignored.  </dd> 
<dt><b>-o</b><i> &lt;f&gt;</i></dt> 
<dd>Output CM(s) to file <i>&lt;f&gt;</i> instead of to standard output.  </dd> 
<dt><b>-O</b></dt> 
<dd>Output CM(s) to individual file(s) named <i>&lt;key&gt;</i> instead of standard output.  </dd> 
<dt><b>--index</b></dt> 
<dd>Instead of retrieving one or more profiles from <i>&lt;cmfile&gt;,</i> index the <i>&lt;cmfile&gt;</i> for future retrievals. This creates a <i>&lt;cmfile&gt;.ssi</i> binary index file.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>infernal(1)</b> for a master man page with a list of all the individual man pages for programs in the Infernal package.</p>

<p>For complete documentation, see the user guide that came with your Infernal distribution (Userguide.pdf); or see the Infernal web page (http://eddylab.org/infernal/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your Infernal source distribution, or see the Infernal web page (http://eddylab.org/infernal/).</p>
 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
