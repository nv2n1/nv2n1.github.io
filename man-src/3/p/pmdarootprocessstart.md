---
title: "pmdaRootProcessStart(3)"
name: "pmdarootprocessstart"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdarootprocessstart/"
description: "pmdaRootProcessStart – privileged PCP collector services"
---

<p><b>pmdaRootConnect</b>, <b>pmdaRootShutdown</b>, <b>pmdaRootContainerHostName</b>, <b>pmdaRootContainerProcessID</b>, <b>pmdaRootContainerCGroupName</b>, <b>pmdaRootProcessStart</b>, <b>pmdaRootProcessWait</b>, <b>pmdaRootProcessTerminate</b> - privileged PCP collector services</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaRootConnect(void); <br/> void pmdaRootShutdown(int <i>fd</i>); <br/> int pmdaRootContainerHostName(int <i>fd</i>, <br/> char *<i>name</i>, int <i>namelen</i>, char *<i>buffer</i>, int <i>buflen</i>); <br/> <br/> int pmdaRootContainerProcessID(int <i>fd</i>, <br/> char *<i>name</i>, int <i>namelen</i>); <br/> <br/> int pmdaRootContainerCGroupName(int <i>fd</i>, <br/> char *<i>name</i>, int <i>namelen</i>, char *<i>buffer</i>, int <i>buflen</i>); <br/> <br/> int pmdaRootProcessStart(int <i>fd</i>, <br/> int <i>ipctype</i>, char *<i>label</i>, int <i>labellen</i>, const char *<i>args</i>, int <i>argslen</i>, int *<i>pid</i>, int *<i>infd</i>, int *<i>outfd</i>); <br/> <br/> int pmdaRootProcessWait(int <i>fd</i>, int <i>pid</i>, int *<i>status</i>); <br/> int pmdaRootProcessTerminate(int <i>fd</i>, int <i>pid</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmdaRootConnect</b> initializes an IPC channel between a PCP collector process - either a <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) or <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) itself - and the <b><a href="/docs/linux/man/1-pmdaroot/">pmdaroot</a></b>(1) server.</p>
<p>On success, the return value from <b>pmdaRootConnect</b> is a <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7) domain socket file descriptor, which can be subsequently passed to each of the other APIs described here. This channel can be used to perform limited privilege escalation for specific scenarios needed by PCP collector services. The channel can be deactivated using the <b>pmdaRootShutdown</b> interface.</p> <h2>CONTAINERS</h2>
<p>Several interfaces are provided for access to the container facilities of modern Linux distributions, as needed by various agents accessing kernel features related to containers.</p>
<p><b>pmdaRootContainerHostName</b> allows lookup of the current hostname for a named container on behalf of an unprivileged process, via the <b>setns</b>(3) system call on Linux. On success, the hostname is returned in the supplied <b>buffer</b>, of size <b>buflen</b> and the return value indicates the length of the hostname.</p>
<p><b>pmdaRootContainerProcessID</b> performs a <i>name</i> to process identifier translation - on success, the return value is the identifier of the first process started (process 1) in the named container.</p>
<p><b>pmdaRootContainerCGroupName</b> fills the supplied <i>buffer</i> with the engine-specific names of kernel control groups that have been used to build the container identified by <i>name</i>. When successful, the return value indicates the length of the cgroup name resolved for the container.</p>
<p>The <i>name</i> of the container is interpreted by <b><a href="/docs/linux/man/1-pmdaroot/">pmdaroot</a></b>(1), which attempts to match up the specified name with one of the implementations of containers that it is aware of. Hence, the <i>name</i> argument is potentially interpreted differently, depending on the installed container engine, as determined internally by <b>pmdaroot</b>).</p>
<p>In the case of the Docker container engine, for example, a valid container name can be the unique hash identifier, the human-readable name, or any unique identifier substring. This is the algorithm used by the Docker client tools themselves.</p> <h2>PROCESSES</h2>
<p>A second set of interfaces are provided allowing the collector system to start privileged child processes. In particular, these are used by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) so that it can start privileged PMDAs even when it is running under an unprivileged account itself.</p>
<p>These interfaces allow processes to be started (<b>pmdaRootProcessStart</b>), reaped upon completion (<b>pmdaRootProcessWait</b>), and forcibly terminated through use of signals (<b>pmdaRootProcessTerminate</b>). At this stage, they are intended only for use by <b>pmcd</b> itself and as such are described here only for completeness.</p> <h2>DIAGNOSTICS</h2>
<p>All <b>pmdaRoot</b> interfaces will return negative status codes suitable for passing to <b>pmErrStr_r</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmdaroot/">pmdaroot</a></b>(1), <b>pmErrStr_r</b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b>setns</b>(3) and <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7).</p>
