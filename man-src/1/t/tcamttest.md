---

title: "tcamttest(1)"
name: "tcamttest"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcamttest/"
description: "tcamttest – test cases of the abstract database API"
---

<p>tcamttest – test cases of the abstract database API</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcamttest</b>' is a utility for facility test under multi-thread situation. This command is used in the following format. `<i>name</i>' specifies the database name. `<i>tnum</i>' specifies the number of running threads. `<i>rnum</i>' specifies the number of iterations.</p>

<p><br/>
<b>tcamttest write </b><i>name</i><b> </b><i>tnum</i><b> </b><i>rnum</i><b></b></p><p>Store records with keys of 8 bytes. They change as `00000001', `00000002'...</p><p><br/>
<b>tcamttest read </b><i>name</i><b> </b><i>tnum</i><b></b></p><p>Retrieve all records of the database above.</p><p><br/>
<b>tcamttest remove </b><i>name</i><b> </b><i>tnum</i><b></b></p><p>Remove all records of the database above.</p> <p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcatest/">tcatest</a></b>(1), <b><a href="/docs/linux/man/1-tcamgr/">tcamgr</a></b>(1), <b><a href="/docs/linux/man/3-tcadb/">tcadb</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
