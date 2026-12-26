---

title: "git-upload-pack(1)"
name: "git-upload-pack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-upload-pack/"
description: "git-upload-pack – Send objects packed back to git-fetch-pack"
---

<p>git-upload-pack – Send objects packed back to git-fetch-pack</p> <h2>SYNOPSIS</h2>
<pre><code>git-upload-pack [--[no-]strict] [--timeout=&lt;n&gt;] [--stateless-rpc]
                  [--advertise-refs] &lt;directory&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Invoked by <i>git fetch-pack</i>, learns what objects the other side is missing, and sends them after packing.</p>
<p>This command is usually not invoked directly by the end user. The UI for the protocol is on the <i>git fetch-pack</i> side, and the program pair is meant to be used to pull updates from a remote repository. For push operations, see <i>git send-pack</i>.</p> <h2>OPTIONS</h2>
<p>--strict, --no-strict</p>
<p>Do not try &lt;directory&gt;/.git/ if &lt;directory&gt; is not a Git directory.</p>
<p>--timeout=&lt;n&gt;</p>
<p>Interrupt transfer after &lt;n&gt; seconds of inactivity.</p>
<p>--stateless-rpc</p>
<p>Perform only a single read-write cycle with stdin and stdout. This fits with the HTTP POST request processing model where a program may read the request, write a response, and must exit.</p>
<p>--http-backend-info-refs</p>
<p>Used by <b><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a></b>(1) to serve up <b>$GIT_URL/info/refs</b>?service=git-upload-pack requests. See &quot;Smart Clients&quot; in <b>gitprotocol-http</b>(5) and &quot;HTTP Transport&quot; in the <b>gitprotocol-v2</b>(5) documentation. Also understood by <b><a href="/docs/linux/man/1-git-receive-pack/">git-receive-pack</a></b>(1).</p>
<p>&lt;directory&gt;</p>
<p>The repository to sync from.</p> <h2>ENVIRONMENT</h2>
<p><b>GIT_PROTOCOL</b></p>
<p>Internal variable used for handshaking the wire protocol. Server admins may need to configure some transports to allow this variable to be passed. See the discussion in <b><a href="/docs/linux/man/1-git/">git</a></b>(1).</p>
<p><b>GIT_NO_LAZY_FETCH</b></p>
<p>When cloning or fetching from a partial repository (i.e., one itself cloned with <b>--filter</b>), the server-side <b>upload-pack</b> may need to fetch extra objects from its upstream in order to complete the request. By default, <b>upload-pack</b> will refuse to perform such a lazy fetch, because <b>git</b> <b>fetch</b> may run arbitrary commands specified in configuration and hooks of the source repository (and <b>upload-pack</b> tries to be safe to run even in untrusted <b>.git</b> directories).</p><p>This is implemented by having <b>upload-pack</b> internally set the <b>GIT_NO_LAZY_FETCH</b> variable to <b>1</b>. If you want to override it (because you are fetching from a partial clone, and you are sure you trust it), you can explicitly set <b>GIT_NO_LAZY_FETCH</b> to <b>0</b>.</p> <h2>SECURITY</h2>
<p>Most Git commands should not be run in an untrusted <b>.git</b> directory (see the section <b>SECURITY</b> in <b><a href="/docs/linux/man/1-git/">git</a></b>(1)). <b>upload-pack</b> tries to avoid any dangerous configuration options or hooks from the repository it’s serving, making it safe to clone an untrusted directory and run commands on the resulting clone.</p>
<p>For an extra level of safety, you may be able to run <b>upload-pack</b> as an alternate user. The details will be platform dependent, but on many systems you can run:</p>
 <pre>git clone --no-local --upload-pack='sudo -u nobody git-upload-pack' ...</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gitnamespaces/">gitnamespaces</a></b>(7)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
