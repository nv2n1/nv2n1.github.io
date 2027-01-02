---
title: "thread3(3)"
name: "thread3"
section: "3"
letter: "t"
url: "/docs/linux/man/3-thread3/"
description: "thread – Extension for script access to Tcl threading"
---

<p>thread – Extension for script access to Tcl threading</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 9.0</p><p>package require thread ?3.0?</p><p>thread::create ?-joinable? ?-preserved? ?script?</p><p>thread::preserve ?id?</p><p>thread::release ?-wait? ?id?</p><p>thread::id</p><p>thread::errorproc ?procname?</p><p>thread::cancel ?-unwind? id ?result?</p><p>thread::unwind</p><p>thread::exit ?status?</p><p>thread::names</p><p>thread::exists id</p><p>thread::send ?-async? ?-head? id script ?varname?</p><p>thread::broadcast script</p><p>thread::wait</p><p>thread::eval ?-lock mutex? arg ?arg ...?</p><p>thread::join id</p><p>thread::configure id ?option? ?value? ?...?</p><p>thread::transfer id channel</p><p>thread::detach channel</p><p>thread::attach channel</p><p>thread::mutex</p><p>thread::mutex create ?-recursive?</p><p>thread::mutex destroy mutex</p><p>thread::mutex lock mutex</p><p>thread::mutex unlock mutex</p><p>thread::rwmutex</p><p>thread::rwmutex create</p><p>thread::rwmutex destroy mutex</p><p>thread::rwmutex rlock mutex</p><p>thread::rwmutex wlock mutex</p><p>thread::rwmutex unlock mutex</p><p>thread::cond</p><p>thread::cond create</p><p>thread::cond destroy cond</p><p>thread::cond notify cond</p><p>thread::cond wait cond mutex ?ms?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>thread</b> extension creates threads that contain Tcl interpreters, and it lets you send scripts to those threads for evaluation. Additionally, it provides script-level access to basic thread synchronization primitives, like mutexes and condition variables.</p> <h2>COMMANDS</h2>
<p>This section describes commands for creating and destroying threads and sending scripts to threads for evaluation.</p>
<dl> 
<dt><b>thread::create</b> ?-joinable? ?-preserved? ?script?</dt> 
<dd>This command creates a thread that contains a Tcl interpreter. The Tcl interpreter either evaluates the optional <b>script</b>, if specified, or it waits in the event loop for scripts that arrive via the <b>thread::send</b> command. The result, if any, of the optional <b>script</b> is never returned to the caller. The result of <b>thread::create</b> is the ID of the thread. This is the opaque handle which identifies the newly created thread for all other package commands. The handle of the thread goes out of scope automatically when thread is marked for exit (see the <b>thread::release</b> command below). <p>If the optional <b>script</b> argument contains the <b>thread::wait</b> command the thread will enter into the event loop. If such command is not found in the <b>script</b> the thread will run the <b>script</b> to the end and exit. In that case, the handle may be safely ignored since it refers to a thread which does not exists any more at the time when the command returns.</p> <p>Using flag <b>-joinable</b> it is possible to create a joinable thread, i.e. one upon whose exit can be waited upon by using <b>thread::join</b> command. Note that failure to join a thread created with <b>-joinable</b> flag results in resource and memory leaks.</p> <p>Threads created by the <b>thread::create</b> cannot be destroyed forcefully. Consequently, there is no corresponding thread destroy command. A thread may only be released using the <b>thread::release</b> and if its internal reference count drops to zero, the thread is marked for exit. This kicks the thread out of the event loop servicing and the thread continues to execute commands passed in the <b>script</b> argument, following the <b>thread::wait</b> command. If this was the last command in the script, as usually the case, the thread will exit.</p> <p>It is possible to create a situation in which it may be impossible to terminate the thread, for example by putting some endless loop after the <b>thread::wait</b> or entering the event loop again by doing an vwait-type of command. In such cases, the thread may never exit. This is considered to be a bad practice and should be avoided if possible. This is best illustrated by the example below:</p> </dd>
</dl> <pre>    # You should never do ...
    set tid [thread::create {
        package require Http
        thread::wait
        vwait forever ; # &lt;-- this!
    }]
