---

title: "kcgrasstest(1)"
name: "kcgrasstest"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcgrasstest/"
description: "kcgrasstest – command line interface to test the cache tree database"
---

<p>kcgrasstest – command line interface to test the cache tree database</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kcgrasstest</b>' is a utility for facility test and performance test of the cache tree database. This command is used in the following format. `<i>rnum</i>' specifies the number of iterations.</p>

<p><br/>
<b>kcgrasstest order </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-etc</b>]<b> </b>[<b>-tran</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-psiz </b><i>num</i><b></b>]<b> </b>[<b>-pccap </b><i>num</i><b></b>]<b> </b>[<b>-rcd</b>|<b>-rcld</b>|<b>-rcdd</b>]<b> </b>[<b>-lv</b>]<b> </b><i>rnum</i><b></b></p><p>Performs in-order tests.</p><p><br/>
<b>kcgrasstest queue </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-psiz </b><i>num</i><b></b>]<b> </b>[<b>-pccap </b><i>num</i><b></b>]<b> </b>[<b>-rcd</b>|<b>-rcld</b>|<b>-rcdd</b>]<b> </b>[<b>-lv</b>]<b> </b><i>rnum</i><b></b></p><p>Performs queuing operations.</p><p><br/>
<b>kcgrasstest wicked </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-psiz </b><i>num</i><b></b>]<b> </b>[<b>-pccap </b><i>num</i><b></b>]<b> </b>[<b>-rcd</b>|<b>-rcld</b>|<b>-rcdd</b>]<b> </b>[<b>-lv</b>]<b> </b><i>rnum</i><b></b></p><p>Performs mixed operations selected at random.</p><p><br/>
<b>kcgrasstest tran </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-psiz </b><i>num</i><b></b>]<b> </b>[<b>-pccap </b><i>num</i><b></b>]<b> </b>[<b>-rcd</b>|<b>-rcld</b>|<b>-rcdd</b>]<b> </b>[<b>-lv</b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of transaction.</p> <p>Options feature the following.</p>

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
<b>-psiz </b><i>num</i> : specifies the size of each page.
<br/>
<b>-pccap </b><i>num</i> : specifies the capacity size of the page cache.
<br/>
<b>-rcd</b> : use the decimal comparator instead of the lexical one.
<br/>
<b>-rcld</b> : use the lexical descending comparator instead of the ascending one.
<br/>
<b>-rcdd</b> : use the decimal descending comparator instead of the lexical one.
<br/>
<b>-lv</b> : reports all errors.
<br/>
<b>-it </b><i>num</i> : specifies the number of repetition.
</p>
<p>This command returns 0 on success, another on failure.</p>
