---
title: "xl.conf(5)"
name: "xl-conf"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xl-conf/"
description: "/etc/xen/xl.conf – XL Global/Host Configuration"
---

<p>/etc/xen/xl.conf – XL Global/Host Configuration</p> <h2>DESCRIPTION</h2>
<p>The <i>xl.conf</i> file allows configuration of host-wide &quot;xl&quot; toolstack options.</p>
<p>For details of per-domain configuration options please see <b>xl.cfg</b>(5).</p> <h2>SYNTAX</h2>
<p>The config file consists of a series of &quot;KEY=VALUE&quot; pairs.</p>
<p>A value &quot;VALUE&quot; is one of:</p>
<dl> 
<dt><b>&quot;STRING&quot;</b></dt> 
<dd>A string, surrounded by either single or double quotes.</dd> 
<dt><b>NUMBER</b></dt> 
<dd>A number, in either decimal, octal (using a 0 prefix) or hexadecimal (using an &quot;0x&quot; prefix).</dd> 
<dt><b>BOOLEAN</b></dt> 
<dd>A &quot;NUMBER&quot; interpreted as &quot;False&quot; (0) or &quot;True&quot; (any other value).</dd> 
<dt><b>[ VALUE, VALUE, ... ]</b></dt> 
<dd>A list of &quot;VALUES&quot; of the above types. Lists are homogeneous and are not nested.</dd>
</dl>
<p>The semantics of each &quot;KEY&quot; defines which form of &quot;VALUE&quot; is required.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>domid_policy=&quot;xen&quot;|&quot;random&quot;</b></dt> 
<dd>Determines how domain-id is set when creating a new domain. <p>If set to &quot;xen&quot; then the hypervisor will allocate new domain-id values on a sequential basis.</p> <p>If set to &quot;random&quot; then a random domain-id value will be chosen.</p> <p>Default: &quot;xen&quot;</p> </dd> 
<dt><b>autoballoon=&quot;off&quot;|&quot;on&quot;|&quot;auto&quot;</b></dt> 
<dd>If set to &quot;on&quot; then &quot;xl&quot; will automatically reduce the amount of memory assigned to domain 0 in order to free memory for new domains. <p>If set to &quot;off&quot; then &quot;xl&quot; will not automatically reduce the amount of domain 0 memory.</p> <p>If set to &quot;auto&quot; then auto-ballooning will be disabled if the &quot;dom0_mem&quot; option was provided on the Xen command line.</p> <p>You are strongly recommended to set this to &quot;off&quot; (or &quot;auto&quot;) if you use the &quot;dom0_mem&quot; hypervisor command line to reduce the amount of memory given to domain 0 by default.</p> <p>Default: &quot;auto&quot;</p> </dd> 
<dt><b>run_hotplug_scripts=BOOLEAN</b></dt> 
<dd>If disabled hotplug scripts will be called from udev, as it used to be in the previous releases. With the default option, hotplug scripts will be launched by xl directly. <p>Default: 1</p> </dd> 
<dt><b>lockfile=&quot;PATH&quot;</b></dt> 
<dd>Sets the path to the lock file used by xl to serialise certain operations (primarily domain creation). <p>Default: &quot;/var/lock/xl&quot;</p> </dd> 
<dt><b>max_grant_frames=NUMBER</b></dt> 
<dd>Sets the default value for the &quot;max_grant_frames&quot; domain config value. <p>Default: value of Xen command line <b>gnttab_max_frames</b> parameter (or its default value if unspecified).</p> </dd> 
<dt><b>max_maptrack_frames=NUMBER</b></dt> 
<dd>Sets the default value for the &quot;max_maptrack_frames&quot; domain config value. <p>Default: value of Xen command line <b>gnttab_max_maptrack_frames</b> parameter (or its default value if unspecified).</p> </dd> 
<dt><b>max_grant_version=NUMBER</b></dt> 
<dd>Sets the default value for the &quot;max_grant_version&quot; domain config value. <p>Default: maximum grant version supported by the hypervisor.</p> </dd> 
<dt><b>vif.default.script=&quot;PATH&quot;</b></dt> 
<dd>Configures the default hotplug script used by virtual network devices. <p>The old <b>vifscript</b> option is deprecated and should not be used.</p> <p>Default: &quot;/etc/xen/scripts/vif-bridge&quot;</p> </dd> 
<dt><b>vif.default.bridge=&quot;NAME&quot;</b></dt> 
<dd>Configures the default bridge to set for virtual network devices. <p>The old <b>defaultbridge</b> option is deprecated and should not be used.</p> <p>Default: &quot;xenbr0&quot;</p> </dd> 
<dt><b>vif.default.backend=&quot;NAME&quot;</b></dt> 
<dd>Configures the default backend to set for virtual network devices. <p>Default: 0</p> </dd> 
<dt><b>vif.default.gatewaydev=&quot;NAME&quot;</b></dt> 
<dd>Configures the default gateway device to set for virtual network devices. <p>Default: &quot;None&quot;</p> </dd> 
<dt><b>remus.default.netbufscript=&quot;PATH&quot;</b></dt> 
<dd>Configures the default script used by Remus to setup network buffering. <p>Default: &quot;/etc/xen/scripts/remus-netbuf-setup&quot;</p> </dd> 
<dt><b>colo.default.proxyscript=&quot;PATH&quot;</b></dt> 
<dd>Configures the default script used by COLO to setup colo-proxy. <p>Default: &quot;/etc/xen/scripts/colo-proxy-setup&quot;</p> </dd> 
<dt><b>output_format=&quot;json|sxp&quot;</b></dt> 
<dd>Configures the default output format used by xl when printing &quot;machine readable&quot; information. The default is to use the &quot;JSON&quot; &lt;https://www.json.org/&gt; syntax. However for compatibility with the previous &quot;xm&quot; toolstack this can be configured to use the old &quot;SXP&quot; (S-Expression-like) syntax instead. <p>Default: &quot;json&quot;</p> </dd> 
<dt><b>blkdev_start=&quot;NAME&quot;</b></dt> 
<dd>Configures the name of the first block device to be used for temporary block device allocations by the toolstack. The default choice is &quot;xvda&quot;.</dd> 
<dt><b>claim_mode=BOOLEAN</b></dt> 
<dd>If this option is enabled then when a guest is created there will be an guarantee that there is memory available for the guest. The self-balloon mechanism can deflate/inflate the balloon quickly and the amount of free memory (which &quot;xl info&quot; can show) is stale the moment it is printed. When claim is enabled a reservation for the amount of memory (see 'memory' in <b>xl.conf</b>(5)) is set, which is then reduced as the domain's memory is populated and eventually reaches zero. The free memory in &quot;xl info&quot; is the combination of the hypervisor's free heap memory minus the outstanding claims value. <p>If the reservation cannot be meet the guest creation fails immediately instead of taking seconds/minutes (depending on the size of the guest) while the guest is populated.</p> <p>Default: 1</p> </dd>
</dl> <dl> 
<dt>0</dt> 
<dd>No claim is made. Memory population during guest creation will be attempted as normal and may fail due to memory exhaustion.</dd> 
<dt>1</dt> 
<dd>Free memory as reported by the hypervisor is used for calculating whether there is enough memory free to launch a guest. This guarantees immediate feedback whether the guest can be launched due to memory exhaustion (which can take a long time to find out if launching massively huge guests).</dd>
</dl> 
<dl> 
<dt><b>vm.cpumask</b>=&quot;CPULIST&quot;</dt> 
 
