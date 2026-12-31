---

title: "kcpolytest(1)"
name: "kcpolytest"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcpolytest/"
description: "kcpolytest – command line interface to test the polymorphic database"
---

<p>kcpolytest – command line interface to test the polymorphic database</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kcpolytest</b>' is a utility for facility test and performance test of the polymorphic database. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>rnum</i>' specifies the number of iterations.</p>

<p><br/>
<b>kcpolytest order </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-set</b>|<b>-get</b>|<b>-getw</b>|<b>-rem</b>|<b>-etc</b>]<b> </b>[<b>-tran</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs in-order tests.</p><p><br/>
<b>kcpolytest queue </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs queuing operations.</p><p><br/>
<b>kcpolytest wicked </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs mixed operations selected at random.</p><p><br/>
<b>kcpolytest tran </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-hard</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs test of transaction.</p><p><br/>
<b>kcpolytest mapred </b>[<b>-rnd</b>]<b> </b>[<b>-ru</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-lv</b>]<b> </b>[<b>-tmp </b><i>str</i><b></b>]<b> </b>[<b>-dbnum </b><i>num</i><b></b>]<b> </b>[<b>-clim </b><i>num</i><b></b>]<b> </b>[<b>-cbnum </b><i>num</i><b></b>]<b> </b>[<b>-xnl</b>]<b> </b>[<b>-xpm</b>]<b> </b>[<b>-xpr</b>]<b> </b>[<b>-xpf</b>]<b> </b>[<b>-xnc</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs MapReduce operations.</p><p><br/>
<b>kcpolytest index </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-set</b>|<b>-get</b>|<b>-rem</b>|<b>-etc</b>]<b> </b>[<b>-tran</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs indexing operations.</p><p><br/>
<b>kcpolytest misc </b><i>path</i><b></b></p><p>Performs miscellaneous tests.</p> <p>Options feature the following.</p>

<p><b>-th </b><i>num</i> : specifies the number of worker threads.
<br/>
<b>-rnd</b> : performs random test.
<br/>
<b>-set</b> : performs setting operation only.
<br/>
<b>-get</b> : performs getting operation only.
<br/>
<b>-getw</b> : performs getting with a buffer operation only.
<br/>
<b>-rem</b> : performs removing operation only.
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
<b>-lv</b> : reports all errors.
<br/>
<b>-it </b><i>num</i> : specifies the number of repetition.
<br/>
<b>-hard</b> : performs physical synchronization.
<br/>
<b>-ru</b> : reuses the existing database.
<br/>
<b>-tmp </b><i>str</i> : specifies the path of a directory for temporary storage.
<br/>
<b>-dbnum </b><i>num</i> : specifies the number of temporary databases.
<br/>
<b>-clim </b><i>num</i> : specifies the limit size of cache memory.
<br/>
<b>-cbnum </b><i>num</i> : specifies the bucket number of cache memory.
<br/>
<b>-xnl</b> : executes with the no locking option.
<br/>
<b>-xpm</b> : executes with the parallel mapper option.
<br/>
<b>-xpr</b> : executes with the parallel reducer option.
<br/>
<b>-xpf</b> : executes with the parallel flusher option.
<br/>
<b>-xnc</b> : executes with the no compression option.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kcpolymgr/">kcpolymgr</a></b>(1), <b><a href="/docs/linux/man/1-kclangctest/">kclangctest</a></b>(1)</p>
