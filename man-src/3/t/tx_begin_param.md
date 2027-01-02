---
title: "tx_begin_param(3)"
name: "tx_begin_param"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tx_begin_param/"
description: "pmemobj_tx_stage(),"
---

<p><b>pmemobj_tx_stage</b>(),</p>
<p><b>pmemobj_tx_begin</b>(), <b>pmemobj_tx_lock</b>(), <b>pmemobj_tx_xlock</b>(), <b>pmemobj_tx_abort</b>(), <b>pmemobj_tx_commit</b>(), <b>pmemobj_tx_end</b>(), <b>pmemobj_tx_errno</b>(), <b>pmemobj_tx_process</b>(),</p>
<p><b>TX_BEGIN_PARAM</b>(), <b>TX_BEGIN_CB</b>(), <b>TX_BEGIN</b>(), <b>TX_ONABORT</b>, <b>TX_ONCOMMIT</b>, <b>TX_FINALLY</b>, <b>TX_END</b>,</p>
<p><b>pmemobj_tx_log_append_buffer</b>(), <b>pmemobj_tx_xlog_append_buffer</b>(), <b>pmemobj_tx_log_auto_alloc</b>(), <b>pmemobj_tx_log_snapshots_max_size</b>(), <b>pmemobj_tx_log_intents_max_size</b>(),</p>
<p><b>pmemobj_tx_set_user_data</b>(), <b>pmemobj_tx_get_user_data</b>(),</p>
<p><b>pmemobj_tx_set_failure_behavior</b>(), <b>pmemobj_tx_get_failure_behavior</b>() - transactional object manipulation</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
enum pobj_tx_stage pmemobj_tx_stage(void);
int pmemobj_tx_begin(PMEMobjpool *pop, jmp_buf *env, enum pobj_tx_param, ...);
int pmemobj_tx_lock(enum tx_lock lock_type, void *lockp);
int pmemobj_tx_xlock(enum tx_lock lock_type, void *lockp, uint64_t flags);
void pmemobj_tx_abort(int errnum);
void pmemobj_tx_commit(void);
int pmemobj_tx_end(void);
int pmemobj_tx_errno(void);
void pmemobj_tx_process(void);
TX_BEGIN_PARAM(PMEMobjpool *pop, ...)
TX_BEGIN_CB(PMEMobjpool *pop, cb, arg, ...)
TX_BEGIN(PMEMobjpool *pop)
TX_ONABORT
TX_ONCOMMIT
TX_FINALLY
TX_END
int pmemobj_tx_log_append_buffer(enum pobj_log_type type, void *addr, size_t size);
int pmemobj_tx_xlog_append_buffer(enum pobj_log_type type, void *addr, size_t size, uint64_t flags);
int pmemobj_tx_log_auto_alloc(enum pobj_log_type type, int on_off);
size_t pmemobj_tx_log_snapshots_max_size(size_t *sizes, size_t nsizes);
size_t pmemobj_tx_log_intents_max_size(size_t nintents);
void pmemobj_tx_set_user_data(void *data);
void *pmemobj_tx_get_user_data(void);
void pmemobj_tx_set_failure_behavior(enum pobj_tx_failure_behavior behavior);
enum pobj_tx_failure_behavior pmemobj_tx_get_failure_behavior(void);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The non-transactional functions and macros described in <b><a href="/docs/linux/man/3-pmemobj_alloc/">pmemobj_alloc</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_list_insert/">pmemobj_list_insert</a></b>(3) and <b><a href="/docs/linux/man/3-pobj_list_head/">POBJ_LIST_HEAD</a></b>(3) only guarantee the atomicity of a single operation on an object. In case of more complex changes involving multiple operations on an object, or allocation and modification of multiple objects, data consistency and fail-safety may be provided only by using <i>atomic</i> <i>transactions</i>.</p>
<p>A transaction is defined as series of operations on persistent memory objects that either all occur, or nothing occurs. In particular, if the execution of a transaction is interrupted by a power failure or a system crash, it is guaranteed that after system restart, all the changes made as a part of the uncompleted transaction will be rolled back, restoring the consistent state of the memory pool from the moment when the transaction was started.</p>
<p>Note that transactions do not provide atomicity with respect to other threads. All the modifications performed within the transactions are immediately visible to other threads. Therefore it is the responsibility of the application to implement a proper thread synchronization mechanism.</p>
<p>Each thread may have only one transaction open at a time, but that transaction may be nested. Nested transactions are flattened. Committing the nested transaction does not commit the outer transaction; however, errors in the nested transaction are propagated up to the outermost level, resulting in the interruption of the entire transaction.</p>
<p>Each transaction is visible only for the thread that started it. No other threads can add operations, commit or abort the transaction initiated by another thread. Multiple threads may have transactions open on a given memory pool at the same time.</p>
<p>Please see the <b>CAVEATS</b> section below for known limitations of the transactional API.</p>
<p>The <b>pmemobj_tx_stage</b>() function returns the current <i>transaction stage</i> for a thread. Stages are changed only by the <b>pmemobj_tx_*</b>() functions. Transaction stages are defined as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>TX_STAGE_NONE</b> - no open transaction in this thread</dd> 
<dt>•</dt> 
<dd><b>TX_STAGE_WORK</b> - transaction in progress</dd> 
<dt>•</dt> 
<dd><b>TX_STAGE_ONCOMMIT</b> - successfully committed</dd> 
<dt>•</dt> 
<dd><b>TX_STAGE_ONABORT</b> - starting the transaction failed or transaction aborted</dd> 
<dt>•</dt> 
<dd><b>TX_STAGE_FINALLY</b> - ready for clean up</dd>
</dl>
<p>The <b>pmemobj_tx_begin</b>() function starts a new transaction in the current thread. If called within an open transaction, it starts a nested transaction. The caller may use the <i>env</i> argument to provide a pointer to a calling environment to be restored in case of transaction abort. This information must be provided by the caller using the <b><a href="/docs/linux/man/3-setjmp/">setjmp</a></b>(3) macro.</p>
<p>A new transaction may be started only if the current stage is <b>TX_STAGE_NONE</b> or <b>TX_STAGE_WORK</b>. If successful, the <i>transaction stage</i> changes to <b>TX_STAGE_WORK</b>. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>.</p>
<p>Optionally, a list of parameters for the transaction may be provided. Each parameter consists of a type followed by a type-specific number of values. Currently there are 4 types:</p>
<dl> 
<dt>•</dt> 
<dd><b>TX_PARAM_NONE</b>, used as a termination marker. No following value.</dd> 
<dt>•</dt> 
<dd><b>TX_PARAM_MUTEX</b>, followed by one value, a pmem-resident PMEMmutex</dd> 
<dt>•</dt> 
<dd><b>TX_PARAM_RWLOCK</b>, followed by one value, a pmem-resident PMEMrwlock</dd> 
<dt>•</dt> 
<dd><b>TX_PARAM_CB</b>, followed by two values: a callback function of type <i>pmemobj_tx_callback</i>, and a void pointer</dd>
</dl>
<p>Using <b>TX_PARAM_MUTEX</b> or <b>TX_PARAM_RWLOCK</b> causes the specified lock to be acquired at the beginning of the transaction. <b>TX_PARAM_RWLOCK</b> acquires the lock for writing. It is guaranteed that <b>pmemobj_tx_begin</b>() will acquire all locks prior to successful completion, and they will be held by the current thread until the outermost transaction is finished. Locks are taken in order from left to right. To avoid deadlocks, the user is responsible for proper lock ordering.</p>
<p><b>TX_PARAM_CB</b> registers the specified callback function to be executed at each transaction stage. For <b>TX_STAGE_WORK</b>, the callback is executed prior to commit. For all other stages, the callback is executed as the first operation after a stage change. It will also be called after each transaction; in this case the <i>stage</i> parameter will be set to <b>TX_STAGE_NONE</b>. <i>pmemobj_tx_callback</i> must be compatible with:</p>
<dl> 
 
