---

title: "tchmttest(1)"
name: "tchmttest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tchmttest/"
description: "tchmttest – test cases of the hash database API"
---

<p>tchmttest – test cases of the hash database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tchmttest</b>' is a utility for facility test under multi-thread situation. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>tnum</i>' specifies the number of running threads. `<i>rnum</i>' specifies the number of iterations. `<i>bnum</i>' specifies the number of buckets. `<i>apow</i>' specifies the power of the alignment. `<i>fpow</i>' specifies the power of the free block pool.</p>

<p><br/>
<b>tchmttest write </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-as</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Store records with keys of 8 bytes. They change as `00000001', `00000002'...</p><p><br/>
<b>tchmttest read </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-wb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b></b></p><p>Retrieve all records of the database above.</p><p><br/>
<b>tchmttest remove </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b></b></p><p>Remove all records of the database above.</p><p><br/>
<b>tchmttest wicked </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-nc</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b></b></p><p>Perform updating operations selected at random.</p><p><br/>
<b>tchmttest typical </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-nc</b>]<b> </b>[<b>-rr </b><i>num</i><b></b>]<b> </b><i>path</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b></p><p>Perform typical operations selected at random.</p><p><br/>
<b>tchmttest race </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b></p><p>Perform race condition test.</p> <p>Options feature the following.</p>

<p><b>-tl</b> : enable the option `HDBTLARGE'.
<br/>
<b>-td</b> : enable the option `HDBTDEFLATE'.
<br/>
<b>-tb</b> : enable the option `HDBTBZIP'.
<br/>
<b>-tt</b> : enable the option `HDBTTCBS'.
<br/>
<b>-tx</b> : enable the option `HDBTEXCODEC'.
<br/>
<b>-rc </b><i>num</i> : specify the number of cached records.
<br/>
<b>-xm </b><i>num</i> : specify the size of the extra mapped memory.
<br/>
<b>-df </b><i>num</i> : specify the unit step number of auto defragmentation.
<br/>
<b>-nl</b> : enable the option `HDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `HDBLCKNB'.
<br/>
<b>-as</b> : use the function `tchdbputasync' instead of `tchdbput'.
<br/>
<b>-rnd</b> : select keys at random.
<br/>
<b>-wb</b> : use the function `tchdbget3' instead of `tchdbget'.
<br/>
<b>-nc</b> : omit the comparison test.
<br/>
<b>-rr </b><i>num</i> : specify the ratio of reading operation by percentage.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tchtest/">tchtest</a></b>(1), <b><a href="/docs/linux/man/1-tchmgr/">tchmgr</a></b>(1), <b><a href="/docs/linux/man/3-tchdb/">tchdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
