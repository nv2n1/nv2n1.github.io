---
title: "stasadm(1)"
name: "stasadm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stasadm/"
description: "stasadm – STorage Appliance Services admin functions"
---

<p>stasadm – STorage Appliance Services admin functions</p> <h2>SYNOPSIS</h2>
<pre><code>stasadm [OPTIONS...] {COMMAND} [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>stasadm</b> is used to configure nvme-stas. The configuration is saved to /etc/stas/sys.conf.</p>
<p>Although nvme-stas' configuration is saved to /etc/stas/sys.conf, it's still possible to interoperate with the configuration of <b>nvme-cli</b> and <b>libnvme</b>. nvme-stas allows one to save individual parameters such as the Host NQN and ID outside of /etc/stas/sys.conf. This allows, for example, using the same default Host NQN and ID defined by <b>nvme-cli</b> and <b>libnvme</b> in /etc/nvme/hostnqn and /etc/nvme/hostid respectively. To tell nvme-stas that you want to use the those files, simply use <b>stasadm</b>'s <b>--file=FILE</b> option.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>hostnqn</b></p>
<p>Generate the Host NQN. This is typically used as a post installation step to generate /etc/nvme/hostnqn.</p><p>The NVMe base specifications says: “An NQN is permanent for the lifetime of the host”. For this reason, the host NQN should only be generated if /etc/nvme/hostnqn does not exist already.</p> <p><b>hostid</b></p>
<p>Generate the Host ID. This is typically used as a post installation step to generate /etc/nvme/hostid.</p><p>Although not explicitly specified in the NVMe specifications, the Host ID, like the Host NQN, should be permanent for the lifetime of the host. Only generate the Host ID if /etc/nvme/hostid does not exist.</p> <p><b>set-symname [SYMNAME]</b></p>
<p>Set the host symbolic name.</p><p>The symbolic name is an optional parameter that can be used for explicit registration with a discovery controller.</p> <p><b>clear-symname</b></p>
<p>Clear the host symbolic name.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help text and exit.</p>
<p><b>--version</b></p>
<p>Print the version string and exit.</p>
<p><b>-fFILE</b>, <b>--file=FILE</b></p>
<p>By default, <b>hostnqn</b> and <b>hostid</b> save the values to /etc/stas/sys.conf. This option allows saving to a separate file.</p><p>Traditionally, <b>nvme-cli</b> and <b>libnvme</b> retrieve the default Host NQN and ID from /etc/nvme/hostnqn and /etc/nvme/hostid respectively. The <b>--file=FILE</b> option can be used to tell nvme-stas that it should use those same configuration files.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned; otherwise, a non-zero failure code is returned.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Generate /etc/nvme/hostnqn</b></p>
 <pre>$ stasadm hostnqn --file /etc/nvme/hostnqn</pre> <p><b>Example 2. Generate /etc/nvme/hostid</b></p>
 <pre>$ stasadm hostid -f /etc/nvme/hostid</pre> <p><b>Example 3. Configure the host's symbolic name</b></p>
 <pre>$ stasadm set-symname LukeSkywalker</pre> <h2>SEE ALSO</h2>
<p><b>nvme-stas</b>(7)</p>
