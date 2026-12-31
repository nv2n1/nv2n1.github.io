---

title: "pmdakvm(1)"
name: "pmdakvm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdakvm/"
description: "pmdakvm – Linux virtualization performance metrics domain agent (PMDA)"
---

<p><b>pmdakvm</b> - Linux virtualization performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/kvm/pmdakvm [-D debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdakvm</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values from the Linux KVM (Kernel Virtual Machine) virtualization subsystem.</p>
<p>Per-processor KVM trace metrics from the kernel events enumerated below <i>/sys/kernel/debug/tracing/events/kvm</i> can be configured statically using the <b>pmdakvm</b> configuration file, <i>/etc/pcp/kvm/kvm.conf</i>.</p> <h2>INSTALLATION</h2>
<p>Optionally configure trace points in the configuration file, then install the KVM PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/kvm
# ./Install</pre> <p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/kvm
# ./Remove</pre> <p><b>pmdakvm</b> is launched by <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) and should never be executed directly. The Install and Remove scripts notify <i><a href="/docs/linux/man/1-pmcd/">pmcd</a></i>(1) when the agent is installed or removed.</p> <h2>CAVEATS</h2>
<p>When <b>pmdakvm</b> is running, it holds references to kernel resources within the KVM device driver. It is thus not possible to unload or reload the device driver module while the PMDA is running. The ideal procedure to follow in order to reload the kernel module is the reverse of that described in the ``INSTALLATION'' section above - i.e. first run <b>./Remove</b>, then reload the kernel module, then run <b>./Install</b>.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_SYSCONF_DIR/kvm/kvm.conf</b></dt> 
<dd>configuration file for the <b>pmdakvm</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/kvm/Install</b></dt> 
<dd>installation script for the <b>pmdakvm</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/kvm/Remove</b></dt> 
<dd>undo installation script for the <b>pmdakvm</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/kvm.log</b></dt> 
<dd>default log file for error messages from <b>pmdakvm</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-kvm/">kvm</a></b>(1).</p>
