---
title: "tag(3)"
name: "tag"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tag/"
description: "tag – Manipulate tagged files"
---

<p>tag – Manipulate tagged files</p> <h2>SYNOPSIS</h2>
<pre><code>tag option ?arg arg ...?</code></pre><h2>DESCRIPTION</h2>
<p>The tag procedure provides a number of options for manipulating tagged files.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt>tag readfile filename</dt> 
<dd> <p>Reads the file with the given filename and returns a list where each list element is a tag record, which is represented by a list of label-value pairs, or label-value-endlabel triples.</p> <p>The tag header is the first element returned.</p>  </dd> 
<dt>tag writefile filename list</dt> 
<dd> <p>Takes a list in the format used internally in tcl programs for tagged data and writes it as a tagged file.</p>  </dd> 
<dt>tag extract list tests</dt> 
<dd> <p>Takes a list in tagged format, and a list of conditions, and returns a new list in tagged format which contains those tag records which match the conditions.</p> <p>The tests is a list of test items, each of which is a list of the form { labelname condition matchvalue }</p> <p>The conditions are</p> </dd> 
<dt><i>==</i></dt> 
<dd>String equals</dd> 
<dt><i>!=</i></dt> 
<dd>String not equal</dd> 
<dt><i>&lt;=</i></dt> 
<dd>Less than or equal</dd> 
<dt><i>-in</i></dt> 
<dd>Is the test value a member of the list given as the matchvalue</dd> 
<dt><i>-contains</i></dt> 
<dd>Does the match value contain the test value as a case insensitive substring.</dd> 
<dt><i>-earlier</i></dt> 
<dd>Date earlier</dd> 
<dt><i>-later</i></dt> 
<dd>Date later - dates are in ISO format (yyyy-mm-dd [hh:mm:ss]).</dd> 
<dt><i>-exists</i></dt> 
<dd>Does the label exist in this record.   </dd>
</dl> <h2>BUGS</h2>
<p>tag readfile reads the whole file into memory before turning it into a list. Should be more memory efficient.</p>
<p>The -earlier and -later comparisons require TCL8.3</p>
 <h2>AUTHOR</h2>
<p>John Lines (john+taglog@paladyn.org)</p>
