---
title: "nbdkit_peer_security_context(3)"
name: "nbdkit_peer_security_context"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbdkit_peer_security_context/"
description: "nbdkit_peer_name, nbdkit_peer_pid, nbdkit_peer_uid, nbdkit_peer_gid, nbdkit_peer_security_context – get client address and information for nbdkit"
---

<p>nbdkit_peer_name, nbdkit_peer_pid, nbdkit_peer_uid, nbdkit_peer_gid, nbdkit_peer_security_context – get client address and information for nbdkit</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;nbdkit-plugin.h&gt;
 int nbdkit_peer_name (struct sockaddr *addr, socklen_t *addrlen);
 int64_t nbdkit_peer_pid (void);
 int64_t nbdkit_peer_uid (void);
 int64_t nbdkit_peer_gid (void);
 char *nbdkit_peer_security_context (void);</code></pre><h2>DESCRIPTION</h2> <h3>nbdkit_peer_name</h3>
<p>Return the peer (client) address, if available. The &quot;addr&quot; and &quot;addrlen&quot; parameters behave like <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2). In particular you must initialize &quot;addrlen&quot; with the size of the buffer pointed to by &quot;addr&quot;, and if &quot;addr&quot; is not large enough then the address will be truncated.</p>
<p>In some cases this is not available or the address returned will be meaningless (eg. if there is a proxy between the client and nbdkit). This call uses thread-local magic so no parameter is required to specify the current connection.</p> <h3>nbdkit_peer_pid</h3>
<p>(nbdkit ≥ 1.24, Linux only)</p>
<p>Return the peer process ID. This is only available when the client connected over a Unix domain socket.</p> <h3>nbdkit_peer_uid</h3>
<p>(nbdkit ≥ 1.24)</p>
<p>Return the peer user ID. This is only available when the client connected over a Unix domain socket.</p> <h3>nbdkit_peer_gid</h3>
<p>(nbdkit ≥ 1.24)</p>
<p>Return the peer group ID. This is only available when the client connected over a Unix domain socket.</p> <h3>nbdkit_peer_security_context</h3>
<p>(nbdkit ≥ 1.36, not Windows)</p>
<p>Return the peer security context (usually the SELinux label, IPSEC label or NetLabel). See the description of &quot;SO_PEERSEC&quot; in <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7) and <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p>All functions except &quot;nbdkit_peer_security_context&quot; return 0 on success. If there is an error they call <b>nbdkit_error</b>(3) and return -1.</p>
<p>&quot;nbdkit_peer_security_context&quot; returns a security context as a string on success. The caller must free this string. On error (which can include missing label or unsupported protocol), <b>nbdkit_error</b>(3) is called and this call returns &quot;NULL&quot;.</p> <h2>LANGUAGE BINDINGS</h2>
<p>In <b>nbdkit-ocaml-plugin</b>(3):</p>

<pre> NBDKit.peer_name : unit -&gt; Unix.sockaddr
 NBDKit.peer_pid : unit -&gt; int64
 NBDKit.peer_uid : unit -&gt; int64
 NBDKit.peer_gid : unit -&gt; int64
 NBDKit.peer_security_context : unit -&gt; string
</pre>
<p>In <b><a href="/docs/linux/man/3-nbdkit-python-plugin/">nbdkit-python-plugin</a></b>(3):</p>

<pre> import nbdkit
 pid = nbdkit.peer_pid()
 uid = nbdkit.peer_uid()
 gid = nbdkit.peer_gid()
 security_context = nbdkit.peer_security_context()
</pre>
<p>In <b>nbdkit-rust-plugin</b>(3):</p>

<pre> use nbdkit::*;
 pub fn peername&lt;T: SockaddrLike&gt;() -&gt;
         std::result::Result&lt;T, Box&lt;dyn error::Error&gt;&gt;
</pre> <h2>HISTORY</h2>
<p>&quot;nbdkit_peer_name&quot; was added in nbdkit 1.16.</p>
<p>&quot;nbdkit_peer_pid&quot;, &quot;nbdkit_peer_uid&quot; and &quot;nbdkit_peer_gid&quot; were added in nbdkit 1.24.</p>
<p>&quot;nbdkit_peer_security_context&quot; was added in nbdkit 1.36.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-filter</b>(3), <b><a href="/docs/linux/man/1-nbdkit-ip-filter/">nbdkit-ip-filter</a></b>(1), <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
