---

title: "kcprototest(1)"
name: "kcprototest"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcprototest/"
description: "kcprototest – command line interface to test the prototype database"
---

<p>kcprototest – command line interface to test the prototype database</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kcprototest</b>' is a utility for facility test and performance test of the prototype database. This command is used in the following format. `<i>rnum</i>' specifies the number of iterations.</p>

<p><br/>
<b>kcprototest order </b>[<b>-tree</b>]<b> </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b>[<b>-etc</b>]<b> </b>[<b>-tran</b>]<b> </b><i>rnum</i><b></b></p><p>Performs in-order tests.</p><p><br/>
<b>kcprototest queue </b>[<b>-tree</b>]<b> </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b>[<b>-rnd</b>]<b> </b><i>rnum</i><b></b></p><p>Performs queuing operations.</p><p><br/>
<b>kcprototest wicked </b>[<b>-tree</b>]<b> </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b><i>rnum</i><b></b></p><p>Performs mixed operations selected at random.</p><p><br/>
<b>kcprototest tran </b>[<b>-tree</b>]<b> </b>[<b>-th </b><i>num</i><b></b>]<b> </b>[<b>-it </b><i>num</i><b></b>]<b> </b><i>rnum</i><b></b></p><p>Performs test of transaction.</p> <p>Options feature the following.</p>

<p><b>-tree</b> : test the prototype tree database instead of the prototype hash database.
<br/>
<b>-th </b><i>num</i> : specifies the number of worker threads.
<br/>
<b>-rnd</b> : performs random test.
<br/>
<b>-etc</b> : performs miscellaneous operations.
<br/>
<b>-tran</b> : performs transaction.
<br/>
<b>-it </b><i>num</i> : specifies the number of repetition.
</p>
<p>This command returns 0 on success, another on failure.</p>
