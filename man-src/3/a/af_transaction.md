---
title: "af_transaction(3)"
name: "af_transaction"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_transaction/"
description: "af_transaction, af_commit, af_abort – a simple transaction mechanism for AtFS"
---

<p>af_transaction, af_commit, af_abort – a simple transaction mechanism for AtFS</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
int af_transaction (void)
int af_commit (void)
int af_abort (void)</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement a simple transaction mechanism for AtFS. A transaction starts with calling <i>af_transaction</i>. All changes to existing ASOs performed hereafter have no immediate permanent effect. They rather get into effect, when the transaction is ended. Calling <i>af_commit</i> ends the transactions and causes all changes to be saved to disk. <i>af_abort</i> aborts the transaction without saving the changes. These will then be discarded.</p>
<p>Only modification of the state of existing source ASOs will be deferred. Creation or deletion of ASOs have immediate effect, regardless if a transaction is in effect or not. Additionally, all operations on derived ASOs (all operations on the derived object cache) are not affected by the transaction.</p>
<p>All archive files that are to be changed when the transaction is finished are locked until the end of the transaction. The lock prevents all other applications to perform any modifications on the archive file. You should make sure, that ending a transaction should never be dependent on the successful termination of another application (deadlock danger).</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, -1 is returned and <i>af_errno</i> is set to the corresponding error number.</p> <h2>BUGS</h2>
<p>Changes to the contents of busy versions have immediate effect.</p>
