---
title: "pmdalibvirt(1)"
name: "pmdalibvirt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdalibvirt/"
description: "pmdalibvirt – libvirt PMDA"
---

<p><b>pmdalibvirt</b> - libvirt PMDA</p> <h2>DESCRIPTION</h2>
<p><b>pmdalibvirt</b> is a Performance Metrics Domain Agent (PMDA) which extracts live performance data from libvirt hypervisor and domains (VMs).</p>
<p>See the libvirt documentation for detailed description of each metric.</p> <h2>INSTALLATION</h2>
<p><b>pmdalibvirt</b> reads an optional ini-style configuration file</p>
<dl> 
 

</dl> <dl> 
<dt>•</dt> 
<dd><i>$PCP_PMDAS_DIR/libvirt/libvirt.conf</i></dd>
</dl> <p>This file can contain in its <b>[pmda]</b> section overriding values for the following PMDA options:</p>
<dl> 
 

</dl> <ul> <li>user</li> <li>uri</li> <li>backing</li>
</ul> <p>By default, <b>root</b>, <b>qemu:///system</b>, and <b>False</b> are used as values for these options, respectively.</p>
<p>The backing setting can be used to expand block device information to cover backing chains with recent libvirt versions.</p>
<p>The old API setting can be used in environments where recent libvirt API additions are not available (e.g., RHEL 6 / libvirt-0.10.2) to provide some of the metrics available with the newer API. Regardless of the API version, no guest agent is needed for the metrics.</p>
<p>Note that using non-root user typically requires also libvirt side configuration; please refer to libvirt documentation for further details on this.</p>
<p>Once the needed setup is ready, you can test the connection and install the PMDA to enable access to the names and values for the libvirt performance metrics. To install, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/libvirt
# ./connect
# ./Install</pre> <p>To uninstall, do the following as root:</p>
 <pre># cd $PCP_PMDAS_DIR/libvirt
# ./Remove</pre> <p><b>pmdalibvirt</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_PMDAS_DIR/libvirt/libvirt.conf</i></dt> 
<dd>configuration file for the <b>pmdalibvirt</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/libvirt/connect</i></dt> 
<dd>connection test helper using the <b>pmdalibvirt</b> agent configuration</dd> 
<dt><i>$PCP_PMDAS_DIR/libvirt/Install</i></dt> 
<dd>installation script for the <b>pmdalibvirt</b> agent</dd> 
<dt><i>$PCP_PMDAS_DIR/libvirt/Remove</i></dt> 
<dd>undo installation script for the <b>pmdalibvirt</b> agent</dd> 
<dt><i>$PCP_LOG_DIR/pmcd/libvirt.log</i></dt> 
<dd>default log file for messages from the <b>pmdalibvirt</b> agent</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-virsh/">virsh</a></b>(1) and <b><a href="/docs/linux/man/8-libvirtd/">libvirtd</a></b>(8).</p>
