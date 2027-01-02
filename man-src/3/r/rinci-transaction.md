---
title: "Rinci::Transaction(3)"
name: "rinci-transaction"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rinci-transaction/"
description: "Rinci::Transaction – A transactional system based on functions"
---

<p>Rinci::Transaction – A transactional system based on functions</p> <h2>SPECIFICATION VERSION</h2>
<pre> Rinci 1.1, protocol version 2
</pre> <h2>VERSION</h2>
<p>This document describes version 1.1.104 of Rinci::Transaction (from Perl distribution Rinci), released on 2023-09-30.</p> <h2>SPECIFICATION</h2>
<p>This document describes a transactional system based on functions, where several function calls participate in a single transaction. This transactional system has the following properties:</p>
<ul> <li>Client/server architecture <p>Transaction can be performed over Riap. Client can start more than one active transaction on the server. Each transaction-management request and the function calls are requested separately (each one is a separate Riap request).</p> <p>For more details on this, see Riap::Transaction.</p> </li> <li>Undo/redo <p>Committed transactions are still recorded in the database along with its undo information. Client can request to undo/redo the transactions. Thus the system is also an undo/redo system.</p> </li> <li>Relies on the functions for reliability/ACID properties <p>Server or framework provides the transaction manager (TM), but each function acts as the resource manager (RM). It is the responsibility of the functions to maintain ACID properties while modifying resources. For best results, each function should be written carefully and tested extensively, and utilize a real, robust RM (like an RDBMS to store data or a transactional filesystem layer to read/modify files). In the absence of a real RM, some ACID properties like isolation and consistency might be compromised. For example: one transaction TX1 modifies a file in an ordinary (i.e. non-transactional) filesystem. Another transaction TX2 can see TX1's modification in the middle of uncommitted transaction (violates isolation principle).</p> </li>
</ul> <h3>How transaction works</h3>
<p>The basic idea is that actions are performed by function calls. For each action, TM will call the function twice. First to get undo information, and second to actually perform the action. The undo information can be used to perform rollback, undo, and redo. All functions performing actions in the transaction must be able to supply undo information.</p> <h3>Function requirements</h3>
<p>Functions that participate in transaction must declare their &quot;tx&quot; feature in the metadata. In addition, function must also be idempotent.</p>

<pre> features =&gt; {
     ...
     tx =&gt; {v=&gt;2},
     idempotent =&gt; 1,
 }
</pre>
<p>Function must then follow the transaction protocol, described below.</p> <h3>Transaction manager</h3>
<p>The transaction manager manages transaction data and performs actions as well as transaction management.</p>
<p>For the sake of examples, our TM stores data in a SQL database (like SQLite) with the following tables:</p>
<ul> <li>tx  <pre> id (PK)
 summary
 ctime (creation time)
 commit_time
 status
 last_action_id -- in-progress action ID (for tx with status=i), or last
                -- processed action (for tx with other transient statuses)
    </pre> </li> <li>do_action  <pre> id (PK)
 tx_id (refers to tx(id))
 ctime
 sp (savepoint name, UNIQUE(sp,tx_id))
 f (function name)
 args (arguments, serialized)
    </pre> </li> <li>undo_action  <pre> id (PK)
 tx_id (refers to tx(id))
 ctime
 f (function name)
 args (arguments, serialized)
    </pre> </li>
</ul> <h3>Transaction status</h3>
<p>A transaction can have one of these statuses. They will be fully explained in the following sections. Statuses having lowercase labels are transient statuses. Statuses having uppercase labels are final statuses.</p>

<pre> i (in-progress)
 a (aborted, pending rollback to R)
 R (rolled back)
 C (committed)
 u (committed, undoing)
 v (aborted undoing, pending rollback back to C)
 U (committed, undone)
 d (committed &amp; undone, redoing)
 e (aborted redoing, pending rollback back to U)
 X (unresolvable/error)
