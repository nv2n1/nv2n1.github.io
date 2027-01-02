---
title: "dirDestroyLock(3)"
name: "dirdestroylock"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dirdestroylock/"
description: "locks – libbash library that implements locking (directory based)."
---

<p><code>locks</code> – libbash library that implements locking (directory based).</p>
<p><b>This library is not throughoutly tested - use with caution!</b></p> <h2>SYNOPSIS</h2>
<dl> 
<dt><code>dirInitLock</code></dt> 
<dd>⟨object⟩ [⟨spin⟩]</dd> 
<dt><code>dirTryLock</code></dt> 
<dd>⟨object⟩</dd> 
<dt><code>dirLock</code></dt> 
<dd>⟨object⟩</dd> 
<dt><code>dirUnlock</code></dt> 
<dd>⟨object⟩</dd> 
<dt><code>dirDestroyLock</code></dt> 
<dd>⟨object⟩</dd>
</dl><h2>DESCRIPTION</h2> <h3>General</h3>
<p><code>locks</code> is a collection of functions that implement locking (mutex like) in bash scripting language. The whole idea is based on the fact that directory creation/removal is an atomic process. The creation of this library was inspired by studying CVS locks management.</p>
<p>Same lock object can by used by several processes to serialize access to some shared resource. (Well, yeah, this what locks were invented for...) To actually do this, processes just need to access lock object by the same name.</p> <h3>Functions list:</h3> <dl> 
<dt><b>dirInitLock</b></dt> 
<dd>Initialize a lock object for your proccess</dd> 
<dt><b>dirTryLock</b></dt> 
<dd>Try to lock the lock object - give up if its already locked</dd> 
<dt><b>dirLock</b></dt> 
<dd>Lock the lock object - will block until object is unlocked</dd> 
<dt><b>dirUnlock</b></dt> 
<dd>Unlock the lock object</dd> 
<dt><b>dirDestroyLock</b></dt> 
<dd>Destroy the lock object - free resources</dd>
</dl> <p>Detailed interface description follows.</p> <h2>FUNCTIONS DESCRIPTIONS</h2> <h3><code>dirInitLock</code> ⟨<var>object</var>⟩ [⟨<var>spin</var>⟩]</h3>
<p>Initialize a lock object for your process. Only after a lock is initialized, your proccess will be able to use it. <b>Notice:</b> This action does not lock the object.</p>
<p>The lock can be set on two types of objects. The first is an existing directory. In this case, Aq dir must be a path (relative or full). The path must contain a ‘<code>/</code>’. The second is an abstract object used as a lock. In this case, the name of the lock will not contain any ‘<code>/</code>’. This can be used to create locks without creating real directories for them. <b>Notice:</b> Do not call your lock object ‘<code>.lock</code>’.</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>object</var>⟩</dt> 
<dd>The name of the lock object (either existing directory or abstract name)</dd> 
<dt>⟨<var>spin</var>⟩</dt> 
<dd>The time (in seconds) that the funtion <i>dirLock</i> will wait between two runs of <i>dirTryLock</i>. This parameter is optional, and its value generally should be less then 1. If ommited, a default value (0.01) is set.</dd>
</dl> <p>Return Value:</p>
<p>One of the following:</p><dl> 
<dt><b>0</b></dt> 
<dd>The action finished successfully.</dd> 
<dt><b>1</b></dt> 
<dd>The action failed. You do not have permissions to preform it.</dd> 
<dt><b>3</b></dt> 
<dd>The directory path could not be resolved. Possibly parameter does contain ‘<code>/</code>’, but refers to directory that does not exist.</dd>
</dl> <h3><code>dirTryLock</code> ⟨<var>object</var>⟩</h3>
<p>Try to lock the lock object. The function always returns immediately.</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>object</var>⟩</dt> 
<dd>The object that the lock is set on.</dd>
</dl> <p>Return Value:</p>
<p>One of the following:</p><dl> 
<dt><b>0</b></dt> 
<dd>The action finished successfully.</dd> 
<dt><b>1</b></dt> 
<dd>The action failed. The object is already locked.</dd> 
<dt><b>2</b></dt> 
<dd>The action failed. Your proccess did not initialize a lock for the object.</dd> 
<dt><b>3</b></dt> 
<dd>The directory path could not be resolved.</dd>
</dl> <h3><code>dirLock</code> ⟨<var>object</var>⟩</h3>
<p>Lock given lock object. If the object is already locked - the function will block untill the object is unlocked. After each try (dirTryLock) the function will sleep for spin seconds (spin is defined using <i>dirInitLock</i> ).</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>object</var>⟩</dt> 
<dd>The directory that the lock is set on.</dd>
</dl> <p>Return Value:</p>
<p>One of the following:</p><dl> 
<dt><b>0</b></dt> 
<dd>The action finished successfully.</dd> 
<dt><b>2</b></dt> 
<dd>The action failed. Your proccess did not initialize a lock for the directory.</dd> 
<dt><b>3</b></dt> 
<dd>The directory path could not be resolved.</dd>
</dl> <h3><code>dirUnlock</code> ⟨<var>dir</var>⟩</h3>
<p>Unlock the lock object.</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>object</var>⟩</dt> 
<dd>The object that the lock is set on.</dd>
</dl> <p>Return Value:</p>
<p>One of the following:</p><dl> 
<dt><b>0</b></dt> 
<dd>The action finished successfully.</dd> 
<dt><b>2</b></dt> 
<dd>The action failed. Your proccess did not initialize the lock.</dd> 
<dt><b>3</b></dt> 
<dd>The directory path could not be resolved.</dd>
</dl> <h3><code>dirDestroyLock</code> ⟨<var>object</var>⟩</h3>
<p>Destroys the lock object. After this action the proccess will no longer be able to use the lock object. To use the object after this action is done, one must initialize the lock, using <i>dirInitLock</i>.</p>
<p>Parameters:</p> <dl> 
<dt>⟨<var>object</var>⟩</dt> 
<dd>The directory that the lock is set on.</dd>
</dl> <p>Return Value:</p>
<p>One of the following:</p><dl> 
<dt><b>0</b></dt> 
<dd>The action finished successfully.</dd> 
<dt><b>1</b></dt> 
<dd>The action failed. The directory is locked by your own proccess. Unlock it first.</dd> 
<dt><b>2</b></dt> 
<dd>The action failed. Your proccess did not initialize the lock.</dd> 
<dt><b>3</b></dt> 
<dd>The directory path could not be resolved.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Creating an abstract lock named mylock, with 0.1 second spintime:</p>
<p>$ dirInitLock mylock 0.1 # $?=0</p><p>Locking it:</p><p>$ dirLock mylock # $?=0</p><p>Trying once to lock it again:</p><p>$ dirTryLock mylock # $?=1</p><p>Trying to lock it again:</p><p>$ dirLock mylock # Will wait forever</p><p>Unlocking:</p><p>$ dirUnlock mylock # $?=0</p><p>Destroying the lock:</p><p>$ dirDestroyLock mylock # $?=0</p><p>Trying to lock again:</p><p>$ dirLock mylock # $?=2</p><p>Creating a lock on the directory ./mydir, with default spin time:</p><p>$ dirInitLock ./mydir # $?=0</p> <h2>AUTHORS</h2>
<p>Hai Zaar ⟨haizaar@haizaar.com⟩ <br/> Gil Ran ⟨gil@ran4.net⟩</p> <h2>SEE ALSO</h2>
<p>ldbash(1), libbash(1)</p>
