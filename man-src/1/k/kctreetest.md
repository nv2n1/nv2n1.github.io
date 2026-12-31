---

title: "kctreetest(1)"
name: "kctreetest"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kctreetest/"
description: "kctreetest – command line interface to test the file tree database"
---

<p>kctreetest – command line interface to test the file tree database</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kctreetest</b>' is a utility for facility test and performance test of the file tree database. This command is used in the following format. `<i>path</i>' specifies the path of a database file. `<i>rnum</i>' specifies the number of iterations.</p>

<p><br/>
<b>kctreetest order </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-set</b>|<b>-get</b>|<b>-getw</b>|<b>-rem</b>|<b>-etc</b>]<b> </b>[<b>-tran</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-apow </b><i>num</i><b></b>]<b> </b>[<b>-fpow </b><i>num</i><b></b>]<b> </b>[<b>-ts</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-psiz </b><i>num</i><b></b>]<b> </b>[<b>-msiz </b><i>num</i><b></b>]<b> </b>[<b>-dfunit </b><i>num</i><b></b>]<b> </b>[<b>-pccap </b><i>num</i><b></b>]<b> </b>[<b>-rcd</b>|<b>-rcld</b>|<b>-rcdd</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs in-order tests.</p><p><br/>
<b>kctreetest queue </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-apow </b><i>num</i><b></b>]<b> </b>[<b>-fpow </b><i>num</i><b></b>]<b> </b>[<b>-ts</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-psiz </b><i>num</i><b></b>]<b> </b>[<b>-msiz </b><i>num</i><b></b>]<b> </b>[<b>-dfunit </b><i>num</i><b></b>]<b> </b>[<b>-pccap </b><i>num</i><b></b>]<b> </b>[<b>-rcd</b>|<b>-rcld</b>|<b>-rcdd</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs queuing operations.</p><p><br/>
<b>kctreetest wicked </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-apow </b><i>num</i><b></b>]<b> </b>[<b>-fpow </b><i>num</i><b></b>]<b> </b>[<b>-ts</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-psiz </b><i>num</i><b></b>]<b> </b>[<b>-msiz </b><i>num</i><b></b>]<b> </b>[<b>-dfunit </b><i>num</i><b></b>]<b> </b>[<b>-pccap </b><i>num</i><b></b>]<b> </b>[<b>-rcd</b>|<b>-rcld</b>|<b>-rcdd</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs mixed operations selected at random.</p><p><br/>
<b>kctreetest tran </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-hard</b>]<b> </b>[<b>-oat</b>|<b>-onl</b>|<b>-onl</b>|<b>-otl</b>|<b>-onr</b>]<b> </b>[<b>-apow </b><i>num</i><b></b>]<b> </b>[<b>-fpow </b><i>num</i><b></b>]<b> </b>[<b>-ts</b>]<b> </b>[<b>-tl</b>]<b> </b>[<b>-tc</b>]<b> </b>[<b>-bnum </b><i>num</i><b></b>]<b> </b>[<b>-psiz </b><i>num</i><b></b>]<b> </b>[<b>-msiz </b><i>num</i><b></b>]<b> </b>[<b>-dfunit </b><i>num</i><b></b>]<b> </b>[<b>-pccap </b><i>num</i><b></b>]<b> </b>[<b>-rcd</b>|<b>-rcld</b>|<b>-rcdd</b>]<b> </b>[<b>-lv</b>]<b> </b><i>path</i><b> </b><i>rnum</i><b></b></p><p>Performs test of transaction.</p> <p>Options feature the following.</p>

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
<b>-apow </b><i>num</i> : specifies the power of the alignment of record size.
<br/>
<b>-fpow </b><i>num</i> : specifies the power of the capacity of the free block pool.
<br/>
<b>-ts</b> : tunes the database with the small option.
<br/>
<b>-tl</b> : tunes the database with the linear option.
<br/>
<b>-tc</b> : tunes the database with the compression option.
<br/>
<b>-bnum </b><i>num</i> : specifies the number of buckets of the hash table.
<br/>
<b>-psiz </b><i>num</i> : specifies the size of each page.
<br/>
<b>-msiz </b><i>num</i> : specifies the size of the memory-mapped region.
<br/>
<b>-dfunit </b><i>num</i> : specifies the unit step number of auto defragmentation.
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
<br/>
<b>-hard</b> : performs physical synchronization.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kctreemgr/">kctreemgr</a></b>(1)</p>
