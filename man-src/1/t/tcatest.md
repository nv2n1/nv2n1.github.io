---

title: "tcatest(1)"
name: "tcatest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcatest/"
description: "tcatest – test cases of the abstract database API"
---

<p>tcatest – test cases of the abstract database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcatest</b>' is a utility for facility test and performance test. This command is used in the following format. `<i>name</i>' specifies the database name. `<i>rnum</i>' specifies the number of iterations. `<i>tnum</i>' specifies the number of transactions.</p>

<p><br/>
<b>tcatest write </b><i>name</i><b> </b><i>rnum</i><b></b></p><p>Store records with keys of 8 bytes. They change as `00000001', `00000002'...</p><p><br/>
<b>tcatest read </b><i>name</i><b></b></p><p>Retrieve all records of the database above.</p><p><br/>
<b>tcatest remove </b><i>name</i><b></b></p><p>Remove all records of the database above.</p><p><br/>
<b>tcatest rcat </b><i>name</i><b> </b><i>rnum</i><b></b></p><p>Store records with partway duplicated keys using concatenate mode.</p><p><br/>
<b>tcatest misc </b><i>name</i><b> </b><i>rnum</i><b></b></p><p>Perform miscellaneous test of various operations.</p><p><br/>
<b>tcatest wicked </b><i>name</i><b> </b><i>rnum</i><b></b></p><p>Perform updating operations of list and map selected at random.</p><p><br/>
<b>tcatest compare </b><i>name</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b></b></p><p>Perform comparison test of database schema.</p> <p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcamttest/">tcamttest</a></b>(1), <b><a href="/docs/linux/man/1-tcamgr/">tcamgr</a></b>(1), <b><a href="/docs/linux/man/3-tcadb/">tcadb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
