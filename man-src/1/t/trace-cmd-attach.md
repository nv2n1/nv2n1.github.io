---
title: "trace-cmd-attach(1)"
name: "trace-cmd-attach"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-attach/"
description: "trace-cmd-attach – attach a guest trace.dat file to a host trace.dat file"
---

<p>trace-cmd-attach – attach a guest trace.dat file to a host trace.dat file</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd attach [OPTIONS] host-trace-file guest-trace-file guest-pid [guest-pid ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) attach is used to take a trace.dat file created on a guest and attach it to a trace.dat file that was created on the host. In most cases, trace-cmd-agent(1) can be used to automate this, but if for some reason, the agent isn’t appropriate, it may be required to start trace-cmd recording on the guest with <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1). If the host recording is activated at the same time, one can use trace-cmd attach(1) to connect the guest and host files as if they were created by the trace-cmd agent.</p>
<p><b>host-trace-file</b></p>
<p>The trace.dat file created by the host. Must have kvm_exit and kvm_entry events, and use the &quot;tsc2nsec&quot; clock.</p>
<p><b>guest-trace-file</b></p>
<p>The trace.dat file created by the guest. Must use the &quot;x86-tsc&quot; clock. For now, this is only supported on x86, it may support other achitectures later.</p>
<p><b>guest-pid</b></p>
<p>The process ID of the host thread that represents the guests threads. Each process ID that represents all of the guest vCPUs should be listed. Note, you can add more than just the threads that represent the guest vCPUs, as the tool will search the <b>host-trace-file</b> for kvm_exit and kvm_entry events to match these PIDs with the vCPUs that they represent.</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>cpus</i></p>
<p>Specify a the number of CPUS the guest has.</p>
<p><b>-s</b> <i>timeshift</i></p>
<p>A comma separated list of the format <i>offset</i>,<i>scale</i>,<i>frac</i>,<i>timestamp</i> These values map to what are given in /sys/kernel/kvm/&lt;pid&gt;/vcpu/*</p> <pre>*offset*: Is the offset of the guest. &quot;tsc-offest&quot; in the directory. Note
          that the value listed here is the negative of what is listed in
          the directory.</pre>  <pre>*scale*:  The scaling factor. &quot;tsc-scaling-ratio&quot;</pre>  <pre>*frac*:   The fraction bits. &quot;tsc-scaling-ratio-frac-bits&quot;</pre>  <pre>*timestamp*: The timestamp to start using the above. In some cases, the
          values may change over time. By adding a timestamp, it will
          take effect after the timestamp has been hit. Normally
          this would be zero.</pre>  <pre>Currently, only one timeshift is given per CPU. One *-s* option should be
given for each CPU. If there are less options than CPUs, then the last option
given will be used for the rest of the CPUs. If only one option is given, then
the values for that option will be used for all CPUs.</pre> <h2>EXAMPLES</h2>
<p>Enable all events for tracing:</p>
 <pre>  $ # find the process for a given guest
  $ ps aux |grep qemu
 libvirt+   63170  5.6  1.6 13994848 4257540 ?    Sl   May02 2884:49 /usr/bin/qemu-system-x86_64...
  $ # Use 63170 to find all the PIDs for the give guest
  $ ls /proc/63170/task
 1541591  63170  63198  63209  63211  63213  63214  63215  63216  63217  63218  63219  63234
  $ # Find the tsc offset
  $ su
  # cat /sys/kernel/debug/kvm/63170-15/vcpu0/tsc-offset
 -27950965013436847
  # trace-cmd record -C tsc2nsec -e kvm -e sched -e irq -e timer
# on guest:
  # trace-cmd record -C x86-tsc -e sched -e irq -e timer sleep 10
# back on host, hit Ctrl^C to stop tracing after the guest is done
  # # Make the trace.dat user owned by your user account.
  # chown user.user trace.dat
  # exit
  $ scp root@guest:trace.dat trace-guest.dat
  $ # now attach the two files (guest has 8 CPUs)
  $ trace-cmd attach -c 8 -s 27950965013436847 trace.dat trace-guest.dat 1541591  63170  63198  63209  63211  63213  63214  63215  63216  63217  63218  63219  63234
  $ trace-cmd report -i trace.dat -i trace-guest.dat
  $ # now you should see the guest trace interleaved within the host trace.</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1), <a href="/docs/linux/man/1-trace-cmd-profile/">trace-cmd-profile</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt (Google) &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