</pre> <h3>Transaction manager initialization</h3>
<p>User instantiates TM. TM sets up its data directory and performs cleanup and crash recovery.</p>
<p>In cleanup, TM purges unneeded data, like data for rolled back transactions or committed transactions that have been around for too long.</p>
<p>In crash recovery, TM looks at all crashed transactions and resolves them (either by performing rollback or roll forward). Crashed transactions are in-progress (&quot;i&quot;) transactions that have an in-progress action, or transactions having one of these statuses (all the other transient statuses): &quot;a&quot;, &quot;u&quot;, &quot;v&quot;, &quot;d&quot;, &quot;e&quot;. Crash recovery will be explained in the following sections below.</p>
<p>TM also can perform rollback for in-progress transactions that have been around for too long without being committed or rolled back.</p> <h3>Starting transaction</h3>
<p>User invokes &quot;$tm-&gt;begin(tx_id =&gt; $tx_id)&quot;, providing a unique transaction ID $tx_id as identifier for the transaction. $tx_id is an arbitrary string with a length between 1 and 200 characters. User can also supply &quot;summary&quot;, a textual description for the transaction. It should not be longer than 1024 characters. TM will create an entry for the transaction in its journal:</p>

<pre> BEGIN;
 INSERT INTO tx (id,summary,ctime,status) VALUES ($tx_id,$summary,$now,'i')
 COMMIT;
</pre>
<p>As can be seen, initial transaction status is &quot;i&quot; (in-progress).</p>
<p>Upon success, TM must return status 200. If transaction with that ID already exists, TM must return status 409, unless when the existing transaction is still on-going, in which case TM should just return 200. TM must return 400 if no $tx_id is given. TM can also return status 412 if there are already too many transactions being started, either globally on the server or for the particular client.</p> <h3>Performing action</h3>
<p>1) User performs action by invoking &quot;$tm-&gt;action(f=&gt;$fname, args=&gt;$args)&quot; one or several times. Transaction status must be &quot;i&quot;. TM will first check whether function exists and supports transaction. If function does not exist, or does not support transaction, TM must return status 412.</p>
<p>2) TM records this action in its journal:</p>

<pre> BEGIN;
 INSERT INTO action (tx_id,ctime,f,args) VALUES
     ($tx_id,$now,$fname,JSON($args)); -- $act_id
 UPDATE tx SET last_action_id=$act_id WHERE id=$tx_id;
 COMMIT;
</pre>
<p>3) TM requests state checking and undo information to function, by calling the function using the arguments $args and a special argument &quot;-tx_action=&gt;'check_state'&quot;. In addition TM also passes &quot;-tx_v =&gt; N&quot; (the protocol version) and &quot;-tx_action_id =&gt; UUID&quot; (a unique identifier to link between this call and the 'fix_state' call later).</p>
<p>There are 3 possible states that the function must decide which we are in:</p>
<ul> <li>fixed <p>This is the final, desired state. When we are already in a fixed state, function must return status 304 (nothing to do). TM will then skip calling the function the second time to fix state, since there is nothing to fix. For example:</p>  <pre> [304, &quot;File $path already exists&quot;]      # e.g., in a create_file() function
 [304, &quot;User $u already does not exist&quot;] # e.g., in a delete_user() function
    </pre> </li> <li>fixable <p>This is where the final, desired state has not been reached, but it is possible to reach it. When we are in this state, function must return status 200 with the result metadata &quot;undo_actions&quot;. The message should also describe what needs to be fixed.</p> <p>For example:</p>  <pre> [200, &quot;Directory $path needs to be created&quot;, undef,
  {undo_actions =&gt; [ [rmdir =&gt; {path=&gt;$path}] ]}]  # e.g. in a mkdir() function
 [200, &quot;User $u should be created with UID $uid&quot;, undef,
  {undo_actions =&gt; [ [delete_user=&gt;{user=&gt;$u}] ]}] # e.g. in create_user()
    </pre> </li> <li>unfixable <p>This is where the final, desired state has not been reached, and it is impossible or inappropriate for the function to fix into the fixed state. This state is used to avoid undoing what was not fixed by the function. If we are in this state, function should return status 412 (precondition failed).</p> <p>For example:</p>  <pre> [412, &quot;Path $path exists but not a symlink&quot;] # e.g. in setup_symlink()
 [412, &quot;User $u exists but with different UID $cur_uid (needs $uid)&quot;]
    </pre> </li>