</pre> <dl> 
 
<dd>The thread created in the above example will never be able to exit. After it has been released with the last matching <b>thread::release</b> call, the thread will jump out of the <b>thread::wait</b> and continue to execute commands following. It will enter <b>vwait</b> command and wait endlessly for events. There is no way one can terminate such thread, so you wouldn't want to do this! <p>Each newly created has its internal reference counter set to 0 (zero), i.e. it is unreserved. This counter gets incremented by a call to <b>thread::preserve</b> and decremented by a call to <b>thread::release</b> command. These two commands implement simple but effective thread reservation system and offer predictable and controllable thread termination capabilities. It is however possible to create initially preserved threads by using flag <b>-preserved</b> of the <b>thread::create</b> command. Threads created with this flag have the initial value of the reference counter of 1 (one), and are thus initially marked reserved.</p> </dd>
</dl>
<dl> 
<dt><b>thread::preserve</b> ?id?</dt> 
<dd>This command increments the thread reference counter. Each call to this command increments the reference counter by one (1). Command returns the value of the reference counter after the increment. If called with the optional thread <b>id</b>, the command preserves the given thread. Otherwise the current thread is preserved. <p>With reference counting, one can implement controlled access to a shared Tcl thread. By incrementing the reference counter, the caller signalizes that he/she wishes to use the thread for a longer period of time. By decrementing the counter, caller signalizes that he/she has finished using the thread.</p> </dd> 
<dt><b>thread::release</b> ?-wait? ?id?</dt> 
<dd>This command decrements the thread reference counter. Each call to this command decrements the reference counter by one (1). If called with the optional thread <b>id</b>, the command releases the given thread. Otherwise, the current thread is released. Command returns the value of the reference counter after the decrement. When the reference counter reaches zero (0), the target thread is marked for termination. You should not reference the thread after the <b>thread::release</b> command returns zero or negative integer. The handle of the thread goes out of scope and should not be used any more. Any following reference to the same thread handle will result in Tcl error. <p>Optional flag <b>-wait</b> instructs the caller thread to wait for the target thread to exit, if the effect of the command would result in termination of the target thread, i.e. if the return result would be zero (0). Without the flag, the caller thread does not wait for the target thread to exit. Care must be taken when using the <b>-wait</b>, since this may block the caller thread indefinitely. This option has been implemented for some special uses of the extension and is deprecated for regular use. Regular users should create joinable threads by using the <b>-joinable</b> option of the <b>thread::create</b> command and the <b>thread::join</b> to wait for thread to exit.</p> </dd> 
<dt><b>thread::id</b></dt> 
<dd>This command returns the ID of the current thread.</dd> 
<dt><b>thread::errorproc</b> ?procname?</dt> 
<dd>This command sets a handler for errors that occur in scripts sent asynchronously, using the <b>-async</b> flag of the <b>thread::send</b> command, to other threads. If no handler is specified, the current handler is returned. The empty string resets the handler to default (unspecified) value. An uncaught error in a thread causes an error message to be sent to the standard error channel. This default reporting scheme can be changed by registering a procedure which is called to report the error. The <i>procname</i> is called in the interpreter that invoked the <b>thread::errorproc</b> command. The <i>procname</i> is called like this:</dd>
</dl> <pre>    myerrorproc thread_id errorInfo
</pre> <dl> 
<dt><b>thread::cancel</b> ?-unwind? <i>id</i> ?result?</dt> 
<dd>This command requires Tcl version 8.6 or higher. <p>Cancels the script being evaluated in the thread given by the <i>id</i> parameter. Without the <b>-unwind</b> switch the evaluation stack for the interpreter is unwound until an enclosing catch command is found or there are no further invocations of the interpreter left on the call stack. With the <b>-unwind</b> switch the evaluation stack for the interpreter is unwound without regard to any intervening catch command until there are no further invocations of the interpreter left on the call stack. If <i>result</i> is present, it will be used as the error message string; otherwise, a default error message string will be used.</p> </dd> 
<dt><b>thread::unwind</b></dt> 
<dd>Use of this command is deprecated in favour of more advanced thread reservation system implemented with <b>thread::preserve</b> and <b>thread::release</b> commands. Support for <b>thread::unwind</b> command will disappear in some future major release of the extension. <p>This command stops a prior <b>thread::wait</b> command. Execution of the script passed to newly created thread will continue from the <b>thread::wait</b> command. If <b>thread::wait</b> was the last command in the script, the thread will exit. The command returns empty result but may trigger Tcl error with the message &quot;target thread died&quot; in some situations.</p> </dd> 
<dt><b>thread::exit</b> ?status?</dt> 
<dd>Use of this command is deprecated in favour of more advanced thread reservation system implemented with <b>thread::preserve</b> and <b>thread::release</b> commands. Support for <b>thread::exit</b> command will disappear in some future major release of the extension. <p>This command forces a thread stuck in the <b>thread::wait</b> command to unconditionally exit. The thread's exit status defaults to 666 and can be specified using the optional <i>status</i> argument. The execution of <b>thread::exit</b> command is guaranteed to leave the program memory in the inconsistent state, produce memory leaks and otherwise affect other subsystem(s) of the Tcl application in an unpredictable manner. The command returns empty result but may trigger Tcl error with the message &quot;target thread died&quot; in some situations.</p> </dd> 
<dt><b>thread::names</b></dt> 
<dd>This command returns a list of thread IDs. These are only for threads that have been created via <b>thread::create</b> command. If your application creates other threads at the C level, they are not reported by this command.</dd> 
<dt><b>thread::exists</b> <i>id</i></dt> 
<dd>Returns true (1) if thread given by the <i>id</i> parameter exists, false (0) otherwise. This applies only for threads that have been created via <b>thread::create</b> command.</dd> 
<dt><b>thread::send</b> ?-async? ?-head? <i>id</i> <i>script</i> ?varname?</dt> 
<dd>This command passes a <i>script</i> to another thread and, optionally, waits for the result. If the <b>-async</b> flag is specified, the command does not wait for the result and it returns empty string. The target thread must enter it's event loop in order to receive scripts sent via this command. This is done by default for threads created without a startup script. Threads can enter the event loop explicitly by calling <b>thread::wait</b> or any other relevant Tcl/Tk command, like <b>update</b>, <b>vwait</b>, etc. <p>Optional <b>varname</b> specifies name of the variable to store the result of the <i>script</i>. Without the <b>-async</b> flag, the command returns the evaluation code, similarly to the standard Tcl <b>catch</b> command. If, however, the <b>-async</b> flag is specified, the command returns immediately and caller can later <b>vwait</b> on ?varname? to get the result of the passed <i>script</i></p> </dd>
</dl> <pre>    set t1 [thread::create]
    set t2 [thread::create]
    thread::send -async $t1 &quot;set a 1&quot; result
    thread::send -async $t2 &quot;set b 2&quot; result
    for {set i 0} {$i &lt; 2} {incr i} {
        vwait result
    }
