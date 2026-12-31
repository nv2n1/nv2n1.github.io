---

title: "tcttest(1)"
name: "tcttest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcttest/"
description: "tcttest – test cases of the table database API"
---

<p>tcttest – test cases of the table database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcttest</b>' is a utility for facility test and performance test. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>rnum</i>' specifies the number of iterations. `<i>bnum</i>' specifies the number of buckets. `<i>apow</i>' specifies the power of the alignment. `<i>fpow</i>' specifies the power of the free block pool.</p>

<p><br/>
<b>tcttest write </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-ip</b>]<b> </b>[<b>-is</b>]<b> </b>[<b>-in</b>]<b> </b>[<b>-it</b>]<b> </b>[<b>-if</b>]<b> </b>[<b>-ix</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Store records with columns &quot;str&quot;, &quot;num&quot;, &quot;type&quot;, and &quot;flag&quot;.</p><p><br/>
<b>tcttest read </b>[<b>-mt</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b></b></p><p>Retrieve all records of the database above.</p><p><br/>
<b>tcttest remove </b>[<b>-mt</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b></b></p><p>Remove all records of the database above.</p><p><br/>
<b>tcttest rcat </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-rc </b><i>num</i><b></b>]<b> </b>[<b>-lc </b><i>num</i><b></b>]<b> </b>[<b>-nc </b><i>num</i><b></b>]<b> </b>[<b>-xm </b><i>num</i><b></b>]<b> </b>[<b>-df </b><i>num</i><b></b>]<b> </b>[<b>-ip</b>]<b> </b>[<b>-is</b>]<b> </b>[<b>-in</b>]<b> </b>[<b>-it</b>]<b> </b>[<b>-if</b>]<b> </b>[<b>-ix</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-pn </b><i>num</i><b></b>]<b> </b>[<b>-dai</b>|<b>-dad</b>|<b>-rl</b>|<b>-ru</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>bnum</i><b> </b>[<b></b><i>apow</i><b> </b>[<b></b><i>fpow</i><b></b>]<b></b>]<b></b>]<b></b></p><p>Store records with partway duplicated keys using concatenate mode.</p><p><br/>
<b>tcttest misc </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Perform miscellaneous test of various operations.</p><p><br/>
<b>tcttest wicked </b>[<b>-mt</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-td</b>|<b>-tb</b>|<b>-tt</b>|<b>-tx</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Perform updating operations selected at random.</p> <p>Options feature the following.</p>

<p><b>-mt</b> : call the function `tctdbsetmutex'.
<br/>
<b>-tl</b> : enable the option `TDBTLARGE'.
<br/>
<b>-td</b> : enable the option `TDBTDEFLATE'.
<br/>
<b>-tb</b> : enable the option `TDBTBZIP'.
<br/>
<b>-tt</b> : enable the option `TDBTTCBS'.
<br/>
<b>-tx</b> : enable the option `TDBTEXCODEC'.
<br/>
<b>-rc </b><i>num</i> : specify the number of cached records.
<br/>
<b>-lc </b><i>num</i> : specify the number of cached leaf pages.
<br/>
<b>-nc </b><i>num</i> : specify the number of cached non-leaf pages.
<br/>
<b>-xm </b><i>num</i> : specify the size of the extra mapped memory.
<br/>
<b>-df </b><i>num</i> : specify the unit step number of auto defragmentation.
<br/>
<b>-ip</b> : create the number index for the primary key.
<br/>
<b>-is</b> : create the string index for the column &quot;str&quot;.
<br/>
<b>-in</b> : create the number index for the column &quot;num&quot;.
<br/>
<b>-it</b> : create the string index for the column &quot;type&quot;.
<br/>
<b>-if</b> : create the token inverted index for the column &quot;flag&quot;.
<br/>
<b>-ix</b> : create the q-gram inverted index for the column &quot;text&quot;.
<br/>
<b>-nl</b> : enable the option `TDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `TDBLCKNB'.
<br/>
<b>-rnd</b> : select keys at random.
<br/>
<b>-pn </b><i>num</i> : specify the number of patterns.
<br/>
<b>-dai</b> : use the function `tctdbaddint' instead of `tctdbputcat'.
<br/>
<b>-dad</b> : use the function `tctdbadddouble' instead of `tctdbputcat'.
<br/>
<b>-rl</b> : set the length of values at random.
<br/>
<b>-ru</b> : select update operations at random.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tctmttest/">tctmttest</a></b>(1), <b><a href="/docs/linux/man/1-tctmgr/">tctmgr</a></b>(1), <b><a href="/docs/linux/man/3-tctdb/">tctdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
