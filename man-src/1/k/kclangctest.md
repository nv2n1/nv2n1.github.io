---

title: "kclangctest(1)"
name: "kclangctest"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kclangctest/"
description: "kclangctest – command line interface to test the C language binding"
---

<p>kclangctest – command line interface to test the C language binding</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kclangctest</b>' is a utility for facility test and performance test of the C language binding. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>rnum</i>' specifies the number of iterations.</p>

<p><br/>
<b>kclangctest order </b>[<b>-rnd</b>]<b> </b>[<b>-etc</b>]<b> </b>[<b>-tran</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs in-order tests.</p><p><br/>
<b>kclangctest index </b>[<b>-rnd</b>]<b> </b>[<b>-etc</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs indexing operations.</p><p><br/>
<b>kclangctest map </b>[<b>-rnd</b>]<b> </b>[<b>-etc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of memory-saving hash map.</p><p><br/>
<b>kclangctest list </b>[<b>-rnd</b>]<b> </b>[<b>-etc</b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of memory-saving array list.</p> <p>Options feature the following.</p>

<p><b>-rnd</b> : performs random test.
<br/>
<b>-etc</b> : performs miscellaneous operations.
<br/>
<b>-tran</b> : performs transaction.
<br/>
<b>-oat</b> : opens the database with the auto transaction option.
<br/>
<b>-oas</b> : opens the database with the auto synchronization option.
<br/>
<b>-onl</b> : opens the database with the no locking option.
<br/>
<b>-otl</b> : opens the database with the try locking option.
<br/>
<b>-onr</b> : opens the database with the no auto repair option.
<br/>
<b>-bnum </b><i>num</i> : specifies the number of buckets of the hash table.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kcpolymgr/">kcpolymgr</a></b>(1), <b><a href="/docs/linux/man/1-kcpolytest/">kcpolytest</a></b>(1)</p>