<dd> <pre>void func(PMEMobjpool *pop, enum pobj_tx_stage stage, void *arg)
    </pre> </dd>
</dl>
<p><i>pop</i> is a pool identifier used in <b>pmemobj_tx_begin</b>(), <i>stage</i> is a current transaction stage and <i>arg</i> is the second parameter of <b>TX_PARAM_CB</b>. Without considering transaction nesting, this mechanism can be considered an alternative method for executing code between stages (instead of <b>TX_ONCOMMIT</b>, <b>TX_ONABORT</b>, etc). However, there are 2 significant differences when nested transactions are used:</p>
<dl> 
<dt>•</dt> 
<dd>The registered function is executed only in the outermost transaction, even if registered in an inner transaction.</dd> 
<dt>•</dt> 
<dd>There can be only one callback in the entire transaction, that is, the callback cannot be changed in an inner transaction.</dd>
</dl>
<p>Note that <b>TX_PARAM_CB</b> does not replace the <b>TX_ONCOMMIT</b>, <b>TX_ONABORT</b>, etc. macros. They can be used together: the callback will be executed <i>before</i> a <b>TX_ONCOMMIT</b>, <b>TX_ONABORT</b>, etc. section.</p>
<p><b>TX_PARAM_CB</b> can be used when the code dealing with transaction stage changes is shared between multiple users or when it must be executed only in the outer transaction. For example it can be very useful when the application must synchronize persistent and transient state.</p>
<p>The <b>pmemobj_tx_lock</b>() function acquires the lock <i>lockp</i> of type <i>lock_type</i> and adds it to the current transaction. <i>lock_type</i> may be <b>TX_LOCK_MUTEX</b> or <b>TX_LOCK_RWLOCK</b>; <i>lockp</i> must be of type <i>PMEMmutex</i> or <i>PMEMrwlock</i>, respectively. If <i>lock_type</i> is <b>TX_LOCK_RWLOCK</b> the lock is acquired for writing. If the lock is not successfully acquired, the function returns an error number. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_xlock</b>() function behaves exactly the same as <b>pmemobj_tx_lock</b>() when <i>flags</i> equals <b>POBJ_XLOCK_NO_ABORT</b>. When <i>flags</i> equals 0 and if the lock is not successfully acquired,the transaction is aborted. <i>flags</i> is a bitmask of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XLOCK_NO_ABORT</b> - if the function does not end successfully, do not abort the transaction.</dd>
</dl>
<p><b>pmemobj_tx_abort</b>() aborts the current transaction and causes a transition to <b>TX_STAGE_ONABORT</b>. If <i>errnum</i> is equal to 0, the transaction error code is set to <b>ECANCELED</b>; otherwise, it is set to <i>errnum</i>. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_commit</b>() function commits the current open transaction and causes a transition to <b>TX_STAGE_ONCOMMIT</b>. If called in the context of the outermost transaction, all the changes may be considered as durably written upon successful completion. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_end</b>() function performs a cleanup of the current transaction. If called in the context of the outermost transaction, it releases all the locks acquired by <b>pmemobj_tx_begin</b>() for outer and nested transactions. If called in the context of a nested transaction, it returns to the context of the outer transaction in <b>TX_STAGE_WORK</b>, without releasing any locks. The <b>pmemobj_tx_end</b>() function can be called during <b>TX_STAGE_NONE</b> if transitioned to this stage using <b>pmemobj_tx_process</b>(). If not already in <b>TX_STAGE_NONE</b>, it causes the transition to <b>TX_STAGE_NONE</b>. <b>pmemobj_tx_end</b> must always be called for each <b>pmemobj_tx_begin</b>(), even if starting the transaction failed. This function must <i>not</i> be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_errno</b>() function returns the error code of the last transaction.</p>
<p>The <b>pmemobj_tx_process</b>() function performs the actions associated with the current stage of the transaction, and makes the transition to the next stage. It must be called in a transaction. The current stage must always be obtained by a call to <b>pmemobj_tx_stage</b>(). <b>pmemobj_tx_process</b>() performs the following transitions in the transaction stage flow:</p>
<dl> 
<dt>•</dt> 
<dd><b>TX_STAGE_WORK</b> -&gt; <b>TX_STAGE_ONCOMMIT</b></dd> 
<dt>•</dt> 
<dd><b>TX_STAGE_ONABORT</b> -&gt; <b>TX_STAGE_FINALLY</b></dd> 
<dt>•</dt> 
<dd><b>TX_STAGE_ONCOMMIT</b> -&gt; <b>TX_STAGE_FINALLY</b></dd> 
<dt>•</dt> 
<dd><b>TX_STAGE_FINALLY</b> -&gt; <b>TX_STAGE_NONE</b></dd> 
<dt>•</dt> 
<dd><b>TX_STAGE_NONE</b> -&gt; <b>TX_STAGE_NONE</b></dd>
</dl>
<p><b>pmemobj_tx_process</b>() must not be called after calling <b>pmemobj_tx_end</b>() for the outermost transaction.</p>
<p>In addition to the above API, <b>libpmemobj</b>(7) offers a more intuitive method of building transactions using the set of macros described below. When using these macros, the complete transaction flow looks like this:</p>
<dl> 
 
