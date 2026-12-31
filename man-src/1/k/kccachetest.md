---

title: "kccachetest(1)"
name: "kccachetest"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kccachetest/"
description: "kccachetest – command line interface to test the cache hash database"
---

<p>kccachetest – command line interface to test the cache hash database</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kccachetest</b>' is a utility for facility test and performance test of the cache hash database. This command is used in the following format. `<i>rnum</i>' specifies the number of iterations.</p>

<p><br/>
<b>kccachetest order </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-etc</b>]<b> </b>[<b>-tran</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-capcnt </b><i>num</i><b></b>]<b> </b>[<b>-capsiz </b><i>num</i><b></b>]<b> </b>[<b>-lv</b>]<b> </b><i>rnum</i><b></b></p><p>Performs in-order tests.</p><p><br/>
<b>kccachetest queue </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-capcnt </b><i>num</i><b></b>]<b> </b>[<b>-capsiz </b><i>num</i><b></b>]<b> </b>[<b>-lv</b>]<b> </b><i>rnum</i><b></b></p><p>Performs queuing operations.</p><p><br/>
<b>kccachetest wicked </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-capcnt </b><i>num</i><b></b>]<b> </b>[<b>-capsiz </b><i>num</i><b></b>]<b> </b>[<b>-lv</b>]<b> </b><i>rnum</i><b></b></p><p>Performs mixed operations selected at random.</p><p><br/>
<b>kccachetest tran </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-capcnt </b><i>num</i><b></b>]<b> </b>[<b>-capsiz </b><i>num</i><b></b>]<b> </b>[<b>-lv</b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of transaction.</p> <p>Options feature the following.</p>

<p><b>-th </b><i>num</i> : specifies the number of worker threads.
<br/>
<b>-rnd</b> : performs random test.
<br/>
<b>-etc</b> : performs miscellaneous operations.
<br/>
<b>-tran</b> : performs transaction.
<br/>
<b>-tc</b> : tunes the database with the compression option.
<br/>
<b>-bnum </b><i>num</i> : specifies the number of buckets of the hash table.
<br/>
<b>-capcnt </b><i>num</i> : specifies the maximum number of records.
<br/>
<b>-capsiz </b><i>num</i> : specifies the maximum size of memory usage.
<br/>
<b>-lv</b> : reports all errors.
<br/>
<b>-it </b><i>num</i> : specifies the number of repetition.
</p>
<p>This command returns 0 on success, another on failure.</p>
