---

title: "cbtest(1)"
name: "cbtest"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbtest/"
description: "cbtest – test cases for QDBM Cabin"
---

<p>cbtest – test cases for QDBM Cabin</p>
 <h2>SYNOPSIS</h2>
<pre><code>cbtest sort [-d] rnum
cbtest strstr [-d] rnum
cbtest list [-d] rnum
cbtest map [-d] rnum
cbtest wicked rnum
cbtest misc</code></pre><h2>DESCRIPTION</h2>
<p>The command `cbtest' is a utility for facility test and performance test. Measure the execution time of the command. This command is used in the following format. `rnum' specifies the number of records.</p>
<dl> 
<dt><b>cbtest sort [-d] rnum</b></dt> 
<dd>Perform test of sorting algorithms.</dd> 
<dt><b>cbtest sort [-d] rnum</b></dt> 
<dd>Perform test of string locating algorithms.</dd> 
<dt><b>cbtest list [-d] rnum</b></dt> 
<dd>Perform writing test of list.</dd> 
<dt><b>cbtest map [-d] rnum</b></dt> 
<dd>Perform writing test of map.</dd> 
<dt><b>cbtest wicked rnum</b></dt> 
<dd>Perform updating operations of list and map selected at random.</dd> 
<dt><b>cbtest misc</b></dt> 
<dd>Perform test of miscellaneous routines.</dd>
</dl>
<p>Options feature the following.</p>

<p><b>-d</b> : read and show data of the result.</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>qdbm</b>(3), <b>cabin</b>(3)</p>
 <h2>AUTHOR</h2>
<p>QDBM was written by Mikio Hirabayashi &lt;mikio@fallabs.com&gt;.</p>
