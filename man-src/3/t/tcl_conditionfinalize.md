---
title: "tcl_conditionfinalize(3)"
name: "tcl_conditionfinalize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_conditionfinalize/"
description: "Tcl_ConditionNotify, Tcl_ConditionWait, Tcl_ConditionFinalize, Tcl_GetThreadData, Tcl_MutexLock, Tcl_MutexUnlock, Tcl_MutexFinalize, Tcl_CreateThread, Tcl_JoinThread – Tcl thread support"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_ConditionNotify, Tcl_ConditionWait, Tcl_ConditionFinalize, Tcl_GetThreadData, Tcl_MutexLock, Tcl_MutexUnlock, Tcl_MutexFinalize, Tcl_CreateThread, Tcl_JoinThread - Tcl thread support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_ConditionNotify(condPtr)
void
Tcl_ConditionWait(condPtr, mutexPtr, timePtr)
void
Tcl_ConditionFinalize(condPtr)
Void *
Tcl_GetThreadData(keyPtr, size)
void
Tcl_MutexLock(mutexPtr)
void
Tcl_MutexUnlock(mutexPtr)
void
Tcl_MutexFinalize(mutexPtr)
int
Tcl_CreateThread(idPtr, proc, clientData, stackSize, flags)
int
Tcl_JoinThread(id, result)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Condition <i>*condPtr</i> (in)</dt> 
<dd>A condition variable, which must be associated with a mutex lock.</dd> 
<dt>Tcl_Mutex <i>*mutexPtr</i> (in)</dt> 
<dd>A mutex lock.</dd> 
<dt>const Tcl_Time <i>*timePtr</i> (in)</dt> 
<dd>A time limit on the condition wait. NULL to wait forever. Note that a polling value of 0 seconds does not make much sense.</dd> 
<dt>Tcl_ThreadDataKey <i>*keyPtr</i> (in)</dt> 
<dd>This identifies a block of thread local storage. The key should be static and process-wide, yet each thread will end up associating a different block of storage with this key.</dd> 
<dt>int <i>*size</i> (in)</dt> 
<dd>The size of the thread local storage block. This amount of data is allocated and initialized to zero the first time each thread calls <b>Tcl_GetThreadData</b>.</dd> 
<dt>Tcl_ThreadId <i>*idPtr</i> (out)</dt> 
<dd>The referred storage will contain the id of the newly created thread as returned by the operating system.</dd> 
<dt>Tcl_ThreadId <i>id</i> (in)</dt> 
<dd>Id of the thread waited upon.</dd> 
<dt>Tcl_ThreadCreateProc <i>*proc</i> (in)</dt> 
<dd>This procedure will act as the <b>main()</b> of the newly created thread. The specified <i>clientData</i> will be its sole argument.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary information. Passed as sole argument to the <i>proc</i>.</dd> 
<dt>int <i>stackSize</i> (in)</dt> 
<dd>The size of the stack given to the new thread.</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>Bitmask containing flags allowing the caller to modify behavior of the new thread.</dd> 
<dt>int <i>*result</i> (out)</dt> 
<dd>The referred storage is used to place the exit code of the thread waited upon into it. <pre>    </pre> </dd>
</dl> <h2>INTRODUCTION</h2>
<p>Beginning with the 8.1 release, the Tcl core is thread safe, which allows you to incorporate Tcl into multithreaded applications without customizing the Tcl core. Starting with the 8.6 release, Tcl multithreading support is on by default. To disable Tcl multithreading support, you must include the <b>--disable-threads</b> option to <b>configure</b> when you configure and compile your Tcl core.</p>
<p>An important constraint of the Tcl threads implementation is that <i>only the thread that created a Tcl interpreter can use that</i> <i>interpreter</i>. In other words, multiple threads can not access the same Tcl interpreter. (However, a single thread can safely create and use multiple interpreters.)</p> <h2>DESCRIPTION</h2>
<p>Tcl provides <b>Tcl_CreateThread</b> for creating threads. The caller can determine the size of the stack given to the new thread and modify the behavior through the supplied <i>flags</i>. The value <b>TCL_THREAD_STACK_DEFAULT</b> for the <i>stackSize</i> indicates that the default size as specified by the operating system is to be used for the new thread. As for the flags, currently only the values <b>TCL_THREAD_NOFLAGS</b> and <b>TCL_THREAD_JOINABLE</b> are defined. The first of them invokes the default behavior with no special settings. Using the second value marks the new thread as <i>joinable</i>. This means that another thread can wait for the such marked thread to exit and join it.</p>
<p>Restrictions: On some UNIX systems the pthread-library does not contain the functionality to specify the stack size of a thread. The specified value for the stack size is ignored on these systems. Windows currently does not support joinable threads. This flag value is therefore ignored on this platform.</p>
<p>Tcl provides the <b>Tcl_ExitThread</b> and <b>Tcl_FinalizeThread</b> functions for terminating threads and invoking optional per-thread exit handlers. See the <b>Tcl_Exit</b> page for more information on these procedures.</p>
<p>The <b>Tcl_JoinThread</b> function is provided to allow threads to wait upon the exit of another thread, which must have been marked as joinable through usage of the <b>TCL_THREAD_JOINABLE</b>-flag during its creation via <b>Tcl_CreateThread</b>.</p>
<p>Trying to wait for the exit of a non-joinable thread or a thread which is already waited upon will result in an error. Waiting for a joinable thread which already exited is possible, the system will retain the necessary information until after the call to <b>Tcl_JoinThread</b>. This means that not calling <b>Tcl_JoinThread</b> for a joinable thread will cause a memory leak.</p>
<p>The <b>Tcl_GetThreadData</b> call returns a pointer to a block of thread-private data. Its argument is a key that is shared by all threads and a size for the block of storage. The storage is automatically allocated and initialized to all zeros the first time each thread asks for it. The storage is automatically deallocated by <b>Tcl_FinalizeThread</b>.</p> <h3>SYNCHRONIZATION AND COMMUNICATION</h3>
<p>Tcl provides <b>Tcl_ThreadQueueEvent</b> and <b>Tcl_ThreadAlert</b> for handling event queuing in multithreaded applications. See the <b>Notifier</b> manual page for more information on these procedures.</p>
<p>A mutex is a lock that is used to serialize all threads through a piece of code by calling <b>Tcl_MutexLock</b> and <b>Tcl_MutexUnlock</b>. If one thread holds a mutex, any other thread calling <b>Tcl_MutexLock</b> will block until <b>Tcl_MutexUnlock</b> is called. A mutex can be destroyed after its use by calling <b>Tcl_MutexFinalize</b>. The result of locking a mutex twice from the same thread is undefined. On some platforms it will result in a deadlock. The <b>Tcl_MutexLock</b>, <b>Tcl_MutexUnlock</b> and <b>Tcl_MutexFinalize</b> procedures are defined as empty macros if not compiling with threads enabled. For declaration of mutexes the <b>TCL_DECLARE_MUTEX</b> macro should be used. This macro assures correct mutex handling even when the core is compiled without threads enabled.</p>
<p>A condition variable is used as a signaling mechanism: a thread can lock a mutex and then wait on a condition variable with <b>Tcl_ConditionWait</b>. This atomically releases the mutex lock and blocks the waiting thread until another thread calls <b>Tcl_ConditionNotify</b>. The caller of <b>Tcl_ConditionNotify</b> should have the associated mutex held by previously calling <b>Tcl_MutexLock</b>, but this is not enforced. Notifying the condition variable unblocks all threads waiting on the condition variable, but they do not proceed until the mutex is released with <b>Tcl_MutexUnlock</b>. The implementation of <b>Tcl_ConditionWait</b> automatically locks the mutex before returning.</p>
<p>The caller of <b>Tcl_ConditionWait</b> should be prepared for spurious notifications by calling <b>Tcl_ConditionWait</b> within a while loop that tests some invariant.</p>
<p>A condition variable can be destroyed after its use by calling <b>Tcl_ConditionFinalize</b>.</p>
<p>The <b>Tcl_ConditionNotify</b>, <b>Tcl_ConditionWait</b> and <b>Tcl_ConditionFinalize</b> procedures are defined as empty macros if not compiling with threads enabled.</p> <h3>INITIALIZATION</h3>
<p>All of these synchronization objects are self-initializing. They are implemented as opaque pointers that should be NULL upon first use. The mutexes and condition variables are either cleaned up by process exit handlers (if living that long) or explicitly by calls to <b>Tcl_MutexFinalize</b> or <b>Tcl_ConditionFinalize</b>. Thread local storage is reclaimed during <b>Tcl_FinalizeThread</b>.</p> <h2>SCRIPT-LEVEL ACCESS TO THREADS</h2>
<p>Tcl provides no built-in commands for scripts to use to create, manage, or join threads, nor any script-level access to mutex or condition variables. It provides such facilities only via C interfaces, and leaves it up to packages to expose these matters to the script level. One such package is the <b>Thread</b> package.</p> <h2>EXAMPLE</h2>
<p>To create a thread with portable code, its implementation function should be declared as follows:</p>
 <pre>static <b>Tcl_ThreadCreateProc</b> MyThreadImplFunc;</pre> <p>It should then be defined like this example, which just counts up to a given value and then finishes.</p>
 <pre>static <b>Tcl_ThreadCreateType</b>
