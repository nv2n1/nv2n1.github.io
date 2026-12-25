---

title: "combine(1)"
name: "combine"
section: "1"
letter: "c"
url: "/docs/linux/man/1-combine/"
description: "combine – combine sets of lines from two files using boolean operations"
---

<p>combine – combine sets of lines from two files using boolean operations</p> <h2>SYNOPSIS</h2>
<p>combine file1 and file2</p><p>combine file1 not file2</p><p>combine file1 or file2</p><p>combine file1 xor file2</p><p>_ file1 and file2 _</p><p>_ file1 not file2 _</p><p>_ file1 or file2 _</p><p>_ file1 xor file2 _</p><h2>DESCRIPTION</h2>
<p><b>combine</b> combines the lines in two files. Depending on the boolean operation specified, the contents will be combined in different ways:</p>
<dl> 
<dt>and</dt> 
<dd>Outputs lines that are in file1 if they are also present in file2.</dd> 
<dt>not</dt> 
<dd>Outputs lines that are in file1 but not in file2.</dd> 
<dt>or</dt> 
<dd>Outputs lines that are in file1 or file2.</dd> 
<dt>xor</dt> 
<dd>Outputs lines that are in either file1 or file2, but not in both files.</dd>
</dl>
<p>&quot;-&quot; can be specified for either file to read stdin for that file.</p>
<p>The input files need not be sorted, and the lines are output in the order they occur in file1 (followed by the order they occur in file2 for the two &quot;or&quot; operations). Bear in mind that this means that the operations are not commutative; &quot;a and b&quot; will not necessarily be the same as &quot;b and a&quot;. To obtain commutative behavior sort and uniq the result.</p>
<p>Note that this program can be installed as &quot;_&quot; to allow for the syntactic sugar shown in the latter half of the synopsis (similar to the test/[ command). It is not currently installed as &quot;_&quot; by default, but you can alias it to that if you like.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-join/">join</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Copyright 2006 by Joey Hess &lt;id@joeyh.name&gt;</p>
<p>Licensed under the GNU GPL.</p>
