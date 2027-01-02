---
title: "srf_list(1)"
name: "srf_list"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srf_list/"
description: "srf_list – Lists and/or counts the contents of an SRF file"
---

<p><b>srf_list</b> - Lists and/or counts the contents of an SRF file</p>
 <h2>SYNOPSIS</h2>
<pre><code>srf_list [options] srf_archive ...</code></pre><h2>DESCRIPTION</h2>
<p><b>srf_list</b> lists the filenames held within one or more SRF container. To simply count the contents rather than list them specify the <b>-c</b> option. Note that when in count-only mode if an index is present it will be used to determine the number of entries in the index and hence sequences in the SRF file. The index cannot be used when listing the filenames however as the index itself does not contain the full filenames.</p>
<p>Note that it is not possible to count sequences matching certain patterns or with specific flags set. <b>srf_info</b> is a more general purpose tool that may cover this.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Counts sequences instead of listing them. Note that this may be substantially faster than listing if an index exists.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. This gives summary count information per file rather than just the total at the end.</dd> 
<dt><b>-l</b></dt> 
<dd>Long format. When listing sequence names this also provides information on the position in the archive and the size of the sequence specific <i>data block</i> and the size of the shared <i>data</i> <i>block header</i>.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To count the total number of sequences in several SRF files:</p>

<pre>    srf_list -c *.srf</pre>

<p>To produce a &quot;fofn&quot; (file of filenames) for an SRF file:</p>

<pre>    srf_list foo.srf &gt; foo.fofn</pre>
 <h2>AUTHOR</h2>
<p>James Bonfield, Wellcome Trust Sanger Institute</p>