</pre> <dl> 
 
<dd>In the above example, two threads were fed work and both of them were instructed to signalize the same variable &quot;result&quot; in the calling thread. The caller entered the event loop twice to get both results. Note, however, that the order of the received results may vary, depending on the current system load, type of work done, etc, etc. <p>Many threads can simultaneously send scripts to the target thread for execution. All of them are entered into the event queue of the target thread and executed on the FIFO basis, intermingled with optional other events pending in the event queue of the target thread. Using the optional ?-head? switch, scripts posted to the thread's event queue can be placed on the head, instead on the tail of the queue, thus being executed in the LIFO fashion.</p> </dd>
</dl>
<dl> 
<dt><b>thread::broadcast</b> <i>script</i></dt> 
<dd>This command passes a <i>script</i> to all threads created by the package for execution. It does not wait for response from any of the threads. <p>The sending thread (the one executing the thread::broadcast command) does not send the script to itself.</p> <p>Each receiving thread is directed to place evaluation of the send script at the head of its event queue, stepping in front of any other events awaiting processing.</p> </dd> 
<dt><b>thread::wait</b></dt> 
<dd>This enters the event loop so a thread can receive messages from the <b>thread::send</b> command. This command should only be used within the script passed to the <b>thread::create</b>. It should be the very last command in the script. If this is not the case, the exiting thread will continue executing the script lines past the <b>thread::wait</b> which is usually not what you want and/or expect.</dd>
</dl> <pre>    set t1 [thread::create {
        #
        # Do some initialization work here
        #
        thread::wait ; # Enter the event loop
    }]
