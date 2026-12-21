---
title: "user-keyring(7)"
name: "user-keyring"
section: "7"
letter: "u"
url: "/docs/linux/man/7-user-keyring/"
description: "user-keyring – per-user keyring"
---

<p>user-keyring – per-user keyring</p> <h2>DESCRIPTION</h2>
<p>The user keyring is a keyring used to anchor keys on behalf of a user. Each UID the kernel deals with has its own user keyring that is shared by all processes with that UID. The user keyring has a name (description) of the form <i>_uid.&lt;UID&gt;</i> where <i>&lt;UID&gt;</i> is the user ID of the corresponding user.</p>
<p>The user keyring is associated with the record that the kernel maintains for the UID. It comes into existence upon the first attempt to access either the user keyring, the <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7), or the <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7). The keyring remains pinned in existence so long as there are processes running with that real UID or files opened by those processes remain open. (The keyring can also be pinned indefinitely by linking it into another keyring.)</p>
<p>Typically, the user keyring is created by <b><a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a></b>(8) when a user logs in.</p>
<p>The user keyring is not searched by default by <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2). When <b><a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a></b>(8) creates a session keyring, it adds to it a link to the user keyring so that the user keyring will be searched when the session keyring is.</p>
<p>A special serial number value, <b>KEY_SPEC_USER_KEYRING</b>, is defined that can be used in lieu of the actual serial number of the calling process's user keyring.</p>
<p>From the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) utility, '<b>@u</b>' can be used instead of a numeric key ID in much the same way.</p>
<p>User keyrings are independent of <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), and <b>_exit</b>(3) excepting that the keyring is destroyed when the UID record is destroyed when the last process pinning it exits.</p>
<p>If it is necessary for a key associated with a user to exist beyond the UID record being garbage collected—for example, for use by a <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) script—then the <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7) should be used instead.</p>
<p>If a user keyring does not exist when it is accessed, it will be created.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7), <b><a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a></b>(8)</p>
