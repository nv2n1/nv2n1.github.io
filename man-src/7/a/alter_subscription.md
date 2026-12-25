---
title: "ALTER_SUBSCRIPTION(7)"
name: "alter_subscription"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_subscription/"
description: "alter_subscription – change the definition of a subscription"
---

<p>ALTER_SUBSCRIPTION – change the definition of a subscription</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER SUBSCRIPTION name CONNECTION 'conninfo'
ALTER SUBSCRIPTION name SET PUBLICATION publication_name [, ...] [ WITH ( publication_option [= value] [, ... ] ) ]
ALTER SUBSCRIPTION name ADD PUBLICATION publication_name [, ...] [ WITH ( publication_option [= value] [, ... ] ) ]
ALTER SUBSCRIPTION name DROP PUBLICATION publication_name [, ...] [ WITH ( publication_option [= value] [, ... ] ) ]
ALTER SUBSCRIPTION name REFRESH PUBLICATION [ WITH ( refresh_option [= value] [, ... ] ) ]
ALTER SUBSCRIPTION name ENABLE
ALTER SUBSCRIPTION name DISABLE
ALTER SUBSCRIPTION name SET ( subscription_parameter [= value] [, ... ] )
ALTER SUBSCRIPTION name SKIP ( skip_option = value )
ALTER SUBSCRIPTION name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER SUBSCRIPTION name RENAME TO new_name</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER SUBSCRIPTION</b> can change most of the subscription properties that can be specified in CREATE SUBSCRIPTION (<b><a href="/docs/linux/man/7-create_subscription/">CREATE_SUBSCRIPTION</a></b>(7)).</p>
<p>You must own the subscription to use <b>ALTER SUBSCRIPTION</b>. To rename a subscription or alter the owner, you must have CREATE permission on the database. In addition, to alter the owner, you must be able to SET ROLE to the new owning role. If the subscription has password_required=false, only superusers can modify it.</p>
<p>When refreshing a publication we remove the relations that are no longer part of the publication and we also remove the table synchronization slots if there are any. It is necessary to remove these slots so that the resources allocated for the subscription on the remote host are released. If due to network breakdown or some other error, PostgreSQL is unable to remove the slots, an error will be reported. To proceed in this situation, the user either needs to retry the operation or disassociate the slot from the subscription and drop the subscription as explained in DROP SUBSCRIPTION (<b><a href="/docs/linux/man/7-drop_subscription/">DROP_SUBSCRIPTION</a></b>(7)).</p>
<p>Commands <b>ALTER SUBSCRIPTION ... REFRESH PUBLICATION</b>, <b>ALTER SUBSCRIPTION ... {SET|ADD|DROP} PUBLICATION ...</b> with refresh option as true, <b>ALTER SUBSCRIPTION ... SET (failover = true|false)</b> and <b>ALTER SUBSCRIPTION ... SET (two_phase = false)</b> cannot be executed inside a transaction block.</p>
<p>Commands <b>ALTER SUBSCRIPTION ... REFRESH PUBLICATION</b> and <b>ALTER SUBSCRIPTION ... {SET|ADD|DROP} PUBLICATION ...</b> with refresh option as true also cannot be executed when the subscription has two_phase commit enabled, unless copy_data is false. See column subtwophasestate of pg_subscription to know the actual two-phase state.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of a subscription whose properties are to be altered.</p>
<p>CONNECTION '<i>conninfo</i>'</p>
<p>This clause replaces the connection string originally set by CREATE SUBSCRIPTION (<b><a href="/docs/linux/man/7-create_subscription/">CREATE_SUBSCRIPTION</a></b>(7)). See there for more information.</p>
<p>SET PUBLICATION <i>publication_name</i> <br/> ADD PUBLICATION <i>publication_name</i> <br/> DROP PUBLICATION <i>publication_name</i></p>
<p>These forms change the list of subscribed publications. SET replaces the entire list of publications with a new list, ADD adds additional publications to the list of publications, and DROP removes the publications from the list of publications. We allow non-existent publications to be specified in ADD and SET variants so that users can add those later. See CREATE SUBSCRIPTION (<b><a href="/docs/linux/man/7-create_subscription/">CREATE_SUBSCRIPTION</a></b>(7)) for more information. By default, this command will also act like REFRESH PUBLICATION.</p><p><i>publication_option</i> specifies additional options for this operation. The supported options are:</p>
<p>refresh (boolean)</p>
<p>When false, the command will not try to refresh table information. REFRESH PUBLICATION should then be executed separately. The default is true.</p>
<p>Additionally, the options described under REFRESH PUBLICATION may be specified, to control the implicit refresh operation.</p> <p>REFRESH PUBLICATION</p>
<p>Fetch missing table information from publisher. This will start replication of tables that were added to the subscribed-to publications since <b>CREATE SUBSCRIPTION</b> or the last invocation of <b>REFRESH PUBLICATION</b>.</p><p><i>refresh_option</i> specifies additional options for the refresh operation. The supported options are:</p>
<p>copy_data (boolean)</p>
<p>Specifies whether to copy pre-existing data in the publications that are being subscribed to when the replication starts. The default is true.</p><p>Previously subscribed tables are not copied, even if a table's row filter WHERE clause has since been modified.</p>
<p>See Notes for details of how copy_data = true can interact with the origin parameter.</p>
<p>See the binary parameter of <b>CREATE SUBSCRIPTION</b> for details about copying pre-existing data in binary format.</p> <p>ENABLE</p>
<p>Enables a previously disabled subscription, starting the logical replication worker at the end of the transaction.</p>
<p>DISABLE</p>
<p>Disables a running subscription, stopping the logical replication worker at the end of the transaction.</p>
<p>SET ( <i>subscription_parameter</i> [= <i>value</i>] [, ... ] )</p>
<p>This clause alters parameters originally set by CREATE SUBSCRIPTION (<b><a href="/docs/linux/man/7-create_subscription/">CREATE_SUBSCRIPTION</a></b>(7)). See there for more information. The parameters that can be altered are slot_name, synchronous_commit, binary, streaming, disable_on_error, password_required, run_as_owner, origin, failover, and two_phase. Only a superuser can set password_required = false.</p><p>When altering the slot_name, the failover and two_phase property values of the named slot may differ from the counterpart failover and two_phase parameters specified in the subscription. When creating the slot, ensure the slot properties failover and two_phase match their counterpart parameters of the subscription. Otherwise, the slot on the publisher may behave differently from what these subscription options say: for example, the slot on the publisher could either be synced to the standbys even when the subscription's failover option is disabled or could be disabled for sync even when the subscription's failover option is enabled.</p>
<p>The failover and two_phase parameters can only be altered when the subscription is disabled.</p>
<p>When altering two_phase from true to false, the backend process reports an error if any prepared transactions done by the logical replication worker (from when two_phase parameter was still true) are found. You can resolve prepared transactions on the publisher node, or manually roll them back on the subscriber, and then try again. The transactions prepared by logical replication worker corresponding to a particular subscription have the following pattern: “pg_gid_%u_%u” (parameters: subscription <i>oid</i>, remote transaction id <i>xid</i>). To resolve such transactions manually, you need to roll back all the prepared transactions with corresponding subscription IDs in their names. Applications can check pg_prepared_xacts to find the required prepared transactions. After the two_phase option is changed from true to false, the publisher will replicate the transactions again when they are committed.</p> <p>SKIP ( <i>skip_option</i> = <i>value</i> )</p>
<p>Skips applying all changes of the remote transaction. If incoming data violates any constraints, logical replication will stop until it is resolved. By using the <b>ALTER SUBSCRIPTION ... SKIP</b> command, the logical replication worker skips all data modification changes within the transaction. This option has no effect on the transactions that are already prepared by enabling two_phase on the subscriber. After the logical replication worker successfully skips the transaction or finishes a transaction, the LSN (stored in pg_subscription.subskiplsn) is cleared. See Section 29.7 for the details of logical replication conflicts.</p><p><i>skip_option</i> specifies options for this operation. The supported option is:</p>
<p>lsn (pg_lsn)</p>
<p>Specifies the finish LSN of the remote transaction whose changes are to be skipped by the logical replication worker. The finish LSN is the LSN at which the transaction is either committed or prepared. Skipping individual subtransactions is not supported. Setting NONE resets the LSN.</p> <p><i>new_owner</i></p>
<p>The user name of the new owner of the subscription.</p>
<p><i>new_name</i></p>
<p>The new name for the subscription.</p>
<p>When specifying a parameter of type boolean, the = <i>value</i> part can be omitted, which is equivalent to specifying TRUE.</p> <h2>EXAMPLES</h2>
<p>Change the publication subscribed by a subscription to insert_only:</p>
 <pre>ALTER SUBSCRIPTION mysub SET PUBLICATION insert_only;</pre> <p>Disable (stop) the subscription:</p>
 <pre>ALTER SUBSCRIPTION mysub DISABLE;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER SUBSCRIPTION</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE SUBSCRIPTION (<b><a href="/docs/linux/man/7-create_subscription/">CREATE_SUBSCRIPTION</a></b>(7)), DROP SUBSCRIPTION (<b><a href="/docs/linux/man/7-drop_subscription/">DROP_SUBSCRIPTION</a></b>(7)), CREATE PUBLICATION (<b><a href="/docs/linux/man/7-create_publication/">CREATE_PUBLICATION</a></b>(7)), ALTER PUBLICATION (<b><a href="/docs/linux/man/7-alter_publication/">ALTER_PUBLICATION</a></b>(7))</p>