</ul>
<p>If state is unfixable, or function returns other statuses (assumed as failure), TM stops the process and starts a rollback. &quot;$tm-&gt;action()&quot; will return with the function's result.</p>
<p>For example, let us use function My::setup_unix_user() which can create a Unix user with an empty home directory if the user has not been created. This function utilizes several simpler functions: My::adduser() to add entry to /etc/passwd and /etc/shadow, &quot;My::addgroup&quot; to add entry to /etc/group and /etc/gshadow, &quot;My::mkdir&quot; to create directory. Then there are also these functions for the undo actions: &quot;My::deluser&quot; to delete user entry in Unix passwd database, &quot;My::delgroup&quot; to delete group entry in Unix group database, and &quot;My::rmdir&quot; to remove directory.</p>
<p>For &quot;My::adduser&quot;, the fixable state is that the user does not exist, the fixed state is that the user exists. For &quot;My::deluser&quot;, the fixable state is that user exists (additionally with the same UID as the one created previously), the fixed state is user does not exist, the unfixable state is user exists but with different UID. For &quot;My::addgroup&quot;, the fixable state is that group does not exist, the fixed state is that the group exists. For &quot;My::delgroup&quot;, the fixable state is that group exists (additionally with the same GID as the one created previously), the fixed state is group does not exist, the unfixable state is group exists but with different GID. For &quot;My::mkdir&quot;, the fixable state is path does not exist, the fixed state is directory exists, and unfixable state is path exists but is not a directory. For &quot;My::rmdir&quot;, the fixable state is directory exists and empty, the fixed state is path does not exist, the unfixable state is path exists but not a directory or directory is not empty.</p>
<p>The &quot;undo_actions&quot; must be an array containing action information, in reverse order. Each action is a two-element array &quot;[$fname, $args]&quot; where $fname is name of a function (not necessarily the same function) and $args its call arguments.</p>
<p>For example, if user invokes &quot;$tm-&gt;action(f=&gt;'My::setup_unix_user', args=&gt;{user=&gt;'bob'})&quot; and user &quot;bob&quot; does not exist yet, function will return:</p>

<pre> [200, &quot;OK&quot;, undef,
  {undo_actions=&gt;[
      ['My::deluser', {group=&gt;'bob'}],
      ['My::delgroup', {group=&gt;'bob'}],
      ['My::rmdir', {path=&gt;'/home/bob'}],
  ]},
 ]
</pre>
<p>4) TM records these undo actions in its journal:</p>

<pre> BEGIN;
 INSERT INTO undo_action (tx_id,ctime,action_id,f,args) VALUES
     ($tx_id,$now,$act_id,'My::deluser','{&quot;group&quot;:&quot;bob&quot;}');    -- # $uact_id1
 INSERT INTO undo_action (tx_id,ctime,action_id,f,args) VALUES
     ($tx_id,$now,$act_id,'My::delgroup','{&quot;user&quot;:&quot;bob&quot;}');    -- # $uact_id2
 INSERT INTO undo_action (tx_id,ctime,action_id,f,args) VALUES
     ($tx_id,$now,$act_id,'My::rmdir','{&quot;path&quot;:&quot;/home/bob&quot;}'); -- # $uact_id3
 COMMIT;
</pre>
<p>5) If we are in fixed state, this step is skipped.</p>
<p>If we are in fixable state, TM calls function the second time, this time with &quot;-tx_action =&gt; 'fix_state'&quot;. TM also passes &quot;-tx_v&quot; and &quot;-tx_action_id&quot; with the same value as the one passed previously during the 'check_state' call. Function must perform action to fix the state into the fixed state. In our example, setup_unix_user() should create user and group &quot;bob&quot;, and creates an empty directory &quot;/home/bob&quot;.</p>
<p>Function must return status 200 on success. Other status will be interpreted as failure, in which case TM will stop the process and starts rollback. &quot;$tm-&gt;action()&quot; will return with the function's result.</p>
<p>Note: During the 'check_state' phase in step 3, function can also optionally return &quot;do_actions&quot; in its result metadata, for example:</p>

