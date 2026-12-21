---
title: "thread-keyring(7)"
name: "thread-keyring"
section: "7"
letter: "t"
url: "/docs/linux/man/7-thread-keyring/"
description: "thread-keyring – per-thread keyring"
---

<p>thread-keyring – per-thread keyring</p> <h2>DESCRIPTION</h2>
<p>The thread keyring is a keyring used to anchor keys on behalf of a process. It is created only when a thread requests it. The thread keyring has the name (description) <i>_tid</i>.</p>
<p>A special serial number value, <b>KEY_SPEC_THREAD_KEYRING</b>, is defined that can be used in lieu of the actual serial number of the calling thread's thread keyring.</p>
<p>From the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) utility, '<b>@t</b>' can be used instead of a numeric key ID in much the same way, but as <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) is a program run after forking, this is of no utility.</p>
<p>Thread keyrings are not inherited across <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) and <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and are cleared by <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). A thread keyring is destroyed when the thread that refers to it terminates.</p>
<p>Initially, a thread does not have a thread keyring. If a thread doesn't have a thread keyring when it is accessed, then it will be created if it is to be modified; otherwise the operation fails with the error <b>ENOKEY</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)</p>
