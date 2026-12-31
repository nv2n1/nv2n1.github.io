---

title: "tcbtest(1)"
name: "tcbtest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcbtest/"
description: "tcbtest – test cases of the B+ tree database API"
---

<p>tcbtest – test cases of the B+ tree database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcbtest</b>' is a utility for facility test and performance test. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>rnum</i>' specifies the number of iterations. `<i>lmemb</i>' specifies the number of members in each leaf page. `<i>nmemb</i>' specifies the number of members in each non-leaf page. `<i>bnum</i>' specifies the number of buckets. `<i>apow</i>' specifies the power of the alignment. `<i>fpow</i>' specifies the power of the free block pool.</p>

<p><br/>
<b>tcbtest write </b>[<b>-mt</b>]<b> </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-ls </b><i>num</i><b></b>]<b> </b>[<b>-ca </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>lmemb</i><b> </b>[<b></b><i>nmemb</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b>]<b></b>]<b></b></p><p>Store records with keys of 8 bytes. They change as `00000001', `00000002'...</p><p><br/>
<b>tcbtest read </b>[<b>-mt</b>]<b> </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-wb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b></b></p><p>Retrieve all records of the database above.</p><p><br/>
<b>tcbtest remove </b>[<b>-mt</b>]<b> </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b></b></p><p>Remove all records of the database above.</p><p><br/>
<b>tcbtest rcat </b>[<b>-mt</b>]<b> </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-ls </b><i>num</i><b></b>]<b> </b>[<b>-ca </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-pn </b><i>num</i><b></b>]<b> </b>[<b>-dai</b>|<b>-dad</b>|<b>-rl</b>|<b>-ru</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>lmemb</i><b> </b>[<b></b><i>nmemb</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b>]<b></b>]<b></b></p><p>Store records with partway duplicated keys using concatenate mode.</p><p><br/>
<b>tcbtest queue </b>[<b>-mt</b>]<b> </b>[<b>-cd</b>|<b>-ci</b>|<b>-cj</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-ls </b><i>num</i><b></b>]<b> </b>[<b>-ca </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>lmemb</i><b> </b>[<b></b><i>nmemb</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b>]<b></b>]<b></b></p><p>Perform queueing and dequeueing.</p><p><br/>
<b>tcbtest misc </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Perform miscellaneous test of various operations.</p><p><br/>
<b>tcbtest wicked </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Perform updating operations selected at random.</p> <p>Options feature the following.</p>

<p><b>-mt</b> : call the function `tchdbsetmutex'.
<br/>
<b>-cd</b> : use the comparison function `tccmpdecimal'.
<br/>
<b>-ci</b> : use the comparison function `tccmpint32'.
<br/>
<b>-cj</b> : use the comparison function `tccmpint64'.
<br/>
<b>-tl</b> : enable the option `BDBTLARGE'.
<br/>
<b>-td</b> : enable the option `BDBTDEFLATE'.
<br/>
<b>-tb</b> : enable the option `BDBTBZIP'.
<br/>
<b>-tt</b> : enable the option `BDBTTCBS'.
<br/>
<b>-tx</b> : enable the option `BDBTEXCODEC'.
<br/>
<b>-lc </b><i>num</i> : specify the number of cached leaf pages.
<br/>
<b>-nc </b><i>num</i> : specify the number of cached non-leaf pages.
<br/>
<b>-xm </b><i>num</i> : specify the size of the extra mapped memory.
<br/>
<b>-df </b><i>num</i> : specify the unit step number of auto defragmentation.
<br/>
<b>-ls </b><i>num</i> : specify the maximum size of each leaf page.
<br/>
<b>-ca </b><i>num</i> : specify the capacity number of records.
<br/>
<b>-nl</b> : enable the option `BDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `BDBLCKNB'.
<br/>
<b>-rnd</b> : select keys at random.
<br/>
<b>-wb</b> : use the function `tcbdbget3' instead of `tcbdbget'.
<br/>
<b>-pn </b><i>num</i> : specify the number of patterns.
<br/>
<b>-dai</b> : use the function `tcbdbaddint' instead of `tcbdbputcat'.
<br/>
<b>-dad</b> : use the function `tcbdbadddouble' instead of `tcbdbputcat'.
<br/>
<b>-rl</b> : set the length of values at random.
<br/>
<b>-ru</b> : select update operations at random.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcbmttest/">tcbmttest</a></b>(1), <b><a href="/docs/linux/man/1-tcbmgr/">tcbmgr</a></b>(1), <b><a href="/docs/linux/man/3-tcbdb/">tcbdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
