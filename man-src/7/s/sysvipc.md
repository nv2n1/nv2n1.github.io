---
title: "sysvipc(7)"
name: "sysvipc"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sysvipc/"
description: "sysvipc – System V interprocess communication mechanisms"
---

<p>sysvipc – System V interprocess communication mechanisms</p> <h2>DESCRIPTION</h2>
<p>System V IPC is the name given to three interprocess communication mechanisms that are widely available on UNIX systems: message queues, semaphore, and shared memory.</p> <h3>Message queues</h3>
<p>System V message queues allow data to be exchanged in units called messages. Each message can have an associated priority. POSIX message queues provide an alternative API for achieving the same result; see <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7).</p>
<p>The System V message queue API consists of the following system calls:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2)</dt> 
<dd>Create a new message queue or obtain the ID of an existing message queue. This call returns an identifier that is used in the remaining APIs.</dd> 
<dt><b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2)</dt> 
<dd>Add a message to a queue.</dd> 
<dt><b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2)</dt> 
<dd>Remove a message from a queue.</dd> 
<dt><b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2)</dt> 
<dd>Perform various control operations on a queue, including deletion.</dd>
</dl> <h3>Semaphore sets</h3>
<p>System V semaphores allow processes to synchronize their actions. System V semaphores are allocated in groups called sets; each semaphore in a set is a counting semaphore. POSIX semaphores provide an alternative API for achieving the same result; see <b><a href="/docs/linux/man/7-sem_overview/">sem_overview</a></b>(7).</p>
<p>The System V semaphore API consists of the following system calls:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-semget/">semget</a></b>(2)</dt> 
<dd>Create a new set or obtain the ID of an existing set. This call returns an identifier that is used in the remaining APIs.</dd> 
<dt><b><a href="/docs/linux/man/2-semop/">semop</a></b>(2)</dt> 
<dd>Perform operations on the semaphores in a set.</dd> 
<dt><b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2)</dt> 
<dd>Perform various control operations on a set, including deletion.</dd>
</dl> <h3>Shared memory segments</h3>
<p>System V shared memory allows processes to share a region a memory (a &quot;segment&quot;). POSIX shared memory is an alternative API for achieving the same result; see <b><a href="/docs/linux/man/7-shm_overview/">shm_overview</a></b>(7).</p>
<p>The System V shared memory API consists of the following system calls:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2)</dt> 
<dd>Create a new segment or obtain the ID of an existing segment. This call returns an identifier that is used in the remaining APIs.</dd> 
<dt><b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2)</dt> 
<dd>Attach an existing shared memory object into the calling process's address space.</dd> 
<dt><b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2)</dt> 
<dd>Detach a segment from the calling process's address space.</dd> 
<dt><b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2)</dt> 
<dd>Perform various control operations on a segment, including deletion.</dd>
</dl> <h3>IPC namespaces</h3>
<p>For a discussion of the interaction of System V IPC objects and IPC namespaces, see <b><a href="/docs/linux/man/7-ipc_namespaces/">ipc_namespaces</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipcmk/">ipcmk</a></b>(1), <b><a href="/docs/linux/man/1-ipcrm/">ipcrm</a></b>(1), <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1), <b><a href="/docs/linux/man/1-lsipc/">lsipc</a></b>(1), <b><a href="/docs/linux/man/2-ipc/">ipc</a></b>(2), <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2), <b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2), <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3), <b><a href="/docs/linux/man/7-ipc_namespaces/">ipc_namespaces</a></b>(7)</p>
