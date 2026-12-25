---
title: "DROP_SUBSCRIPTION(7)"
name: "drop_subscription"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_subscription/"
description: "drop_subscription – remove a subscription"
---

<p>DROP_SUBSCRIPTION – remove a subscription</p> <h2>SYNOPSIS</h2>
<pre><code>DROP SUBSCRIPTION [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP SUBSCRIPTION</b> removes a subscription from the database cluster.</p>
<p>To execute this command the user must be the owner of the subscription.</p>
<p><b>DROP SUBSCRIPTION</b> cannot be executed inside a transaction block if the subscription is associated with a replication slot. (You can use <b>ALTER SUBSCRIPTION</b> to unset the slot.)</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the subscription does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of a subscription to be dropped.</p>
<p>CASCADE <br/> RESTRICT</p>
<p>These key words do not have any effect, since there are no dependencies on subscriptions.</p> <h2>NOTES</h2>
<p>When dropping a subscription that is associated with a replication slot on the remote host (the normal state), <b>DROP SUBSCRIPTION</b> will connect to the remote host and try to drop the replication slot (and any remaining table synchronization slots) as part of its operation. This is necessary so that the resources allocated for the subscription on the remote host are released. If this fails, either because the remote host is not reachable or because the remote replication slot cannot be dropped or does not exist or never existed, the <b>DROP SUBSCRIPTION</b> command will fail. To proceed in this situation, first disable the subscription by executing ALTER SUBSCRIPTION ... DISABLE, and then disassociate it from the replication slot by executing ALTER SUBSCRIPTION ... SET (slot_name = NONE). After that, <b>DROP SUBSCRIPTION</b> will not attempt to drop the subscription's own replication slot. It may still connect to the publisher to drop internally-created table synchronization slots if some table synchronization is left unfinished; if the publisher is unreachable, those slots (and the main slot, if it still exists) must be dropped manually. Otherwise it/they will continue to reserve WAL and might eventually cause the disk to fill up. See also Section 29.2.1.</p>
<p>If a subscription is associated with a replication slot, then <b>DROP SUBSCRIPTION</b> cannot be executed inside a transaction block.</p> <h2>EXAMPLES</h2>
<p>Drop a subscription:</p>
 <pre>DROP SUBSCRIPTION mysub;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP SUBSCRIPTION</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE SUBSCRIPTION (<b><a href="/docs/linux/man/7-create_subscription/">CREATE_SUBSCRIPTION</a></b>(7)), ALTER SUBSCRIPTION (<b><a href="/docs/linux/man/7-alter_subscription/">ALTER_SUBSCRIPTION</a></b>(7))</p>
