---
title: "process-keyring(7)"
name: "process-keyring"
section: "7"
letter: "p"
url: "/docs/linux/man/7-process-keyring/"
description: "process-keyring – per-process shared keyring"
---

<p>process-keyring – per-process shared keyring</p> <h2>DESCRIPTION</h2>
<p>The process keyring is a keyring used to anchor keys on behalf of a process. It is created only when a process requests it. The process keyring has the name (description) <i>_pid</i>.</p>
<p>A special serial number value, <b>KEY_SPEC_PROCESS_KEYRING</b>, is defined that can be used in lieu of the actual serial number of the calling process's process keyring.</p>
<p>From the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) utility, '<b>@p</b>' can be used instead of a numeric key ID in much the same way, but since <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) is a program run after forking, this is of no utility.</p>
<p>A thread created using the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_THREAD</b> flag has the same process keyring as the caller of <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2). When a new process is created using <b>fork</b>() it initially has no process keyring. A process's process keyring is cleared on <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). The process keyring is destroyed when the last thread that refers to it terminates.</p>
<p>If a process doesn't have a process keyring when it is accessed, then the process keyring will be created if the keyring is to be modified; otherwise, the error <b>ENOKEY</b> results.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)</p>
