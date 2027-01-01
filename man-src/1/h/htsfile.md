---

title: "htsfile(1)"
name: "htsfile"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htsfile/"
description: "htsfile – identify high-throughput sequencing data files"
---

<p>htsfile – identify high-throughput sequencing data files</p> <h2>SYNOPSIS</h2>
<pre><code>htsfile [-chHv] FILE...
htsfile --copy [-v] FILE DESTFILE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>htsfile</b> utility attempts to identify what kind of high-throughput sequencing data files the specified files are, and provides minimal viewing capabilities for some kinds of data file.</p>
<p>It can identify sequencing data files such as SAM, BAM, and CRAM; variant calling data files such as VCF and BCF; index files used to index these data files; and compressed versions of many of them.</p>
<p>For each <i>FILE</i> given, <b>htsfile</b> prints a description of the file format determined, using similar keyword conventions to <b><a href="/docs/linux/man/1-file/">file</a></b>(1): &quot;text&quot; indicates a textual file that can probably be viewed on a terminal; &quot;data&quot; indicates binary data; &quot;sequence&quot;, &quot;variant calling&quot;, and &quot;index&quot; indicate different categories of data file. When it can be identified, the name of the particular file format (such as &quot;BAM&quot; or &quot;VCF&quot;) is printed at the start of the description.</p>
<p>When used to view file contents as text, <b>htsfile</b> can optionally show only headers or only data records, but has no other filtering capabilities. Use <b>samtools</b> or <b>bcftools</b> if you need more extensive viewing or filtering capabilities.</p>
<p>Alternatively, when <b>--copy</b> is used, <b>htsfile</b> takes exactly two arguments and performs a byte-for-byte copy from <i>FILE</i> to <i>DESTFILE</i>. This is similar to <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1), but HTSlib's remote file access facilities are available for both source and destination.</p>
<p>The following options are accepted:</p>
<dl> 
<dt><b>-c</b>, <b>--view</b></dt> 
<dd>Instead of identifying the specified files, display a textual representation of their contents on standard output.</dd>
<dd>By default, <b>--view</b> refuses to display files in unknown formats. When <b>--verbose</b> is also given, the raw contents of such files are displayed, with non-printable characters shown via C-style &quot;\x&quot; hexadecimal escape sequences.</dd></dl>
<dl> 
<dt><b>-C</b>, <b>--copy</b></dt> 
<dd>Instead of identifying or displaying the specified files, copy the source <i>FILE</i> to the destination <i>DESTFILE</i>. Only <b>--verbose</b> may be used in conjunction with <b>--copy</b>.</dd> 
<dt><b>-h</b>, <b>--header-only</b></dt> 
<dd>Display data file headers only. Implies <b>--view</b>.</dd> 
<dt><b>-H</b>, <b>--no-header</b></dt> 
<dd>When viewing files, display data records only.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display additional warnings and diagnostic messages. Using <b>--verbose</b> repeatedly further raises the verbosity.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-bcftools/">bcftools</a></i>(1), <i><a href="/docs/linux/man/1-file/">file</a></i>(1), <i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
