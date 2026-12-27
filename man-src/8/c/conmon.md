---
title: "conmon(8)"
name: "conmon"
section: "8"
letter: "c"
url: "/docs/linux/man/8-conmon/"
description: "conmon – container monitor utility"
---

<p>conmon – container monitor utility</p>

 <h2>SYNOPSIS</h2>
<pre><code>conmon [options]</code></pre><h2>DESCRIPTION</h2>
<p>conmon is a command-line program for monitoring and managing the lifecycle of Linux containers that follow the Open Container Initiative (OCI) format.</p>

 <h2>APPLICATION OPTIONS</h2>
<p><b>--api-version</b> Conmon API version to use.</p>

<p><b>-b</b>, <b>--bundle</b> Location of the OCI Bundle path.</p>

<p><b>-c</b>, <b>--cid</b> Identification of Container.</p>

<p><b>--exec-attach</b> Attach to an exec session.</p>

<p><b>-e</b>, <b>--exec</b> Exec a command into a running container.</p>

<p><b>--exec-process-spec</b> Path to the process spec for execution.</p>

<p><b>--exit-command</b> Path to the program to execute when the container terminates its execution.</p>

<p><b>--exit-command-arg</b> Additional arguments to pass to the exit command. Can be specified multiple times.</p>

<p><b>--exit-delay</b> Delay before invoking the exit command (in seconds).</p>

<p><b>--exit-dir</b> Path to the directory where exit files are written.</p>

<p><b>-h</b>, <b>--help</b> Show help options.</p>

<p><b>-i</b>, <b>--stdin</b> Open up a pipe to pass stdin to the container.</p>

<p>This option tells conmon to setup the pipe regardless of whether there is a terminal connection.</p>

<p><b>-l</b>, <b>--log-path</b> Path to store all stdout and stderr messages from the container.</p>

<p><b>--leave-stdin-open</b> Leave stdin open when the attached client disconnects.</p>

<p><b>--log-level</b> Print debug logs based on the log level.</p>

<p><b>--log-size-max</b> Maximum size of the log file (in bytes).</p>

<p><b>--log-tag</b> Additional tag to use for logging.</p>

<p><b>-n</b>, <b>--name</b> Container name.</p>

<p><b>--no-new-keyring</b> Do not create a new session keyring for the container.</p>

<p><b>--no-pivot</b> Do not use pivot_root.</p>

<p><b>--no-sync-log</b> Do not manually call sync on logs after container shutdown.</p>

<p><b>-0</b>, <b>--persist-dir</b> Persistent directory for a container that can be used for storing container data.</p>

<p><b>-p</b>, <b>--container-pidfile</b> PID file for the initial pid inside of the container.</p>

<p><b>-P</b>, <b>--conmon-pidfile</b> PID file for the conmon process.</p>

<p><b>-r</b>, <b>--runtime</b> Path to store runtime data for the container.</p>

<p><b>--replace-listen-pid</b> Replace listen PID if set for oci-runtime PID.</p>

<p><b>--restore</b> Restore a container from a checkpoint.</p>

<p><b>--runtime-arg</b> Additional arguments to pass to the runtime. Can be specified multiple times.</p>

<p><b>--runtime-opt</b> Additional options to pass to the restore or exec command. Can be specified multiple times.</p>

<p><b>-s</b>, <b>--systemd-cgroup</b> Enable systemd cgroup manager, rather than use the cgroupfs directly.</p>

<p><b>--socket-dir-path</b> Location of container attach sockets.</p>

<p><b>--sync</b> Keep the main conmon process as its child by only forking once.</p>

<p><b>--syslog</b> Log to syslog (use with cgroupfs cgroup manager).</p>

<p><b>-t</b>, <b>--terminal</b> Allocate a pseudo-TTY. The default is false.</p>

<p>When set to true, conmon will allocate a pseudo-tty and attach to the standard input of the container. This can be used, for example, to run a throwaway interactive shell. The default is false.</p>

<p><b>-T</b>, <b>--timeout</b> Kill container after specified timeout in seconds.</p>

<p><b>-u</b>, <b>--cuuid</b> Specify the Container UUID to use.</p>

<p><b>--version</b> Print the version and exit.</p>
 <h2>SEE ALSO</h2>
<p>podman(1), buildah(1), cri-o(1), crun(8), <a href="/docs/linux/man/8-runc/">runc</a>(8)</p>
 <h2>HISTORY</h2>
<p>October 2020, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
