---

title: "tcfmttest(1)"
name: "tcfmttest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcfmttest/"
description: "tcfmttest – test cases of the fixed-length database API"
---

<p>tcfmttest – test cases of the fixed-length database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcfmttest</b>' is a utility for facility test under multi-thread situation. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>tnum</i>' specifies the number of running threads. `<i>rnum</i>' specifies the number of iterations. `<i>width</i>' specifies the width of the value of each record. `<i>limsiz</i>' specifies the limit size of the database file.</p>

<p><br/>
<b>tcfmttest write </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b> </b>[<b></b><i>width</i><b> </b>[<b></b><i>limsiz</i><b></b>]<b></b>]<b></b></p><p>Store records with keys of 8 bytes. They change as `00000001', `00000002'...</p><p><br/>
<b>tcfmttest read </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-wb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b></b></p><p>Retrieve all records of the database above.</p><p><br/>
<b>tcfmttest remove </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-rnd</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b></b></p><p>Remove all records of the database above.</p><p><br/>
<b>tcfmttest wicked </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-nc</b>]<b> </b><i>path</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b></b></p><p>Perform updating operations selected at random.</p><p><br/>
<b>tcfmttest typical </b>[<b>-nl</b>|<b>-nb</b>]<b> </b>[<b>-nc</b>]<b> </b>[<b>-rr </b><i>num</i><b></b>]<b> </b><i>path</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b> </b>[<b></b><i>width</i><b> </b>[<b></b><i>limsiz</i><b></b>]<b></b>]<b></b></p><p>Perform typical operations selected at random.</p> <p>Options feature the following.</p>

<p><b>-nl</b> : enable the option `FDBNOLCK'.
<br/>
<b>-nb</b> : enable the option `FDBLCKNB'.
<br/>
<b>-rnd</b> : select keys at random.
<br/>
<b>-wb</b> : use the function `tcfdbget4' instead of `tcfdbget2'.
<br/>
<b>-nc</b> : omit the comparison test.
<br/>
<b>-rr</b> <i>num</i> : specify the ratio of reading operation by percentage.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcftest/">tcftest</a></b>(1), <b><a href="/docs/linux/man/1-tcfmgr/">tcfmgr</a></b>(1), <b><a href="/docs/linux/man/3-tcfdb/">tcfdb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