<pre> [200, &quot;OK&quot;, undef,
  {do_actions=&gt;[
      ['My::adduser', {group=&gt;'bob'}],
      ['My::addgroup', {group=&gt;'bob'}],
      ['My::mkdir', {path=&gt;'/home/bob'}],
   ],
   undo_actions=&gt;[
      ['My::deluser', {group=&gt;'bob'}],
      ['My::delgroup', {group=&gt;'bob'}],
      ['My::rmdir', {path=&gt;'/home/bob'}],
   ]},
 ]
</pre>
<p>In this case, instead of calling function the second time, TM will just call the actions provided by the function, using a nested &quot;$tm-&gt;action(actions =&gt; $do_actions)&quot;. Step 4 will be skipped since each do action will provide its own undo actions.</p>
<p>6) If 'fix_state' phase in step 5 succeeds, the action is finished. TM marks this:</p>

<pre> BEGIN;
 UPDATE tx SET last_action_id=NULL WHERE id=$tx_id;
 COMMIT;
</pre>
<p>TM is ready to process another action.</p>
<p><i>Crash recovery</i></p>
<p>Recovery rolls back interrupted in-progress transaction. See &quot;Rollback of in-progress (status i) transaction&quot; for more details.</p>
<p>If crash happens after step 1, transaction will not be marked as crash since &quot;last_action_id&quot; has not been set and no recovery is necessary.</p>
<p>If crash happens after step 2 until 5, recovery will be performed by rollback. Details of rollback is explained in &quot;Rollback of in-progress (status i) transaction&quot;.</p>
<p>If crash happens after step 6, transaction will not be marked as crash since &quot;last_action_id&quot; is already unset and no recovery is necessary.</p> <h3>Commit</h3>
<p>To commit transaction, user invokes &quot;$tm-&gt;commit()&quot;. Transaction status must be &quot;i&quot; or &quot;a&quot;. If transaction status is &quot;a&quot;, transaction must be rolled back instead.</p>
<p>TM will mark the transaction status as &quot;C&quot; (committed) and delete all entries in the &quot;do_action&quot; table since they are no longer needed:</p>

<pre> BEGIN;
 UPDATE tx SET status='C' WHERE id=$tx_id;
 DELETE FROM do_action WHERE tx_id=$tx_id;
 COMMIT;
</pre>
<p>TM still stores the &quot;undo_actions&quot; entries for some time, to allow undo (and redo) of transactions.</p>
<p>If transaction status is &quot;a&quot;, transaction should be rolled back instead of committed.</p>
<p>Transaction status progress:</p>

<pre> i -&gt; C
</pre> <h3>Rollback of in-progress (status i) transaction</h3>
<p>If an action fails, or some other error happens, rollback will be performed by TM. Rollback can also be started by user using &quot;$tm-&gt;rollback&quot;. TM marks transaction status to &quot;a&quot; (aborted). This will prevent other clients trying to add new actions to this transaction, since aborted transaction can longer accept new actions, it can only be rolled back.</p>
<p>TM will then perform undo for each function, in reverse order, using the undo actions previously recorded in &quot;undo_action&quot; table. The process is similar to performing action, except that:</p>
<ul> <li>After rollback succeeds, transaction status is changed to &quot;R&quot; <p>&quot;R&quot; means rolled back. These transactions can be discarded by the next cleanup process.</p> </li> <li>Undo actions are not recorded <p>Since we do not rollback from the rollback process, but continue it. TM still calls function twice for each action (check_state + fix_state), but do not bother to record the undo actions returned by function in the check_state phase to its database.</p> </li> <li>Failure in rollback step will mark transaction status as &quot;X&quot; <p>&quot;X&quot; means inconsistent/error. Transactions left in this state are probably half-done and thus inconsistent. We give up on these transactions and the next cleanup process can discard them.</p> <p>(TODO: Should there be an option to continue to the next action anyway? But this is not necessarily more robust or correct.)</p> </li>
</ul>
<p>Transaction status progress:</p>

