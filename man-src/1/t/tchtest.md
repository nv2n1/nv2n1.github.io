---

title: "tchtest(1)"
name: "tchtest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tchtest/"
description: "tchtest – test cases of the hash database API"
---

<p>tchtest – test cases of the hash database API</p>
 <h2>DESCRIPTION</h2>
<p>To use the hash database API easily, the commands `<b>tchtest</b>', `<b>tchmttest</b>', and `<b>tchmgr</b>' are provided.</p>
<p>The command `<b>tchtest</b>' is a utility for facility test and performance test. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>rnum</i>' specifies the number of iterations. `<i>bnum</i>' specifies the number of buckets. `<i>apow</i>' specifies the power of the alignment. `<i>fpow</i>' specifies the power of the free block pool.</p>

<p><br/>
<b>tchtest write </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-as</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Store records with keys of 8 bytes. They change as `00000001', `00000002'...</p><p><br/>
<b>tchtest read </b>[<b>-mt</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-wb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b></b></p><p>Retrieve all records of the database above.</p><p><br/>
<b>tchtest remove </b>[<b>-mt</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b></b></p><p>Remove all records of the database above.</p><p><br/>
<b>tchtest rcat </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-pn </b><i>num</i><b></b>]<b> </b>[<b>-dai</b>|<b>-dad</b>|<b>-rl</b>|<b>-ru</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Store records with partway duplicated keys using concatenate mode.</p><p><br/>
<b>tchtest misc </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Perform miscellaneous test of various operations.</p><p><br/>
<b>tchtest wicked </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Perform updating operations selected at random.</p> <p>Options feature the following.</p>

<p><b>-mt</b> : call the function `tchdbsetmutex'.
<br/>
<b>-tl</b> : enable the option `HDBTLARGE'.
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
<b>-pn </b><i>num</i> : specify the number of patterns.
<br/>
<b>-dai</b> : use the function `tchdbaddint' instead of `tchdbputcat'.
<br/>
<b>-dad</b> : use the function `tchdbadddouble' instead of `tchdbputcat'.
<br/>
<b>-rl</b> : set the length of values at random.
<br/>
<b>-ru</b> : select update operations at random.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tchmttest/">tchmttest</a></b>(1), <b><a href="/docs/linux/man/1-tchmgr/">tchmgr</a></b>(1), <b><a href="/docs/linux/man/3-tchdb/">tchdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
