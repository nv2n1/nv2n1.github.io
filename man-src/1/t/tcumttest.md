---

title: "tcumttest(1)"
name: "tcumttest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcumttest/"
description: "tcutest – test cases of the on-memory database API"
---

<p>tcutest – test cases of the on-memory database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcumttest</b>' is a utility for facility test under multi-thread situation. This command is used in the following format. `<i>rnum</i>' specifies the number of iterations. `<i>bnum</i>' specifies the number of buckets.</p>

<p><br/>
<b>tcumttest combo </b>[<b>-rnd</b>]<b> </b><i>tnum</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b></b>]<b></b></p><p>Peform storing, retrieving, and removing in turn.</p><p><br/>
<b>tcumttest typical </b>[<b>-nc</b>]<b> </b>[<b>-rr </b><i>num</i><b></b>]<b> </b><i>tnum</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b></b>]<b></b></p><p>Perform typical operations selected at random.</p> <p>Options feature the following.</p>

<p><b>-rnd</b> : select keys at random.
<br/>
<b>-nc</b> : omit the comparison test.
<br/>
-rr <i>num</i> : specify the ratio of reading operation by percentage.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcutest/">tcutest</a></b>(1), <b><a href="/docs/linux/man/1-tcucodec/">tcucodec</a></b>(1), <b><a href="/docs/linux/man/3-tcutil/">tcutil</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