<pre> i -&gt; a -&gt; R  # successful rollback
 i -&gt; a -&gt; X  # failed rollback
</pre>
<p><b>Example</b>. Continuing our previous example, in the setup_unix_user(user=&gt;'bob') action, there are 3 actions involved:</p>

<pre> ['My::adduser', {group=&gt;'bob'}]
 ['My::addgroup', {group=&gt;'bob'}]
 ['My::mkdir', {path=&gt;'/home/bob'}]
</pre>
<p>Suppose action 1 and 2 succeed, and the following undo actions have been recorded in &quot;undo_action&quot;:</p>

<pre> ['My::deluser', {group=&gt;'bob'}]  # recorded with ID $ucall_id1
 ['My::delgroup', {group=&gt;'bob'}] # recorded with ID $ucall_id2
</pre>
<p>Suppose action 3 fails with status 500 (e.g. permission denied) and thus rollback is started. The following is the steps that happen during rollback. Actions will be processed in reverse order: $ucall_id2, $ucall_id1.</p>
<p>1) TM marks transaction status to aborted:</p>

<pre> BEGIN;
 UPDATE tx SET status='a', last_action_id=NULL WHERE id=$tx_id;
 COMMIT;
</pre>
<p>TM performs action &quot;My::delgroup&quot;.</p>
<p>2a) TM calls My::delgroup() the first time with -tx_action =&gt; 'check_state'. TM also passes &quot;-tx_is_rollback =&gt; 1&quot; for informative purposes (some function can utilize this information to behave more robust, for example, to avoid failing the rollback process). TM does not record the &quot;undo_actions&quot; metadata returned, but observes the &quot;do_actions&quot;.</p>
<p>If function returns 304, step 2b is skipped and TM moves on to the next action. If function returns 200, TM continues to step 2b. If function returns other statuses, TM assumes rollback failure and marks transaction as &quot;X&quot; and ends the rollback process for this transaction.</p>
<p>2b) TM invokes My::delgroup() the second time to perform the action, passing &quot;-tx_action =&gt; 'fix_state'&quot; and &quot;-tx_is_rollback =&gt; 1&quot;. Function sees that group exists (fixable state), deletes it, return status 200.</p>
<p>2c) TM sets transaction's &quot;last_action_id&quot; to $uact_id1 to mark that this action has been processed:</p>

<pre> BEGIN;
 UPDATE tx SET last_action_id=$ucall_id1 WHERE id=$tx_id;
 COMMIT;
</pre>
<p>TM then continues to perform action &quot;My::delgroup&quot;.</p>
<p>3a) Just like in step 2, TM invokes My::deluser() the first time to check state.</p>
<p>3b) TM invokes My::deluser() to perform the action. Function sees that user exists (fixable state), deletes it, return status 200.</p>
<p>3c) TM sets transaction's &quot;last_action_id&quot; to $uact_id2 to mark that this action has been processed:</p>

<pre> BEGIN;
 UPDATE tx SET last_action_id=$uact_id2 WHERE id=$tx_id;
 COMMIT;
</pre>
<p>4) TM completes the rollback process by setting transaction status to &quot;R&quot;.</p>

<pre> BEGIN;
 UPDATE tx SET status='R' WHERE id=$tx_id;
 COMMIT;
