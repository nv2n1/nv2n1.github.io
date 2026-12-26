---

title: "runc-checkpoint(8)"
name: "runc-checkpoint"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-checkpoint/"
description: "runc-checkpoint – checkpoint a running container"
---

<p><b>runc-checkpoint</b> - checkpoint a running container</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc checkpoint [option ...] container-id</code></pre><h2>DESCRIPTION</h2>
<p>The <b>checkpoint</b> command saves the state of the running container instance with the help of <b><a href="/docs/linux/man/8-criu/">criu</a></b>(8) tool, to be restored later.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--image-path</b> <i>path</i></dt> 
<dd>Set path for saving criu image files. The default is <i>./checkpoint</i>.  </dd> 
<dt><b>--work-path</b> <i>path</i></dt> 
<dd>Set path for saving criu work files and logs. The default is to reuse the image files directory.  </dd> 
<dt><b>--parent-path</b> <i>path</i></dt> 
<dd>Set path for previous criu image files, in pre-dump.  </dd> 
<dt><b>--leave-running</b></dt> 
<dd>Leave the process running after checkpointing.  </dd> 
<dt><b>--tcp-established</b></dt> 
<dd>Allow checkpoint/restore of established TCP connections. See criu --tcp-establised option ⟨https://criu.org/CLI/opt/--tcp-established⟩.  </dd> 
<dt><b>--tcp-skip-in-flight</b></dt> 
<dd>Skip in-flight TCP connections. See criu --skip-in-flight option ⟨https://criu.org/CLI/opt/--skip-in-flight⟩.  </dd> 
<dt><b>--link-remap</b></dt> 
<dd>Allow one to link unlinked files back when possible. See criu --link-remap option ⟨https://criu.org/CLI/opt/--link-remap⟩.  </dd> 
<dt><b>--ext-unix-sk</b></dt> 
<dd>Allow checkpoint/restore of external unix sockets. See criu --ext-unix-sk option ⟨https://criu.org/CLI/opt/--ext-unix-sk⟩.  </dd> 
<dt><b>--shell-job</b></dt> 
<dd>Allow checkpoint/restore of shell jobs.  </dd> 
<dt><b>--lazy-pages</b></dt> 
<dd>Use lazy migration mechanism. See criu --lazy-pages option ⟨https://criu.org/CLI/opt/--lazy-pages⟩.  </dd> 
<dt><b>--status-fd</b> <i>fd</i></dt> 
<dd>Pass a file descriptor <i>fd</i> to <b>criu</b>. Once <b>lazy-pages</b> server is ready, <b>criu</b> writes <b>\0</b> (a zero byte) to that <i>fd</i>. Used together with <b>--lazy-pages</b>.  </dd> 
<dt><b>--page-server</b> <i>IP-address</i>:<i>port</i></dt> 
<dd>Start a page server at the specified <i>IP-address</i> and <i>port</i>. This is used together with <b>criu lazy-pages</b>. See criu lazy migration ⟨https://criu.org/Lazy_migration⟩.  </dd> 
<dt><b>--file-locks</b></dt> 
<dd>Allow checkpoint/restore of file locks. See criu --file-locks option ⟨https://criu.org/CLI/opt/--file-locks⟩.  </dd> 
<dt><b>--pre-dump</b></dt> 
<dd>Do a pre-dump, i.e. dump container's memory information only, leaving the container running. See criu iterative migration ⟨https://criu.org/Iterative_migration⟩.  </dd> 
<dt><b>--manage-cgroups-mode</b> <b>soft</b>|<b>full</b>|<b>strict</b>|<b>ignore</b>.</dt> 
<dd>Cgroups mode. Default is <b>soft</b>. See criu --manage-cgroups option ⟨https://criu.org/CLI/opt/--manage-cgroups⟩.  </dd> 
<dt><b>--empty-ns</b> <i>namespace</i></dt> 
<dd>Checkpoint a <i>namespace</i>, but don't save its properties. See criu --empty-ns option ⟨https://criu.org/CLI/opt/--empty-ns⟩.  </dd> 
<dt><b>--auto-dedup</b></dt> 
<dd>Enable auto deduplication of memory images. See criu --auto-dedup option ⟨https://criu.org/CLI/opt/--auto-dedup⟩.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-criu/">criu</a></b>(8), <b><a href="/docs/linux/man/8-runc-restore/">runc-restore</a></b>(8), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8), <b><a href="/docs/linux/man/8-criu/">criu</a></b>(8).</p>