<dd> <pre>TX_BEGIN(Pop) {
    /* the actual transaction code goes here... */
} TX_ONCOMMIT {
    /*
     * optional - executed only if the above block
     * successfully completes
     */
} TX_ONABORT {
    /*
     * optional - executed only if starting the transaction fails,
     * or if transaction is aborted by an error or a call to
     * pmemobj_tx_abort()
     */
} TX_FINALLY {
    /*
     * optional - if exists, it is executed after
     * TX_ONCOMMIT or TX_ONABORT block
     */
} TX_END /* mandatory */
    </pre> </dd> 
 
<dd> <pre>TX_BEGIN_PARAM(PMEMobjpool *pop, ...)
TX_BEGIN_CB(PMEMobjpool *pop, cb, arg, ...)
TX_BEGIN(PMEMobjpool *pop)
    </pre> </dd>
</dl>
<p>The <b>TX_BEGIN_PARAM</b>(), <b>TX_BEGIN_CB</b>() and <b>TX_BEGIN</b>() macros start a new transaction in the same way as <b>pmemobj_tx_begin</b>(), except that instead of the environment buffer provided by a caller, they set up the local <i>jmp_buf</i> buffer and use it to catch the transaction abort. The <b>TX_BEGIN</b>() macro starts a transaction without any options. <b>TX_BEGIN_PARAM</b> may be used when there is a need to acquire locks prior to starting a transaction (such as for a multi-threaded program) or set up a transaction stage callback. <b>TX_BEGIN_CB</b> is just a wrapper around <b>TX_BEGIN_PARAM</b> that validates the callback signature. (For compatibility there is also a <b>TX_BEGIN_LOCK</b> macro, which is an alias for <b>TX_BEGIN_PARAM</b>). Each of these macros must be followed by a block of code with all the operations that are to be performed atomically.</p>
<p>The <b>TX_ONABORT</b> macro starts a block of code that will be executed only if starting the transaction fails due to an error in <b>pmemobj_tx_begin</b>(), or if the transaction is aborted. This block is optional, but in practice it should not be omitted. If it is desirable to crash the application when a transaction aborts and there is no <b>TX_ONABORT</b> section, the application can define the <b>POBJ_TX_CRASH_ON_NO_ONABORT</b> macro before inclusion of <b>&lt;libpmemobj.h&gt;</b>. This provides a default <b>TX_ONABORT</b> section which just calls <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3).</p>
<p>The <b>TX_ONCOMMIT</b> macro starts a block of code that will be executed only if the transaction is successfully committed, which means that the execution of code in the <b>TX_BEGIN</b>() block has not been interrupted by an error or by a call to <b>pmemobj_tx_abort</b>(). This block is optional.</p>
<p>The <b>TX_FINALLY</b> macro starts a block of code that will be executed regardless of whether the transaction is committed or aborted. This block is optional.</p>
<p>The <b>TX_END</b> macro cleans up and closes the transaction started by the <b>TX_BEGIN</b>() / <b>TX_BEGIN_PARAM</b>() / <b>TX_BEGIN_CB</b>() macros. It is mandatory to terminate each transaction with this macro. If the transaction was aborted, <i>errno</i> is set appropriately.</p> <h3>TRANSACTION LOG TUNING</h3>
<p>From libpmemobj implementation perspective there are two types of operations in a transaction:</p>
<dl> 
<dt>•</dt> 
<dd><b>snapshots</b>, where action must be persisted immediately,</dd> 
<dt>•</dt> 
<dd><b>intents</b>, where action can be persisted at the transaction commit phase</dd>
</dl>
<p><b><a href="/docs/linux/man/3-pmemobj_tx_add_range/">pmemobj_tx_add_range</a></b>(3) and all its variants belong to the <b>snapshots</b> group.</p>
<p><b><a href="/docs/linux/man/3-pmemobj_tx_alloc/">pmemobj_tx_alloc</a></b>(3) (with its variants), <b><a href="/docs/linux/man/3-pmemobj_tx_free/">pmemobj_tx_free</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_realloc/">pmemobj_tx_realloc</a></b>(3) (with its variants) and <b><a href="/docs/linux/man/3-pmemobj_tx_publish/">pmemobj_tx_publish</a></b>(3) belong to the <b>intents</b> group. Even though <b>pmemobj_tx_alloc</b>() allocates memory immediately, it modifies only the runtime state and postpones persistent memory modifications to the commit phase. <b><a href="/docs/linux/man/3-pmemobj_tx_free/">pmemobj_tx_free</a></b>(3) cannot free the object immediately, because of possible transaction rollback, so it postpones both the action and persistent memory modifications to the commit phase. <b><a href="/docs/linux/man/3-pmemobj_tx_realloc/">pmemobj_tx_realloc</a></b>(3) is just a combination of those two. <b><a href="/docs/linux/man/3-pmemobj_tx_publish/">pmemobj_tx_publish</a></b>(3) postpones reservations and deferred frees to the commit phase.</p>
<p>Those two types of operations (snapshots and intents) require that libpmemobj builds a persistent log of operations. Intent log (also known as a “redo log”) is applied on commit and snapshot log (also known as an “undo log”) is applied on abort.</p>
<p>When libpmemobj transaction starts, it’s not possible to predict how much persistent memory space will be needed for those logs. This means that libpmemobj must internally allocate this space whenever it’s needed. This has two downsides:</p>
<dl> 
<dt>•</dt> 
<dd>when transaction snapshots a lot of memory or does a lot of allocations, libpmemobj may need to do many internal allocations, which must be freed when transaction ends, adding time overhead when big transactions are frequent,</dd> 
<dt>•</dt> 
<dd>transactions can start to fail due to not enough space for logs - this can be especially problematic for transactions that want to <b>deallocate</b> objects, as those might also fail</dd>
</dl>
<p>To solve both of these problems libpmemobj exposes the following functions:</p>
<dl> 
<dt>•</dt> 
<dd><b>pmemobj_tx_log_append_buffer</b>(),</dd> 
<dt>•</dt> 
<dd><b>pmemobj_tx_xlog_append_buffer</b>(),</dd> 
<dt>•</dt> 
<dd><b>pmemobj_tx_log_auto_alloc</b>()</dd>
</dl>
<p><b>pmemobj_tx_log_append_buffer</b>() appends a given range of memory [<i>addr</i>, <i>addr</i> + <i>size</i>) to the log <i>type</i> of the current transaction. <i>type</i> can be one of the two values (with meanings described above):</p>
<dl> 
<dt>•</dt> 
<dd><b>TX_LOG_TYPE_SNAPSHOT</b>,</dd> 
<dt>•</dt> 
<dd><b>TX_LOG_TYPE_INTENT</b></dd>
</dl>
<p>The range of memory <b>must</b> belong to the same pool the transaction is on and <b>must not</b> be used by more than one thread at the same time. The latter condition can be verified with tx.debug.verify_user_buffers ctl (see <b><a href="/docs/linux/man/3-pmemobj_ctl_get/">pmemobj_ctl_get</a></b>(3)).</p>
<p>The <b>pmemobj_tx_xlog_append_buffer</b>() function behaves exactly the same as <b>pmemobj_tx_log_append_buffer</b>() when <i>flags</i> equals zero. <i>flags</i> is a bitmask of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XLOG_APPEND_BUFFER_NO_ABORT</b> - if the function does not end successfully, do not abort the transaction.</dd>
</dl>
<p><b>pmemobj_tx_log_snapshots_max_size</b> calculates the <b>maximum</b> size of a buffer which will be able to hold <i>nsizes</i> snapshots, each of size <i>sizes[i]</i>. Application should not expect this function to return the same value between restarts. In future versions of libpmemobj this function can return smaller (because of better accuracy or space optimizations) or higher (because of higher alignment required for better performance) value. This function is independent of transaction stage and can be called both inside and outside of transaction. If the returned value S is greater than <b>PMEMOBJ_MAX_ALLOC_SIZE</b>, the buffer should be split into N chunks of size <b>PMEMOBJ_MAX_ALLOC_SIZE</b>, where N is equal to (S / <b>PMEMOBJ_MAX_ALLOC_SIZE</b>) (rounded down) and the last chunk of size (S - (N * <b>PMEMOBJ_MAX_ALLOC_SIZE</b>)).</p>
<p><b>pmemobj_tx_log_intents_max_size</b> calculates the <b>maximum</b> size of a buffer which will be able to hold <i>nintents</i> intents. Just like with <b>pmemobj_tx_log_snapshots_max_size</b>, application should not expect this function to return the same value between restarts, for the same reasons. This function is independent of transaction stage and can be called both inside and outside of transaction.</p>
<p><b>pmemobj_tx_log_auto_alloc</b>() disables (<i>on_off</i> set to 0) or enables (<i>on_off</i> set to 1) automatic allocation of internal logs of given <i>type</i>. It can be used to verify that the buffer set with <b>pmemobj_tx_log_append_buffer</b>() is big enough to hold the log, without reaching out-of-space scenario.</p>
<p>The <b>pmemobj_tx_set_user_data</b>() function associates custom volatile state, represented by pointer <i>data</i>, with the current transaction. This state can later be retrieved using <b>pmemobj_tx_get_user_data</b>() function. If <b>pmemobj_tx_set_user_data</b>() was not called for a current transaction, <b>pmemobj_tx_get_user_data</b>() will return NULL. These functions must be called during <b>TX_STAGE_WORK</b> or <b>TX_STAGE_ONABORT</b> or <b>TX_STAGE_ONCOMMIT</b> or <b>TX_STAGE_FINALLY</b>.</p>
<p><b>pmemobj_tx_set_failure_behavior</b>() specifies what should happen in case of an error within the transaction. It only affects functions which take a NO_ABORT flag. If <b>pmemobj_tx_set_failure_behavior</b>() is called with POBJ_TX_FAILURE_RETURN a NO_ABORT flag is implicitly passed to all functions which accept this flag. If called with POBJ_TX_FAILURE_ABORT then all functions abort the transaction (unless NO_ABORT flag is passed explicitly). This setting is inherited by inner transactions. It does not affect any of the outer transactions. Aborting on failure is the default behavior. <b>pmemobj_tx_get_failure_behavior</b>() returns failure behavior for the current transaction. Both <b>pmemobj_tx_set_failure_behavior</b>() and <b>pmemobj_tx_get_failure_behavior</b>() must be called during <b>TX_STAGE_WORK</b>.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmemobj_tx_stage</b>() function returns the stage of the current transaction stage for a thread.</p>
<p>On success, <b>pmemobj_tx_begin</b>() returns 0. Otherwise, an error number is returned.</p>
<p>The <b>pmemobj_tx_begin</b>() and <b>pmemobj_tx_lock</b>() functions return zero if <i>lockp</i> is successfully added to the transaction. Otherwise, an error number is returned.</p>
<p>The <b>pmemobj_tx_xlock</b>() function return zero if <i>lockp</i> is successfully added to the transaction. Otherwise, the error number is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XLOCK_NO_ABORT</b>, the transaction is aborted.</p>
<p>The <b>pmemobj_tx_abort</b>() and <b>pmemobj_tx_commit</b>() functions return no value.</p>
<p>The <b>pmemobj_tx_end</b>() function returns 0 if the transaction was successful. Otherwise it returns the error code set by <b>pmemobj_tx_abort</b>(). Note that <b>pmemobj_tx_abort</b>() can be called internally by the library.</p>
<p>The <b>pmemobj_tx_errno</b>() function returns the error code of the last transaction.</p>
<p>The <b>pmemobj_tx_process</b>() function returns no value.</p>
<p>On success, <b>pmemobj_tx_log_append_buffer</b>() returns 0. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>errno</b> is set appropriately and transaction is aborted.</p>
<p>On success, <b>pmemobj_tx_xlog_append_buffer</b>() returns 0. Otherwise, the error number is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XLOG_NO_ABORT</b>, the transaction is aborted.</p>
<p>On success, <b>pmemobj_tx_log_auto_alloc</b>() returns 0. Otherwise, the transaction is aborted and an error number is returned.</p>
<p>On success, <b>pmemobj_tx_log_snapshots_max_size</b>() returns size of the buffer. On failure it returns <i>SIZE_MAX</i> and sets <i>errno</i> appropriately.</p>
<p>On success, <b>pmemobj_tx_log_intents_max_size</b>() returns size of the buffer. On failure it returns <i>SIZE_MAX</i> and sets <i>errno</i> appropriately.</p> <h2>CAVEATS</h2>
<p>Transaction flow control is governed by the <b><a href="/docs/linux/man/3-setjmp/">setjmp</a></b>(3) and <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) macros, and they are used in both the macro and function flavors of the API. The transaction will longjmp on transaction abort. This has one major drawback, which is described in the ISO C standard subsection 7.13.2.1. It says that <b>the values of objects of automatic storage duration</b> <b>that are local to the function containing the setjmp invocation that do</b> <b>not have volatile-qualified type and have been changed between the</b> <b>setjmp invocation and longjmp call are indeterminate.</b></p>
<p>The following example illustrates the issue described above.</p>
<dl> 
 