</pre>
<p>By now the effect of the transaction has been nullified.</p>
<p><i>* Crash recovery</i></p>
<p>Recovery continues the interrupted rollback process.</p>
<p>If crash happens after step 1, recovery will continue the rollback process. Rollback of aborted (status a) transaction is exactly the same as rollback of in-progress (status i) transaction, except that &quot;last_action_id&quot; is not reset.</p>
<p>If crash happens after step 2a-2b, &quot;last_action_id&quot; is still unset, so the process resumes at step 2a. TM does not remember whether previously before crash the function has been executed (and cannot remember, the progress of the execution inside the function). This is the reason why function needs to be idempotent, because it is potentially executed twice by TM for the same action. If function has completed deleting the group before crash, &quot;check_state&quot; will return status 304 (fixed) and TM will skip step 2b. If function has not deleted the group before crash, &quot;check_state&quot; will return status 200 (fixable) and TM will execute step 2b.</p>
<p>If crash happens after step 2c/3a-3b, &quot;last_action_id&quot; is set to $uact_id1. Process will resume at step 3a, since $uact_id1 has been marked as done.</p>
<p>If crash happens after step 3c, process will resume at step 4.</p>
<p>If crash happens after step 4, no recovery is necessary since transaction has been rolled back completely.</p> <h3>Undo</h3>
<p>TM allows undoing committed transaction, so the transaction system also serves as an undo/redo system.</p>
<p>1) User performs undo by invoking &quot;$tm-&gt;undo(tx_id =&gt; $tx_id)&quot;, where $tx_id is the ID of a committed transaction. If $tx_id is not supplied, the client's newest committed transaction is used. TM will first check that transaction status is indeed &quot;C&quot;.</p>
<p>2) TM sets transaction status to &quot;u&quot; (undoing):</p>

<pre> BEGIN;
 UPDATE tx SET status='u' WHERE id=$tx_id;
 COMMIT;
</pre>
<p>TM then performs actions specified in the &quot;undo_action&quot; table. The process is similar to performing action, except:</p>
<ul> <li>After undo succeeds, transaction status is changed to &quot;U&quot; <p>&quot;U&quot; means committed but undone transaction. These transactions can be redone back to status &quot;C&quot;.</p> </li> <li>Undo actions are recorded in &quot;do_action&quot; table instead of &quot;undo_action&quot;</li> <li>Failure in undo step will cause transaction to roll back to status &quot;C&quot;</li>
</ul>
<p>Transaction status progress:</p>

<pre> C -&gt; u -&gt; U       # successful undo
 C -&gt; u -&gt; v -&gt; C  # failed undo, rolled back to C
</pre>
<p>Continuing our previous example, suppose our setup_unix_user(user=&gt;'bob') transaction has succeeded and been committed. The &quot;undo_action&quot; table contains these entries:</p>

<pre> ['My::deluser', {group=&gt;'bob'}]    # recorded with ID $uact_id1
 ['My::delgroup', {group=&gt;'bob'}]   # recorded with ID $uact_id2
 ['My::rmdir', {path=&gt;'/home/bob'}] # recorded with ID $uact_id3
</pre>
<p>Actions will be processed in reverse order: $uact_id3, $uact_id2, $uact_id1.</p>
<p>3a) TM invokes &quot;My::rmdir&quot; the first time with &quot;-tx_action =&gt; 'check_state'&quot;. If directory has been filled by files/subdirectories, function will return 412 (&quot;Cannot remove home directory, non-empty&quot;) and the undo process fails with this status. If directory exists and is still empty, function will return 200 (fixable state) and process continues.</p>
<p>3b) TM records the &quot;undo_actions&quot; result metadata returned by function to &quot;do_action&quot; table, for redo information.</p>

<pre> BEGIN;
 INSERT INTO do_action (tx_id,ctime,f,args) VALUES
     ($tx_id,$now,'My::mkdir', '{&quot;path&quot;:&quot;/home/bob&quot;}'); # -- $ract_id1
 COMMIT;
</pre>
<p>3c) TM invokes &quot;My::rmdir&quot; the second time with &quot;-tx_action =&gt; 'fix_state'&quot;. Function deletes directory and return 200.</p>
<p>3d) TM updates &quot;last_action_id&quot; to mark that this action has been processed:</p>

<pre> BEGIN;
 UPDATE tx SET last_action_id=$uact_id3 WHERE id=$tx_id;
 COMMIT;
</pre>
<p>TM then continue to $uact_id2.</p>
<p>4a) TM invokes &quot;My::delgroup&quot; the first time with -tx_action =&gt; 'check_state'.</p>
<p>4b) TM records undo_actions:</p>

<pre> BEGIN;
 INSERT INTO do_action (tx_id,ctime,f,args) VALUES
     ($tx_id,$now,'My::addgroup', '{&quot;group&quot;:&quot;bob&quot;}'); # -- $ract_id2
 COMMIT;
