---

title: "ipcrm(1)"
name: "ipcrm"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipcrm/"
description: "ipcrm – remove certain IPC resources"
---

<p>ipcrm – remove certain IPC resources</p> <h2>SYNOPSIS</h2>
<p>ipcrm [options]</p><p>ipcrm [shm|msg|sem] ID ...</p><h2>DESCRIPTION</h2>
<p><b>ipcrm</b> removes POSIX and System V inter-process communication (IPC) objects and associated data structures from the system. In order to delete such objects, you must be superuser, or the creator or owner of the object.</p>
<p>POSIX and System V IPC objects are of three types: shared memory, message queues, and semaphores. Deletion of a message queue or semaphore object is immediate (regardless of whether any process still holds an IPC identifier for the object). A shared memory object is only removed after all currently attached processes have detached (<b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2)) the object from their virtual address space.</p>
<p>Two syntax styles are supported. The old Linux historical syntax specifies a three-letter keyword indicating which class of object is to be deleted, followed by one or more IPC identifiers for objects of this type.</p>
<p>The SUS-compliant syntax allows the specification of zero or more objects of all three types in a single command line, with objects specified either by key or by identifier (see below). Both keys and identifiers may be specified in decimal, hexadecimal (specified with an initial '0x' or '0X'), or octal (specified with an initial '0').</p>
<p>The details of the removes are described in <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), <b><a href="/docs/linux/man/3-shm_unlink/">shm_unlink</a></b>(3), <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), and <b><a href="/docs/linux/man/3-sem_unlink/">sem_unlink</a></b>(3). The identifiers and keys can be found by using <b><a href="/docs/linux/man/1-lsipc/">lsipc</a></b>(1) or <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1).</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b> [<b>shm</b>] [<b>pshm</b>] [<b>msg</b>] [<b>pmsg</b>] [<b>sem</b>] [<b>psem</b>]</p>
<p>Remove all resources. When an option argument is provided, the removal is performed only for the specified resource types.</p><p><i>Warning!</i> Do not use <b>-a</b> if you are unsure how the software using the resources might react to missing objects. Some programs create these resources at startup and may not have any code to deal with an unexpected disappearance.</p> <p><b>-M</b>, <b>--shmem-key</b> <i>shmkey</i></p>
<p>Remove the shared memory segment created with <i>shmkey</i> after the last detach is performed.</p>
<p><b>-m</b>, <b>--shmem-id</b> <i>shmid</i></p>
<p>Remove the shared memory segment identified by <i>shmid</i> after the last detach is performed.</p>
<p><b>--posix-shmem</b> <i>name</i></p>
<p>Remove the POSIX shared memory segment created with <i>name</i>.</p>
<p><b>-Q</b>, <b>--queue-key</b> <i>msgkey</i></p>
<p>Remove the message queue created with <i>msgkey</i>.</p>
<p><b>-q</b>, <b>--queue-id</b> <i>msgid</i></p>
<p>Remove the message queue identified by <i>msgid</i>.</p>
<p><b>--posix-mqueue</b> <i>name</i></p>
<p>Remove the POSIX message queue created with <i>name</i>.</p>
<p><b>-S</b>, <b>--semaphore-key</b> <i>semkey</i></p>
<p>Remove the semaphore created with <i>semkey</i>.</p>
<p><b>-s</b>, <b>--semaphore-id</b> <i>semid</i></p>
<p>Remove the semaphore identified by <i>semid</i>.</p>
<p><b>--posix-semaphore</b> <i>name</i></p>
<p>Remove the POSIX named semaphore created with <i>name</i>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable verbose messaging.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>NOTES</h2>
<p>In its first Linux implementation, <b>ipcrm</b> used the deprecated syntax shown in the second line of the <b>SYNOPSIS</b>. Functionality present in other *nix implementations of <b>ipcrm</b> has since been added, namely the ability to delete resources by key (not just identifier), and to respect the same command-line syntax. For backward compatibility the previous syntax is still supported.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipcmk/">ipcmk</a></b>(1), <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1), <b><a href="/docs/linux/man/1-lsipc/">lsipc</a></b>(1), <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-semctl/">semctl</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/3-sem_unlink/">sem_unlink</a></b>(3), <b><a href="/docs/linux/man/2-shmctl/">shmctl</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2), <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2), <b><a href="/docs/linux/man/3-shm_unlink/">shm_unlink</a></b>(3), <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>ipcrm</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
