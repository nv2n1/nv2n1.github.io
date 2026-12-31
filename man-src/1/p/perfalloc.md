---

title: "perfalloc(1)"
name: "perfalloc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perfalloc/"
description: "perfalloc – notify pmdaperfevent(1) to disable hardware counter allocation."
---

<p><b>perfalloc</b> - notify <b><a href="/docs/linux/man/1-pmdaperfevent/">pmdaperfevent</a></b>(1) to disable hardware counter allocation.</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/perfevent/perfalloc [-D] [-d] [-f lockfile] [-h] [-v] [commandline]</code></pre><h2>DESCRIPTION</h2>
<p><b>perfalloc</b> is a command that notifies the <b><a href="/docs/linux/man/1-pmdaperfevent/">pmdaperfevent</a></b>(1) to disable hardware counter event collection. This allow unprivileged processes to use the hardware counters.</p>
<p>If the reservation request fails, then perfalloc exits immediately with exit code EXIT_FAILURE. If successful, the perfalloc will run until a kill signal is received. The reservation request persists while perfalloc is running.</p>
<p>Note that <b>pmdaperfevent</b> is affected by the value of the <i>kernel.perf_event_paranoid</i> setting, which can be adjusted by <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8).</p>
<p>If a commandline is given, this is executed as a subprocess of the agent. When the command dies, so does the agent.</p>
<p>A brief description of the command line options follows:</p>
<dl> 
<dt><b>-D</b></dt> 
<dd>run in the foreground (the default)</dd> 
<dt><b>-d</b></dt> 
<dd>run in the background</dd> 
<dt><b>-f FILE</b></dt> 
<dd>use FILE as the lock file (default $PCP_PMDAS_DIR/perfevent/perflock)</dd> 
<dt><b>-h</b></dt> 
<dd>display a help message and exit</dd> 
<dt><b>-v</b></dt> 
<dd>output version number and exit</dd>
</dl> <h2>BUGS</h2>
<p>There may be a delay of up to 100 milliseconds between perfalloc requesting the hardware counter disabling and the perfevent PMDA processing the request.</p>
<p>The perfalloc process does not check the status of the request and therefore is not able to provide a positive confirmation that the request succeeded and the hardware counters are disabled.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdaperfevent/">pmdaperfevent</a></b>(1), <b>perfevent.conf</b>(3) and <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8).</p>
