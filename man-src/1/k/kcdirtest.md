---

title: "kcdirtest(1)"
name: "kcdirtest"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcdirtest/"
description: "kcdirtest – command line interface to test the directory hash database"
---

<p>kcdirtest – command line interface to test the directory hash database</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kcdirtest</b>' is a utility for facility test and performance test of the directory hash database. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>rnum</i>' specifies the number of iterations.</p>

<p><br/>
<b>kcdirtest order </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-set</b>|<b>-get</b>|<b>-getw</b>|<b>-rem</b>|<b>-etc</b>]<b> </b>[<b>-tran</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs in-order tests.</p><p><br/>
<b>kcdirtest queue </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs queuing operations.</p><p><br/>
<b>kcdirtest wicked </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs mixed operations selected at random.</p><p><br/>
<b>kcdirtest tran </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-hard</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs test of transaction.</p> <p>Options feature the following.</p>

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
<b>-tc</b> : tunes the database with the compression option.
<br/>
<b>-lv</b> : reports all errors.
<br/>
<b>-it </b><i>num</i> : specifies the number of repetition.
<br/>
<b>-hard</b> : performs physical synchronization.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kcdirmgr/">kcdirmgr</a></b>(1)</p>