<dt><b>vm.hvm.cpumask</b>=&quot;CPULIST&quot;</dt> 
 
<dt><b>vm.pv.cpumask</b>=&quot;CPULIST&quot;</dt> 
<dd>Global masks that are applied when creating guests and pinning vcpus to indicate which cpus they are allowed to run on. Specifically, &quot;vm.cpumask&quot; applies to all guest types, &quot;vm.hvm.cpumask&quot; applies to both HVM and PVH guests and &quot;vm.pv.cpumask&quot; applies to PV guests. <p>The hard affinity of guest's vcpus are logical-AND'ed with respective masks. If the resulting affinity mask is empty, operation will fail.</p> <p>Use --ignore-global-affinity-masks to skip applying global masks.</p> <p>The default value for these masks are all 1's, i.e. all cpus are allowed.</p> <p>Due to bug(s), these options may not interact well with other options concerning CPU affinity. One example is CPU pools. Users should always double check that the required affinity has taken effect.</p> </dd> 
<dt><b>bootloader_restrict=BOOLEAN</b></dt> 
<dd>System wide default for whether the bootloader should be run in a restricted environment. See <b>xl.cfg</b>(5) <b>bootloader_restrict</b> for more information on how to setup and use the option.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-xl/">xl</a></b>(1)</dt> 
 
<dt><b>xl.cfg</b>(5)</dt> 
 
<dt>https://www.json.org/</dt> 

</dl>
