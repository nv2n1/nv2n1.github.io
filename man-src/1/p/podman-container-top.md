---
title: "podman-container-top(1)"
name: "podman-container-top"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-top/"
description: "podman-top – Display the running processes of a container"
---

<p>podman-top – Display the running processes of a container</p>
 <h2>SYNOPSIS</h2>
<p>podman top [options] container [format-descriptors]</p><p>podman container top [options] container [format-descriptors]</p><h2>DESCRIPTION</h2>
<p>Display the running processes of the container. The <i>format-descriptors</i> are ps (1) compatible AIX format descriptors but extended to print additional information, such as the seccomp mode or the effective capabilities of a given process. The descriptors can either be passed as separated arguments or as a single comma-separated argument. Note that options and or flags of <a href="/docs/linux/man/1-ps/">ps</a>(1) can also be specified; in this case, Podman falls back to executing <a href="/docs/linux/man/1-ps/">ps</a>(1) from the host with the specified arguments and flags in the container namespace. If the container has the <b>CAP_SYS_PTRACE</b> capability then we will execute <a href="/docs/linux/man/1-ps/">ps</a>(1) in the container so it must be installed there. To extract host-related information, use the &quot;h*&quot; descriptors. For instance, <b>podman top $name hpid huser</b> to display the PID and user of the processes in the host context.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>FORMAT DESCRIPTORS</h2>
<p>The following descriptors are supported in addition to the AIX format descriptors mentioned in ps (1):</p>

<p><b>args, capbnd, capeff, capinh, capprm, comm, etime, group, groups, hgroup, hgroups, hpid, huser, label, nice, pcpu, pgid, pid, ppid, rgroup, ruser, seccomp, state, time, tty, user, vsz</b></p>

<p><b>capbnd</b></p>

<p>Set of bounding capabilities. See capabilities (7) for more information.</p>

<p><b>capeff</b></p>

<p>Set of effective capabilities. See capabilities (7) for more information.</p>

<p><b>capinh</b></p>

<p>Set of inheritable capabilities. See capabilities (7) for more information.</p>

<p><b>capprm</b></p>

<p>Set of permitted capabilities. See capabilities (7) for more information.</p>

<p><b>group</b></p>

<p>The effective group of the process.</p>

<p><b>groups</b></p>

<p>The supplementary groups of the process.</p>

<p><b>hgroup</b></p>

<p>The corresponding effective group of a container process on the host.</p>

<p><b>hgroups</b></p>

<p>The corresponding supplementary groups of a container process on the host.</p>

<p><b>hpid</b></p>

<p>The corresponding host PID of a container process.</p>

<p><b>huser</b></p>

<p>The corresponding effective user of a container process on the host.</p>

<p><b>label</b></p>

<p>Current security attributes of the process.</p>

<p><b>seccomp</b></p>

<p>Seccomp mode of the process (i.e., disabled, strict or filter). See seccomp (2) for more information.</p>

<p><b>state</b></p>

<p>Process state codes (e.g, <b>R</b> for <i>running</i>, <b>S</b> for <i>sleeping</i>). See <a href="/docs/linux/man/5-proc/">proc</a>(5) for more information.</p>

<p><b>stime</b></p>

<p>Process start time (e.g, &quot;2019-12-09 10:50:36 +0100 CET).</p>
 <h2>EXAMPLES</h2>
<p>By default, <b>podman-top</b> prints data similar to <b>ps -ef</b>.</p>

<pre>$ podman top f5a62a71b07
USER   PID   PPID   %CPU    ELAPSED         TTY     TIME   COMMAND
root   1     0      0.000   20.386825206s   pts/0   0s     sh
root   7     1      0.000   16.386882887s   pts/0   0s     sleep
root   8     1      0.000   11.386886562s   pts/0   0s     vi
</pre>

<p>The output can be controlled by specifying format descriptors as arguments after the container.</p>

<pre>$ podman top -l pid seccomp args %C
PID   SECCOMP   COMMAND     %CPU
1     filter    sh          0.000
8     filter    vi /etc/    0.000
</pre>

<p>Podman falls back to executing <a href="/docs/linux/man/1-ps/">ps</a>(1) from the host in the container namespace if an unknown descriptor is specified.</p>

<pre>$ podman top -l -- aux
USER   PID   PPID   %CPU    ELAPSED             TTY   TIME   COMMAND
root   1     0      0.000   1h2m12.497061672s   ?     0s     sleep 100000
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b>, <b><a href="/docs/linux/man/2-seccomp/">seccomp</a>(2)</b>, <b><a href="/docs/linux/man/5-proc/">proc</a>(5)</b>, <b><a href="/docs/linux/man/7-capabilities/">capabilities</a>(7)</b></p>
 <h2>HISTORY</h2>
<p>July 2018, Introduce format descriptors by Valentin Rothberg vrothberg@suse.com ⟨mailto:vrothberg@suse.com⟩</p>

<p>December 2017, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
