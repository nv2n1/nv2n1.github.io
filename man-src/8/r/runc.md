---
title: "runc(8)"
name: "runc"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc/"
description: "runc – Open Container Initiative runtime"
---

<p><b>runc</b> - Open Container Initiative runtime</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc [global-option ...] command [command-option ...] [argument ...]</code></pre><h2>DESCRIPTION</h2>
<p>runc is a command line client for running applications packaged according to the Open Container Initiative (OCI) format and is a compliant implementation of the Open Container Initiative specification.</p>

<p>runc integrates well with existing process supervisors to provide a production container runtime environment for applications. It can be used with your existing process monitoring tools and the container will be spawned as a direct child of the process supervisor.</p>

<p>Containers are configured using bundles. A bundle for a container is a directory that includes a specification file named <i>config.json</i> and a root filesystem. The root filesystem contains the contents of the container.</p>

<p>To run a new instance of a container:</p>

<pre># runc run [ -b bundle ] container-id
</pre>

<p>Where <i>container-id</i> is your name for the instance of the container that you are starting. The name you provide for the container instance must be unique on your host.</p>

<p>Providing the bundle directory using <b>-b</b> is optional. The default value for <i>bundle</i> is the current directory.</p>

 <h2>COMMANDS</h2>
<dl> 
<dt><b>checkpoint</b></dt> 
<dd>Checkpoint a running container. See <b><a href="/docs/linux/man/8-runc-checkpoint/">runc-checkpoint</a></b>(8).  </dd> 
<dt><b>create</b></dt> 
<dd>Create a container. See <b><a href="/docs/linux/man/8-runc-create/">runc-create</a></b>(8).  </dd> 
<dt><b>delete</b></dt> 
<dd>Delete any resources held by the container; often used with detached containers. See <b><a href="/docs/linux/man/8-runc-delete/">runc-delete</a></b>(8).  </dd> 
<dt><b>events</b></dt> 
<dd>Display container events, such as OOM notifications, CPU, memory, I/O and network statistics. See <b><a href="/docs/linux/man/8-runc-events/">runc-events</a></b>(8).  </dd> 
<dt><b>exec</b></dt> 
<dd>Execute a new process inside the container. See <b><a href="/docs/linux/man/8-runc-exec/">runc-exec</a></b>(8).  </dd> 
<dt><b>kill</b></dt> 
<dd>Send a specified signal to the container's init process. See <b><a href="/docs/linux/man/8-runc-kill/">runc-kill</a></b>(8).  </dd> 
<dt><b>list</b></dt> 
<dd>List containers started by runc with the given <b>--root</b>. See <b><a href="/docs/linux/man/8-runc-list/">runc-list</a></b>(8).  </dd> 
<dt><b>pause</b></dt> 
<dd>Suspend all processes inside the container. See <b><a href="/docs/linux/man/8-runc-pause/">runc-pause</a></b>(8).  </dd> 
<dt><b>ps</b></dt> 
<dd>Show processes running inside the container. See <b><a href="/docs/linux/man/8-runc-ps/">runc-ps</a></b>(8).  </dd> 
<dt><b>restore</b></dt> 
<dd>Restore a container from a previous checkpoint. See <b><a href="/docs/linux/man/8-runc-restore/">runc-restore</a></b>(8).  </dd> 
<dt><b>resume</b></dt> 
<dd>Resume all processes that have been previously paused. See <b><a href="/docs/linux/man/8-runc-resume/">runc-resume</a></b>(8).  </dd> 
<dt><b>run</b></dt> 
<dd>Create and start a container. See <b><a href="/docs/linux/man/8-runc-run/">runc-run</a></b>(8).  </dd> 
<dt><b>spec</b></dt> 
<dd>Create a new specification file (<i>config.json</i>). See <b><a href="/docs/linux/man/8-runc-spec/">runc-spec</a></b>(8).  </dd> 
<dt><b>start</b></dt> 
<dd>Start a container previously created by <b>runc create</b>. See <b><a href="/docs/linux/man/8-runc-start/">runc-start</a></b>(8).  </dd> 
<dt><b>state</b></dt> 
<dd>Show the container state. See <b><a href="/docs/linux/man/8-runc-state/">runc-state</a></b>(8).  </dd> 
<dt><b>update</b></dt> 
<dd>Update container resource constraints. See <b><a href="/docs/linux/man/8-runc-update/">runc-update</a></b>(8).  </dd> 
<dt><b>help</b>, <b>h</b></dt> 
<dd>Show a list of commands or help for a particular command.   </dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<p>These options can be used with any command, and must precede the <b>command</b>.</p>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Enable debug logging.  </dd> 
<dt><b>--log</b> <i>path</i></dt> 
<dd>Set the log destination to <i>path</i>. The default is to log to stderr.  </dd> 
<dt><b>--log-format</b> <b>text</b>|<b>json</b></dt> 
<dd>Set the log format (default is <b>text</b>).  </dd> 
<dt><b>--root</b> <i>path</i></dt> 
<dd>Set the root directory to store containers' state. The <i>path</i> should be located on tmpfs. Default is <i>/run/runc</i>, or <i>$XDG_RUNTIME_DIR/runc</i> for rootless containers.  </dd> 
<dt><b>--systemd-cgroup</b></dt> 
<dd>Enable systemd cgroup support. If this is set, the container spec (<i>config.json</i>) is expected to have <b>cgroupsPath</b> value in the <i>slice:prefix:name</i> form (e.g. <b>system.slice:runc:434234</b>).  </dd> 
<dt><b>--rootless</b> <b>true</b>|<b>false</b>|<b>auto</b></dt> 
<dd>Enable or disable rootless mode. Default is <b>auto</b>, meaning to auto-detect whether rootless should be enabled.  </dd> 
<dt><b>--help</b>|<b>-h</b></dt> 
<dd>Show help.  </dd> 
<dt><b>--version</b>|<b>-v</b></dt> 
<dd>Show version.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc-checkpoint/">runc-checkpoint</a></b>(8), <b><a href="/docs/linux/man/8-runc-create/">runc-create</a></b>(8), <b><a href="/docs/linux/man/8-runc-delete/">runc-delete</a></b>(8), <b><a href="/docs/linux/man/8-runc-events/">runc-events</a></b>(8), <b><a href="/docs/linux/man/8-runc-exec/">runc-exec</a></b>(8), <b><a href="/docs/linux/man/8-runc-kill/">runc-kill</a></b>(8), <b><a href="/docs/linux/man/8-runc-list/">runc-list</a></b>(8), <b><a href="/docs/linux/man/8-runc-pause/">runc-pause</a></b>(8), <b><a href="/docs/linux/man/8-runc-ps/">runc-ps</a></b>(8), <b><a href="/docs/linux/man/8-runc-restore/">runc-restore</a></b>(8), <b><a href="/docs/linux/man/8-runc-resume/">runc-resume</a></b>(8), <b><a href="/docs/linux/man/8-runc-run/">runc-run</a></b>(8), <b><a href="/docs/linux/man/8-runc-spec/">runc-spec</a></b>(8), <b><a href="/docs/linux/man/8-runc-start/">runc-start</a></b>(8), <b><a href="/docs/linux/man/8-runc-state/">runc-state</a></b>(8), <b><a href="/docs/linux/man/8-runc-update/">runc-update</a></b>(8).</p>