</pre>
<p>4c) TM invokes &quot;My::addgroup&quot; the second time with -tx_action =&gt; 'fix_state'. Function sees that group exists, deletes it, and returns 200.</p>
<p>4d) TM updates &quot;last_action_id&quot;:</p>

<pre> BEGIN;
 UPDATE tx SET last_action_id=$uact_id2 WHERE id=$tx_id;
 COMMIT;
</pre>
<p>TM then continue to $uact_id1.</p>
<p>5a) TM invokes &quot;My::deluser&quot; the first time with -tx_action =&gt; 'check_state'.</p>
<p>5b) TM records undo_actions:</p>

<pre> BEGIN;
 INSERT INTO undo_action (tx_id,ctime,f,args) VALUES
     ($tx_id,$now,'My::adduser', '{&quot;user&quot;:&quot;bob&quot;}'); # -- $ract_id3
 COMMIT;
</pre>
<p>5c) TM invokes &quot;My::adduser&quot; the second time with &quot;-tx_action =&gt; 'fix_state'&quot;. Function sees that user exists, deletes it, and returns 200.</p>
<p>5d) TM updates &quot;last_action_id&quot;:</p>

<pre> BEGIN;
 UPDATE tx SET last_action_id=$uact_id1 WHERE id=$tx_id;
 COMMIT;
</pre>
<p>6) TM completes the undo process by setting transaction status to &quot;U&quot;:</p>

<pre> BEGIN;
 UPDATE tx SET status='U', last_action_id=NULL WHERE id=$tx_id;
 COMMIT;
</pre>
<p><i>Crash recovery</i></p>
<p>Recovery rolls back interrupted undoing process so that transaction status is back to &quot;C&quot; (committed). For more details, refer to &quot;Rollback of undoing (status u) transaction&quot;.</p>
<p>If crash happens before finishing step 2, no recovery is necessary.</p>
<p>If crash happens after step 2-3c, recovery resumes from step 3a since &quot;last_action_id&quot; is still unset. That is why &quot;My::mkdir&quot; needs to be idempotent and can check state, since it is potentially executed (step 3c) twice, before and after recovery.</p>
<p>If crash happens after step 3d-4c, recovery recovery resumes from step 4a since &quot;last_action_id&quot; is set to $uact_id3.</p>
<p>If crash happens after step 4d-5c, recovery resumes from step 5a since &quot;last_action_id&quot; is set to $uact_id2.</p>
<p>If crash happens after step 5d, recovery resumes from step 6.</p> <h3>Rolling back the undoing (status u) transaction</h3>
<p>If undo fails in the middle, rollback will happen. TM marks transaction status from &quot;u&quot; to &quot;v&quot;, this differentiates between an undo process in progress (in which case recovery should continue it until status is &quot;U&quot;) and a failed undo process (in which case recovery should rolls it back to status &quot;C&quot;).</p>
<p>TM will then perform actions from the &quot;do_action&quot; table. The process is similar to rollback of in-progress (status i) transaction, except that after rollback succeeds, transaction status is set to &quot;C&quot;.</p>
<p>If rollback fails, transaction status is set to &quot;X&quot;.</p>
<p>Transaction status progress:</p>

<pre> u -&gt; v -&gt; C # rollback succeeds
 u -&gt; v -&gt; X # rollback fails
</pre>
<p><i>Crash recovery</i></p>
<p>Recovery continues the rollback process.</p> <h3>Redo</h3>
<p>An undone transaction (status &quot;U&quot;) can be redone back to &quot;C&quot;. To do this, user invokes &quot;$tm-&gt;undo(tx_id =&gt; $tx_id)&quot;, where $tx_id is the ID of an undone transaction. If $tx_id is not supplied, the client's newest undone transaction is used. TM will first check that transaction status is indeed &quot;U&quot;.</p>
<p>TM will then set transaction status to &quot;d&quot; (redoing):</p>

<pre> BEGIN;
 UPDATE tx SET status='d' WHERE id=$tx_id;
 COMMIT;
