---
title: "checkpassword.login(8)"
name: "checkpassword-login"
section: "8"
letter: "c"
url: "/docs/linux/man/8-checkpassword-login/"
description: "checkpassword – check a password"
---

<p>checkpassword – check a password</p> <h2>SYNOPSIS</h2>
<pre><code>checkpassword prog</code></pre><h2>DESCRIPTION</h2>
<p><b>checkpassword</b> reads descriptor 3 through end of file and then closes descriptor 3. There must be at most 512 bytes of data before end of file.</p>
<p>The information supplied on descriptor 3 is a login name terminated by \0, a password terminated by \0, a timestamp terminated by \0, and possibly more data. There are no other restrictions on the form of the login name, password, and timestamp.</p>
<p>If the password is unacceptable, <b>checkpassword</b> exits 1. If <b>checkpassword</b> is misused, it may instead exit 2. If there is a temporary problem checking the password, <b>checkpassword</b> exits 111.</p>
<p>If the password is acceptable, <b>checkpassword</b> runs <i>prog</i>. <i>prog</i> consists of one or more arguments.</p> <h2>COMPATIBLE TOOLS</h2>
<p>There are other tools that offer the same interface as <b>checkpassword</b>. Applications that use <b>checkpassword</b> are encouraged to take the <b>checkpassword</b> name as an argument, so that they can be used with different tools.</p>
<p>Note that these tools do not follow the <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3) interface. Optional features are controlled through (1) the tool name and (2) environment variables.</p> <h2>THE PASSWORD DATABASE</h2>
<p><b>checkpassword</b> checks the login name and password against <i>/etc/passwd</i>, using the operating system's <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) and <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) functions, supplemented by <b>getspnam</b>. It rejects accounts with empty passwords. It ignores the timestamp.</p>
<p>Other <b>checkpassword</b>-compatible tools have different interpretations of login names, passwords, and timestamps. Both the login name and the password should be treated as secrets by the application calling <b>checkpassword</b>; the only distinction is for administrative convenience. The timestamp should include any other information that the password is based on; for example, the challenge in a challenge-response system such as APOP.</p>
<p><b>WARNING:</b> <b>getpwnam</b> is inherently unreliable. It fails to distinguish between temporary errors and nonexistent users. Future versions of <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) should return ETXTBSY to indicate temporary errors and ESRCH to indicate nonexistent users.</p> <h2>PROCESS-STATE CHANGES</h2>
<p>Before invoking <i>prog</i>, <b>checkpassword</b> sets up <b>$USER</b>, <b>$HOME</b>, <b>$SHELL</b>, its supplementary groups, its gid, its uid, and its working directory.</p>
<p>Other <b>checkpassword</b>-compatible tools may make different changes to the process state. It is crucial for these effects to be documented; different applications have different requirements.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3), <a href="/docs/linux/man/3-crypt/">crypt</a>(3)</p>
