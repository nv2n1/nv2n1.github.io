---

title: "tcutest(1)"
name: "tcutest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcutest/"
description: "tcutest – test cases of the utility API"
---

<p>tcutest – test cases of the utility API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcutest</b>' is a utility for facility test and performance test. This command is used in the following format. `<i>rnum</i>' specifies the number of iterations. `<i>anum</i>' specifies the initial number of elements of array. `<i>bnum</i>' specifies the number of buckets.</p>

<p><br/>
<b>tcutest xstr </b><i>rnum</i><b></b></p><p>Perform test of extensible string.</p><p><br/>
<b>tcutest list </b>[<b>-rd</b>]<b> </b><i>rnum</i><b> </b>[<b></b><i>anum</i><b></b>]<b></b></p><p>Perform test of array list.</p><p><br/>
<b>tcutest map </b>[<b>-rd</b>]<b> </b>[<b>-tr</b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dai</b>|<b>-dad</b>|<b>-dpr</b>]<b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b></b>]<b></b></p><p>Perform test of hash map.</p><p><br/>
<b>tcutest tree </b>[<b>-rd</b>]<b> </b>[<b>-tr</b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dai</b>|<b>-dad</b>|<b>-dpr</b>]<b> </b><i>rnum</i><b></b></p><p>Perform test of ordered tree.</p><p><br/>
<b>tcutest mdb </b>[<b>-rd</b>]<b> </b>[<b>-tr</b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dai</b>|<b>-dad</b>|<b>-dpr</b>]<b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b></b>]<b></b></p><p>Perform test of on-memory hash database.</p><p><br/>
<b>tcutest ndb </b>[<b>-rd</b>]<b> </b>[<b>-tr</b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-dk</b>|<b>-dc</b>|<b>-dai</b>|<b>-dad</b>|<b>-dpr</b>]<b> </b><i>rnum</i><b></b></p><p>Perform test of on-memory tree database.</p><p><br/>
<b>tcutest misc </b><i>rnum</i><b></b></p><p>Perform test of miscellaneous routines.</p><p><br/>
<b>tcutest wicked </b><i>rnum</i><b></b></p><p>Perform updating operations of list and map selected at random.</p> <p>Options feature the following.</p>

<p><b>-rd</b> : perform the reading test also.
<br/>
<b>-tr</b> : perform the iterator test also.
<br/>
<b>-rnd</b> : select keys at random.
<br/>
<b>-dk</b> : use the function `tcxxxputkeep' instead of `tcxxxput'.
<br/>
<b>-dc</b> : use the function `tcxxxputcat' instead of `tcxxxput'.
<br/>
<b>-dai</b> : use the function `tcxxxaddint' instead of `tcxxxput'.
<br/>
<b>-dad</b> : use the function `tcxxxadddouble' instead of `tcxxxput'.
<br/>
<b>-dpr</b> : use the function `tcxxxputproc' instead of `tcxxxput'.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcumttest/">tcumttest</a></b>(1), <b><a href="/docs/linux/man/1-tcucodec/">tcucodec</a></b>(1), <b><a href="/docs/linux/man/3-tcutil/">tcutil</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