</pre> <dl> 
<dt><b>thread::eval</b> ?-lock mutex? <i>arg</i> ?arg ...?</dt> 
<dd>This command concatenates passed arguments and evaluates the resulting script under the mutex protection. If no mutex is specified by using the ?-lock mutex? optional argument, the internal static mutex is used.</dd> 
<dt><b>thread::join</b> <i>id</i></dt> 
<dd>This command waits for the thread with ID <i>id</i> to exit and then returns it's exit code. Errors will be returned for threads which are not joinable or already waited upon by another thread. Upon the join the handle of the thread has gone out of scope and should not be used any more.</dd> 
<dt><b>thread::configure</b> <i>id</i> ?option? ?value? ?...?</dt> 
<dd>This command configures various low-level aspects of the thread with ID <i>id</i> in the similar way as the standard Tcl command <b>fconfigure</b> configures some Tcl channel options. Options currently supported are: <b>-eventmark</b> and <b>-unwindonerror</b>. <p>When <b>-eventmark</b> is provided with a value greater than 0 (zero), that value is the maximum number of asynchronously posted scripts that may be pending for the thread. <b>thread::send -async</b> blocks until the number of pending scripts in the event loop drops below the <b>-eventmark</b> value.</p> <p>When <b>-unwindonerror</b> is provided with a value of true, an error result in a script causes the thread to unwind, making it unavailable to evaluate additional scripts.</p> </dd> 
<dt><b>thread::transfer</b> <i>id</i> <i>channel</i></dt> 
<dd>This moves the specified <i>channel</i> from the current thread and interpreter to the main interpreter of the thread with the given <i>id</i>. After the move the current interpreter has no access to the channel any more, but the main interpreter of the target thread will be able to use it from now on. The command waits until the other thread has incorporated the channel. Because of this it is possible to deadlock the participating threads by commanding the other through a synchronous <b>thread::send</b> to transfer a channel to us. This easily extends into longer loops of threads waiting for each other. Other restrictions: the channel in question must not be shared among multiple interpreters running in the sending thread. This automatically excludes the special channels for standard input, output and error. <p>Due to the internal Tcl core implementation and the restriction on transferring shared channels, one has to take extra measures when transferring socket channels created by accepting the connection out of the <b>socket</b> commands callback procedures:</p> </dd>
</dl> <pre>    socket -server _Accept 2200
    proc _Accept {s ipaddr port} {
        after idle [list Accept $s $ipaddr $port]
    }
    proc Accept {s ipaddr port} {
        set tid [thread::create]
        thread::transfer $tid $s
    }