</pre>
<p>This will prevent other clients trying to redo the same transaction. TM will then process actions found in &quot;do_action&quot; table, just like when performing normal action.</p>
<p>Transaction status progress:</p>

<pre> U -&gt; d -&gt; C
</pre>
<p><i>Crash recovery</i></p>
<p>Recovery rolls back the redoing process. See &quot;Rolling back a redoing (status d) transaction&quot;.</p> <h3>Rolling back a redoing (status d) transaction</h3>
<p>If redo fails in the middle, rollback will happen. TM marks transaction status from &quot;d&quot; to &quot;e&quot; (failed redo). This will differentiate between a redo process in progress (in which case recovery should continue it until status is &quot;C&quot;) and a failed redo process (in which case recovery should rolls it back to status &quot;U&quot;).</p>
<p>TM will perform actions from the &quot;undo_action&quot; table. The process is similar to rollback of an in-progress (status i) transaction, except that after rollback succeeds, transaction status is set to &quot;U&quot;.</p>
<p>If rollback fails, TM will set transaction status to &quot;X&quot;.</p>
<p>Transaction status progress:</p>

<pre> d -&gt; e -&gt; U # rollback succeeds
 d -&gt; e -&gt; X # rollback fails
</pre>
<p><i>Crash recovery</i></p>
<p>Recovery continues the rollback process.</p> <h3>Cleanup</h3>
<p>Cleanup is done at TM startup and at regular intervals. TM should delete (forget) all C and U transactions that are too old, or keep the number of those transactions under a certain limit, according to its settings. As soon as those transactions are deleted, they can no longer be undone/redone, since the undo actions data has been deleted too.</p>
<p>The cleanup process also deletes all X transactions, since they cannot be resolved anyway (TODO: perhaps some retry mechanism can be applied, if desired?)</p>
<p>Cleanup process also deletes all R transactions.</p>
<p>Cleanup process can also roll back any transactions with status &quot;i&quot; that have been going for too long without being committed/rolled back.</p> <h3>Savepoint</h3>
<p>Basically savepoint is just a label in the &quot;do_action&quot; table.</p>
<p>To mark a savepoint, user invokes &quot;$tm-&gt;savepoint(sp_id=&gt;$sp_id)&quot; where $sp_id is an arbitrary string from 1-64 characters. It must be unique within the transaction. If the same savepoint is used, the old savepoint is replaced by the new one.</p>
<p>To release (forget) a savepoint, user invokes &quot;$tm-&gt;release_savepoint(sp_id=&gt;$sp_id)&quot;. It just clears the label in the &quot;do_action&quot; table.</p>
<p>Rollback to a savepoint is just a normal rollback process, except we stop after finishing the undo actions of the corresponding action with the savepoint, and transaction status is set back to &quot;i&quot;. If savepoint is unknown (or marked before any action, which is effectively the same), we rollback everything in the transaction.</p> <h3>Discard</h3>
<p>User can optionally do a cleanup of her transactions by issuing &quot;$tm-&gt;discard(tx_id=&gt;$tx_id)&quot; or &quot;$tm-&gt;discard_all&quot;. Transactions that can be discarded are those with the final statuses: &quot;C&quot;, &quot;U&quot;, &quot;X&quot;.</p> <h2>FAQ</h2> <h3>Why is this useful?</h3>
<p>The protocol is a pretty generic and simple way to build transactional system, even on heterogenous, multiuser environment. If the functions are written carefully, the system can be reliable. And even if some of the ACID properties are compromised due to lack of real RM, the system is still useful for its undo/redo capability.</p> <h3>What are the drawbacks?</h3>
<p>The reliability of the system rests on the reliability of each involved function. One buggy function can break the transaction.</p> <h3>What about non-undoable actions?</h3>
<p>Non-undoable actions (like sending an email, permanently deleting files) should be executed outside the scope of transaction.</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Rinci&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Rinci&gt;.</p> <h2>SEE ALSO</h2>
<p>Transaction behavior is largely based on PostgreSQL.</p>
<p>Related specifications: Rinci::function, Riap::Transaction</p>
<p>Implementations: Perinci::Tx::Manager</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013, 2012 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Rinci&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
