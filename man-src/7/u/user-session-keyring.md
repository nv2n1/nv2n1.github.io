---
title: "user-session-keyring(7)"
name: "user-session-keyring"
section: "7"
letter: "u"
url: "/docs/linux/man/7-user-session-keyring/"
description: "user-session-keyring – per-user default session keyring"
---

<p>user-session-keyring – per-user default session keyring</p> <h2>DESCRIPTION</h2>
<p>The user session keyring is a keyring used to anchor keys on behalf of a user. Each UID the kernel deals with has its own user session keyring that is shared by all processes with that UID. The user session keyring has a name (description) of the form <i>_uid_ses.&lt;UID&gt;</i> where <i>&lt;UID&gt;</i> is the user ID of the corresponding user.</p>
<p>The user session keyring is associated with the record that the kernel maintains for the UID. It comes into existence upon the first attempt to access either the user session keyring, the <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7), or the <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7). The keyring remains pinned in existence so long as there are processes running with that real UID or files opened by those processes remain open. (The keyring can also be pinned indefinitely by linking it into another keyring.)</p>
<p>The user session keyring is created on demand when a thread requests it or when a thread asks for its <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7) and that keyring doesn't exist. In the latter case, a user session keyring will be created and, if the session keyring wasn't to be created, the user session keyring will be set as the process's actual session keyring.</p>
<p>The user session keyring is searched by <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) if the actual session keyring does not exist and is ignored otherwise.</p>
<p>A special serial number value, <b>KEY_SPEC_USER_SESSION_KEYRING</b>, is defined that can be used in lieu of the actual serial number of the calling process's user session keyring.</p>
<p>From the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) utility, '<b>@us</b>' can be used instead of a numeric key ID in much the same way.</p>
<p>User session keyrings are independent of <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), and <b>_exit</b>(3) excepting that the keyring is destroyed when the UID record is destroyed when the last process pinning it exits.</p>
<p>If a user session keyring does not exist when it is accessed, it will be created.</p>
<p>Rather than relying on the user session keyring, it is strongly recommended—especially if the process is running as root—that a <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7) be set explicitly, for example by <b><a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a></b>(8).</p> <h2>NOTES</h2>
<p>The user session keyring was added to support situations where a process doesn't have a session keyring, perhaps because it was created via a pathway that didn't involve PAM (e.g., perhaps it was a daemon started by <b>inetd</b>(8)). In such a scenario, the user session keyring acts as a substitute for the <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7)</p>