</pre> <dl> 
<dt><b>thread::detach</b> <i>channel</i></dt> 
<dd>This detaches the specified <i>channel</i> from the current thread and interpreter. After that, the current interpreter has no access to the channel any more. The channel is in the parked state until some other (or the same) thread attaches the channel again with <b>thread::attach</b>. Restrictions: same as for transferring shared channels with the <b>thread::transfer</b> command.</dd> 
<dt><b>thread::attach</b> <i>channel</i></dt> 
<dd>This attaches the previously detached <i>channel</i> in the current thread/interpreter. For already existing channels, the command does nothing, i.e. it is not an error to attach the same channel more than once. The first operation will actually perform the operation, while all subsequent operation will just do nothing. Command throws error if the <i>channel</i> cannot be found in the list of detached channels and/or in the current interpreter.</dd> 
<dt><b>thread::mutex</b></dt> 
<dd>Mutexes are most common thread synchronization primitives. They are used to synchronize access from two or more threads to one or more shared resources. This command provides script-level access to exclusive and/or recursive mutexes. Exclusive mutexes can be locked only once by one thread, while recursive mutexes can be locked many times by the same thread. For recursive mutexes, number of lock and unlock operations must match, otherwise, the mutex will never be released, which would lead to various deadlock situations. <p>Care has to be taken when using mutexes in an multithreading program. Improper use of mutexes may lead to various deadlock situations, especially when using exclusive mutexes.</p> <p>The <b>thread::mutex</b> command supports following subcommands and options:</p> </dd>
</dl> <dl> 
<dt><b>thread::mutex</b> <b>create</b> ?-recursive?</dt> 
<dd>Creates the mutex and returns it's opaque handle. This handle should be used for any future reference to the newly created mutex. If no optional ?-recursive? argument was specified, the command creates the exclusive mutex. With the ?-recursive? argument, the command creates a recursive mutex.</dd> 
<dt><b>thread::mutex</b> <b>destroy</b> <i>mutex</i></dt> 
<dd>Destroys the <i>mutex</i>. Mutex should be in unlocked state before the destroy attempt. If the mutex is locked, the command will throw Tcl error.</dd> 
<dt><b>thread::mutex</b> <b>lock</b> <i>mutex</i></dt> 
<dd>Locks the <i>mutex</i>. Locking the exclusive mutex may throw Tcl error if on attempt to lock the same mutex twice from the same thread. If your program logic forces you to lock the same mutex twice or more from the same thread (this may happen in recursive procedure invocations) you should consider using the recursive mutexes.</dd> 
<dt><b>thread::mutex</b> <b>unlock</b> <i>mutex</i></dt> 
<dd>Unlocks the <i>mutex</i> so some other thread may lock it again. Attempt to unlock the already unlocked mutex will throw Tcl error.</dd>
</dl> 
<dl> 
<dt><b>thread::rwmutex</b></dt> 
<dd>This command creates many-readers/single-writer mutexes. Reader/writer mutexes allow you to serialize access to a shared resource more optimally. In situations where a shared resource gets mostly read and seldom modified, you might gain some performance by using reader/writer mutexes instead of exclusive or recursive mutexes. <p>For reading the resource, thread should obtain a read lock on the resource. Read lock is non-exclusive, meaning that more than one thread can obtain a read lock to the same resource, without waiting on other readers. For changing the resource, however, a thread must obtain a exclusive write lock. This lock effectively blocks all threads from gaining the read-lock while the resource is been modified by the writer thread. Only after the write lock has been released, the resource may be read-locked again.</p> <p>The <b>thread::rwmutex</b> command supports following subcommands and options:</p> </dd>
</dl> <dl> 
<dt><b>thread::rwmutex</b> <b>create</b></dt> 
<dd>Creates the reader/writer mutex and returns it's opaque handle. This handle should be used for any future reference to the newly created mutex.</dd> 
<dt><b>thread::rwmutex</b> <b>destroy</b> <i>mutex</i></dt> 
<dd>Destroys the reader/writer <i>mutex</i>. If the mutex is already locked, attempt to destroy it will throw Tcl error.</dd> 
<dt><b>thread::rwmutex</b> <b>rlock</b> <i>mutex</i></dt> 
<dd>Locks the <i>mutex</i> for reading. More than one thread may read-lock the same <i>mutex</i> at the same time.</dd> 
<dt><b>thread::rwmutex</b> <b>wlock</b> <i>mutex</i></dt> 
<dd>Locks the <i>mutex</i> for writing. Only one thread may write-lock the same <i>mutex</i> at the same time. Attempt to write-lock same <i>mutex</i> twice from the same thread will throw Tcl error.</dd> 
<dt><b>thread::rwmutex</b> <b>unlock</b> <i>mutex</i></dt> 
<dd>Unlocks the <i>mutex</i> so some other thread may lock it again. Attempt to unlock already unlocked <i>mutex</i> will throw Tcl error.</dd>
</dl> 
<dl> 
<dt><b>thread::cond</b></dt> 
<dd>This command provides script-level access to condition variables. A condition variable creates a safe environment for the program to test some condition, sleep on it when false and be awakened when it might have become true. A condition variable is always used in the conjunction with an exclusive mutex. If you attempt to use other type of mutex in conjunction with the condition variable, a Tcl error will be thrown. <p>The command supports following subcommands and options:</p> </dd>
</dl> <dl> 
<dt><b>thread::cond</b> <b>create</b></dt> 
<dd>Creates the condition variable and returns it's opaque handle. This handle should be used for any future reference to newly created condition variable.</dd> 
<dt><b>thread::cond</b> <b>destroy</b> <i>cond</i></dt> 
<dd>Destroys condition variable <i>cond</i>. Extreme care has to be taken that nobody is using (i.e. waiting on) the condition variable, otherwise unexpected errors may happen.</dd> 
<dt><b>thread::cond</b> <b>notify</b> <i>cond</i></dt> 
<dd>Wakes up all threads waiting on the condition variable <i>cond</i>.</dd> 
<dt><b>thread::cond</b> <b>wait</b> <i>cond</i> <i>mutex</i> ?ms?</dt> 
<dd>This command is used to suspend program execution until the condition variable <i>cond</i> has been signalled or the optional timer has expired. The exclusive <i>mutex</i> must be locked by the calling thread on entrance to this command. If the mutex is not locked, Tcl error is thrown. While waiting on the <i>cond</i>, the command releases <i>mutex</i>. Before returning to the calling thread, the command re-acquires the <i>mutex</i> again. Unlocking the <i>mutex</i> and waiting on the condition variable <i>cond</i> is done atomically. <p>The <b>ms</b> command option, if given, must be an integer specifying time interval in milliseconds the command waits to be signalled. Otherwise the command waits on condition notify forever.</p> <p>In multithreading programs, there are many situations where a thread has to wait for some event to happen until it is allowed to proceed. This is usually accomplished by repeatedly testing a condition under the mutex protection and waiting on the condition variable until the condition evaluates to true:</p> </dd>
</dl> <pre>    set mutex [thread::mutex create]
    set cond  [thread::cond  create]
    thread::mutex lock $mutex
    while {&lt;some_condition_is_true&gt;} {
        thread::cond wait $cond $mutex
    }
    # Do some work under mutex protection
    thread::mutex unlock $mutex
</pre> <dl> 
 
<dd>Repeated testing of the condition is needed since the condition variable may get signalled without the condition being actually changed (spurious thread wake-ups, for example).</dd>
</dl> <h2>DISCUSSION</h2>
<p>The fundamental threading model in Tcl is that there can be one or more Tcl interpreters per thread, but each Tcl interpreter should only be used by a single thread which created it. A &quot;shared memory&quot; abstraction is awkward to provide in Tcl because Tcl makes assumptions about variable and data ownership. Therefore this extension supports a simple form of threading where the main thread can manage several background, or &quot;worker&quot; threads. For example, an event-driven server can pass requests to worker threads, and then await responses from worker threads or new client requests. Everything goes through the common Tcl event loop, so message passing between threads works naturally with event-driven I/O, <b>vwait</b> on variables, and so forth. For the transfer of bulk information it is possible to move channels between the threads.</p>
<p>For advanced multithreading scripts, script-level access to two basic synchronization primitives, mutex and condition variables, is also supported.</p> <h2>SEE ALSO</h2>
<p><i>http://www.tcl.tk/doc/howto/thread_model.html</i>, tpool, tsv, ttrace</p> <h2>KEYWORDS</h2>
<p>events, message passing, mutex, synchronization, thread</p>