MyThreadImplFunc(
    ClientData clientData)
{
    int i, limit = (int) clientData;
    for (i=0 ; i&lt;limit ; i++) {
        /* doing nothing at all here */
    }
    <b>TCL_THREAD_CREATE_RETURN</b>;
}</pre> <p>To create the above thread, make it execute, and wait for it to finish, we would do this:</p>
 <pre>int limit = 1000000000;
ClientData limitData = (void*)((intptr_t) limit);
Tcl_ThreadId id;    <i>/* holds identity of thread created */</i>
int result;
if (<b>Tcl_CreateThread</b>(&amp;id, MyThreadImplFunc, limitData,
        <b>TCL_THREAD_STACK_DEFAULT</b>,
        <b>TCL_THREAD_JOINABLE</b>) != TCL_OK) {
    <i>/* Thread did not create correctly */</i>
    return;
}
<i>/* Do something else for a while here */</i>
if (<b>Tcl_JoinThread</b>(id, &amp;result) != TCL_OK) {
    <i>/* Thread did not finish properly */</i>
    return;
}
<i>/* All cleaned up nicely */</i></pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_getcurrentthread/">Tcl_GetCurrentThread</a>(3tcl), <a href="/docs/linux/man/3-tcl_threadqueueevent/">Tcl_ThreadQueueEvent</a>(3tcl), <a href="/docs/linux/man/3-tcl_threadalert/">Tcl_ThreadAlert</a>(3tcl), <a href="/docs/linux/man/3-tcl_exitthread/">Tcl_ExitThread</a>(3tcl), <a href="/docs/linux/man/3-tcl_finalizethread/">Tcl_FinalizeThread</a>(3tcl), <a href="/docs/linux/man/3-tcl_createthreadexithandler/">Tcl_CreateThreadExitHandler</a>(3tcl), <a href="/docs/linux/man/3-tcl_deletethreadexithandler/">Tcl_DeleteThreadExitHandler</a>(3tcl), Thread</p> <h2>KEYWORDS</h2>
<p>thread, mutex, condition variable, thread local storage</p>
