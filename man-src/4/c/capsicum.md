---
title: "capsicum(4)"
name: "capsicum"
section: "4"
letter: "c"
url: "/docs/linux/man/4-capsicum/"
description: "Capsicum – lightweight OS capability and sandbox framework"
---

<p><code>Capsicum</code> – lightweight OS capability and sandbox framework</p> <h2>SYNOPSIS</h2>
<pre><code>options CAPABILITY_MODE
options CAPABILITIES</code></pre><h2>DESCRIPTION</h2>
<p><code>Capsicum</code> is a lightweight OS capability and sandbox framework implementing a hybrid capability system model. <code>Capsicum</code> can be used for application and library compartmentalisation, the decomposition of larger bodies of software into isolated (sandboxed) components in order to implement security policies and limit the impact of software vulnerabilities.</p>
<p><code>Capsicum</code> provides two core kernel primitives:</p>
<dl> 
<dt>capability mode</dt> 
<dd>A process mode, entered by invoking <a href="/docs/linux/man/2-cap_enter/">cap_enter</a>(2), in which access to global OS namespaces (such as the file system and PID namespaces) is restricted; only explicitly delegated rights, referenced by memory mappings or file descriptors, may be used. Once set, the flag is inherited by future children processes, and may not be cleared.</dd> 
<dt>capabilities</dt> 
<dd>Limit operations that can be called on file descriptors. For example, a file descriptor returned by <a href="/docs/linux/man/2-open/">open</a>(2) may be refined using <a href="/docs/linux/man/2-cap_rights_limit/">cap_rights_limit</a>(2) so that only <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) can be called, but not <a href="/docs/linux/man/2-fchmod/">fchmod</a>(2). The complete list of the capability rights can be found in the rights(4) manual page.</dd>
</dl>
<p>In some cases, <code>Capsicum</code> requires use of alternatives to traditional POSIX APIs in order to name objects using capabilities rather than global namespaces:</p>
<dl> 
<dt>process descriptors</dt> 
<dd>File descriptors representing processes, allowing parent processes to manage child processes without requiring access to the PID namespace; described in greater detail in procdesc(4).</dd> 
<dt>anonymous shared memory</dt> 
<dd>An extension to the POSIX shared memory API to support anonymous swap objects associated with file descriptors; described in greater detail in <a href="/docs/linux/man/2-shm_open/">shm_open</a>(2).</dd>
</dl>
<p>In some cases, <code>Capsicum</code> limits the valid values of some parameters to traditional APIs in order to restrict access to global namespaces:</p>
<dl> 
<dt>process IDs</dt> 
<dd>Processes can only act upon their own process ID with syscalls such as <a href="/docs/linux/man/2-cpuset_setaffinity/">cpuset_setaffinity</a>(2).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-cap_enter/">cap_enter</a>(2), <a href="/docs/linux/man/2-cap_fcntls_limit/">cap_fcntls_limit</a>(2), <a href="/docs/linux/man/2-cap_getmode/">cap_getmode</a>(2), <a href="/docs/linux/man/2-cap_ioctls_limit/">cap_ioctls_limit</a>(2), <a href="/docs/linux/man/2-cap_rights_limit/">cap_rights_limit</a>(2), <a href="/docs/linux/man/2-fchmod/">fchmod</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-pdfork/">pdfork</a>(2), <a href="/docs/linux/man/2-pdgetpid/">pdgetpid</a>(2), <a href="/docs/linux/man/2-pdkill/">pdkill</a>(2), pdwait4(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-shm_open/">shm_open</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), cap_rights_get(3), libcasper(3), procdesc(4)</p> <h2>HISTORY</h2>
<p><code>Capsicum</code> first appeared in FreeBSD 9.0, and was developed at the University of Cambridge.</p> <h2>AUTHORS</h2>
<p><code>Capsicum</code> was developed by Robert Watson &lt;<a href="mailto:rwatson@FreeBSD.org">rwatson@FreeBSD.org</a>&gt; and Jonathan Anderson &lt;<a href="mailto:jonathan@FreeBSD.org">jonathan@FreeBSD.org</a>&gt; at the University of Cambridge, and Ben Laurie &lt;<a href="mailto:benl@FreeBSD.org">benl@FreeBSD.org</a>&gt; and Kris Kennaway &lt;<a href="mailto:kris@FreeBSD.org">kris@FreeBSD.org</a>&gt; at Google, Inc., and Pawel Jakub Dawidek &lt;<a href="mailto:pawel@dawidek.net">pawel@dawidek.net</a>&gt;.</p>
