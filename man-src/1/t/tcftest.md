---

title: "tcftest(1)"
name: "tcftest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcftest/"
description: "tcftest – test cases of the fixed-length database API"
---

<p>tcftest – test cases of the fixed-length database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcftest</b>' is a utility for facility test and performance test. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>rnum</i>' specifies the number of iterations. `<i>width</i>' specifies the width of the value of each record. `<i>limsiz</i>' specifies the limit size of the database file.</p>

<p><br/>
<b>tcftest write </b>[<b>-mt</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>width</i><b> </b>[<b></b><i>limsiz</i><b></b>]<b></b>]<b></b></p><p>Store records with keys of 8 bytes. They change as `00000001', `00000002'...</p><p><br/>
<b>tcftest read </b>[<b>-mt</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-wb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b></b></p><p>Retrieve all records of the database above.</p><p><br/>
<b>tcftest remove </b>[<b>-mt</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b></b></p><p>Remove all records of the database above.</p><p><br/>
<b>tcftest rcat </b>[<b>-mt</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-pn </b><i>num</i><b></b>]<b> </b>[<b>-dai</b>|<b>-dad</b>|<b>-rl</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b> </b>[<b></b><i>limsiz</i><b></b>]<b></b>]<b></b></p><p>Store records with partway duplicated keys using concatenate mode.</p><p><br/>
<b>tcftest misc </b>[<b>-mt</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Perform miscellaneous test of various operations.</p><p><br/>
<b>tcftest wicked </b>[<b>-mt</b>]<b> </b>[<b>-nl</b>|<b>-nb</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Perform updating operations selected at random.</p> <p>Options feature the following.</p>

<p><b>-mt</b> : call the function `tcfdbsetmutex'.
<br/>
<b>-nl</b> : enable the option `FDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `FDBLCKNB'.
<br/>
<b>-rnd</b> : select keys at random.
<br/>
<b>-wb</b> : use the function `tcfdbget4' instead of `tcfdbget2'.
<br/>
<b>-pn </b><i>num</i> : specify the number of patterns.
<br/>
<b>-dai</b> : use the function `tcfdbaddint' instead of `tcfdbputcat'.
<br/>
<b>-dad</b> : use the function `tcfdbadddouble' instead of `tcfdbputcat'.
<br/>
<b>-rl</b> : set the length of values at random.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcfmttest/">tcfmttest</a></b>(1), <b><a href="/docs/linux/man/1-tcfmgr/">tcfmgr</a></b>(1), <b><a href="/docs/linux/man/3-tcfdb/">tcfdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
