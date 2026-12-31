---

title: "kcutiltest(1)"
name: "kcutiltest"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcutiltest/"
description: "kcutiltest – command line interface to test the utility functions"
---

<p>kcutiltest – command line interface to test the utility functions</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kcutiltest</b>' is a utility for facility test and performance test of the utility functions. This command is used in the following format. `<i>rnum</i>' specifies the number of iterations. `<i>path</i>' specifies the path of a file.</p>

<p><br/>
<b>kcutiltest mutex </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-iv </b><i>num</i><b></b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of lock primitives.</p><p><br/>
<b>kcutiltest cond </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-iv </b><i>num</i><b></b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of condition variable primitives.</p><p><br/>
<b>kcutiltest para </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-iv </b><i>num</i><b></b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of parallel processing.</p><p><br/>
<b>kcutiltest file </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-msiz </b><i>num</i><b></b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs test of the file system abstraction.</p><p><br/>
<b>kcutiltest lhmap </b>[<b>-rnd</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of doubly-linked hash map.</p><p><br/>
<b>kcutiltest thmap </b>[<b>-rnd</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of memory-saving hash map.</p><p><br/>
<b>kcutiltest talist </b>[<b>-rnd</b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of memory-saving array list.</p><p><br/>
<b>kcutiltest misc </b><i>rnum</i><b></b></p><p>Performs test of miscellaneous mechanisms.</p> <p>Options feature the following.</p>

<p><b>-th </b><i>num</i> : specifies the number of worker threads.
<br/>
<b>-iv </b><i>num</i> : specifies the interval between iterations.
<br/>
<b>-rnd</b> : performs random test.
<br/>
<b>-msiz </b><i>num</i> : specifies the size of the memory-mapped region.
<br/>
<b>-bnum </b><i>num</i> : specifies the number of buckets of the hash table.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kcutilmgr/">kcutilmgr</a></b>(1)</p>