<dd> <pre>int *bad_example_1 = (int *)0xBAADF00D;
int *bad_example_2 = (int *)0xBAADF00D;
int *bad_example_3 = (int *)0xBAADF00D;
int * volatile good_example = (int *)0xBAADF00D;
TX_BEGIN(pop) {
    bad_example_1 = malloc(sizeof(int));
    bad_example_2 = malloc(sizeof(int));
    bad_example_3 = malloc(sizeof(int));
    good_example = malloc(sizeof(int));
    /* manual or library abort called here */
    pmemobj_tx_abort(EINVAL);
} TX_ONCOMMIT {
    /*
     * This section is longjmp-safe
     */
} TX_ONABORT {
    /*
     * This section is not longjmp-safe
     */
    free(good_example); /* OK */
    free(bad_example_1); /* undefined behavior */
} TX_FINALLY {
    /*
     * This section is not longjmp-safe on transaction abort only
     */
    free(bad_example_2); /* undefined behavior */
} TX_END
free(bad_example_3); /* undefined behavior */
    </pre> </dd>
</dl>
<p>Objects which are not volatile-qualified, are of automatic storage duration and have been changed between the invocations of <b><a href="/docs/linux/man/3-setjmp/">setjmp</a></b>(3) and <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) (that also means within the work section of the transaction after <b>TX_BEGIN</b>()) should not be used after a transaction abort, or should be used with utmost care. This also includes code after the <b>TX_END</b> macro.</p>
<p><b>libpmemobj</b>(7) is not cancellation-safe. The pool will never be corrupted because of a canceled thread, but other threads may stall waiting on locks taken by that thread. If the application wants to use <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), it must disable cancellation before calling any <b>libpmemobj</b>(7) APIs (see <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3) with <b>PTHREAD_CANCEL_DISABLE</b>), and re-enable it afterwards. Deferring cancellation (<b><a href="/docs/linux/man/3-pthread_setcanceltype/">pthread_setcanceltype</a></b>(3) with <b>PTHREAD_CANCEL_DEFERRED</b>) is not safe enough, because <b>libpmemobj</b>(7) internally may call functions that are specified as cancellation points in POSIX.</p>
<p><b>libpmemobj</b>(7) relies on the library destructor being called from the main thread. For this reason, all functions that might trigger destruction (e.g. <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3)) should be called in the main thread. Otherwise some of the resources associated with that thread might not be cleaned up properly.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3), <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_add_range/">pmemobj_tx_add_range</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_alloc/">pmemobj_tx_alloc</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setcanceltype/">pthread_setcanceltype</a></b>(3), <b><a href="/docs/linux/man/3-setjmp/">setjmp</a></b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
