---
title: "affsegment(1)"
name: "affsegment"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affsegment/"
description: "affsegment – segment manipulation tool"
---

<p><b>affsegment </b>- segment manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>affsegment [options] file1.aff [file2.aff ...]</code></pre><h2>DESCRIPTION</h2>
<p>This is a segment manipulation tool.</p>
<p>This file is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible file format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<p>Options:</p> <dl> 
<dt><b><b>-c</b></b></dt> 
<dd>Create AFF files if they do not exist.</dd> 
<dt><b><b>-ssegval</b></b></dt> 
<dd>Sets the value of a segment; may be repeated.</dd> 
<dt><b><b>-psegname</b></b></dt> 
<dd>Prints the contents of the segment name for each file.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Just print the version number and exit.</dd> 
<dt><b><b>-dname</b></b></dt> 
<dd>Delete segment 'name'.</dd> 
<dt><b><b>-h</b>, -?</b></dt> 
<dd>Print this message.</dd> 
<dt><b><b>-Q</b></b></dt> 
<dd>interpert 8-byte segments as a 64-bit value.</dd> 
<dt><b><b>-A</b></b></dt> 
<dd>Print the 32-bit arg, not the segment value.</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>Print the segment as a hex string.</dd>
</dl> <p>Setting the segment values:</p> <dl> 
<dt><b><b>-sname</b>=-</b></dt> 
<dd>Take the new value of segment 'name' from stdin.</dd> 
<dt><b><b>-sname</b>=val</b></dt> 
<dd>Sets segment 'name' to be 'val'.</dd> 
<dt><b><b>-sname</b>=&lt;val</b></dt> 
<dd>Sets segment 'name' to be contents of file 'val'</dd>
</dl> <p>Setting the segment args:</p> <dl> 
<dt><b><b>-sname</b>/arg</b></dt> 
<dd>Sets segment 'name' arg to be 'arg' (may be repeated).</dd>
</dl> <p>Setting both the segment value and the arg:</p> <dl> 
<dt><b><b>-sname</b>/arg=val</b></dt> 
<dd>Sets both arg and val for segment 'name'. <b>-sname</b>/arg=&lt;file Sets the arg and take contents from file 'file'.</dd> 
<dt><b><b>-sname</b>/arg=-</b></dt> 
<dd>Sets the arg of segment 'name' and take the contents from stdin.</dd>
</dl> <h2>NOTES</h2>
<p>All deletions are done first, then all updates. Don't specify the same segment twice on one command line.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
