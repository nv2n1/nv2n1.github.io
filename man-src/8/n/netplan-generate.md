---
title: "netplan-generate(8)"
name: "netplan-generate"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-generate/"
description: "netplan-generate – generate back-end configuration from Netplan YAML files"
---

<p>netplan-generate – generate back-end configuration from Netplan YAML files</p> <h2>SYNOPSIS</h2>
<p>netplan [--debug] generate -h|--help</p><p>netplan [--debug] generate [--root-dir ROOT_DIR] [--mapping MAPPING]</p><h2>DESCRIPTION</h2>
<p><b></b><b>netplan generate</b><b></b> converts Netplan YAML into configuration files understood by the back ends (<b></b><b>systemd-networkd</b><b></b>(8) or <b></b><b>NetworkManager</b><b></b>(8)). It <i>does not</i> apply the generated configuration.</p>
<p>You will not normally need to run this directly as it is run by <b></b><b>netplan apply</b><b></b>, <b></b><b>netplan try</b><b></b>, or at boot.</p>
<p>Only if executed during the systemd initializing phase (i.e. &quot;Early boot, before basic.target is reached&quot;), will it attempt to start/apply the newly created service units. **Requires feature: generate-just-in-time**</p>
<p>When called as a <a href="/docs/linux/man/7-systemd-generator/">systemd.generator</a>(7), all the parsing and validation errors will be ignored by default. If network definitions are skipped due to parsing errors, they might be incomplete. That means that the back end configuration emitted might not be fully valid.</p>
<p>For details of the configuration file format, see <b></b><b>netplan</b><b></b>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print basic help.</dd> 
<dt>--debug</dt> 
<dd>Print debugging output during the process.</dd> 
<dt>--root-dir <i></i><i>ROOT_DIR</i><i></i></dt> 
<dd>Instead of looking in /{lib,etc,run}/netplan, look in /ROOT_DIR/{lib,etc,run}/netplan.</dd> 
<dt>--mapping <i></i><i>MAPPING</i><i></i></dt> 
<dd>Instead of generating output files, parse the configuration files and print some internal information about the device specified in <i></i><i>MAPPING</i><i></i>.</dd>
</dl> <h2>HANDLING MULTIPLE FILES</h2>
<p>There are 3 locations that <b></b><b>netplan generate</b><b></b> considers:</p>
<ul> <li>/lib/netplan/*.yaml</li> <li>/etc/netplan/*.yaml</li> <li>/run/netplan/*.yaml</li>
</ul>
<p>If there are multiple files with exactly the same name, then only one will be read. A file in /run/netplan will shadow (completely replace) a file with the same name in /etc/netplan. A file in /etc/netplan will itself shadow a file in /lib/netplan.</p>
<p>Or, in other words, /run/netplan is top priority, then /etc/netplan, with /lib/netplan having the lowest priority.</p>
<p>If there are files with different names, then they are considered in lexicographical order - regardless of the directory they are in. Later files add to or override earlier files. For example, /run/netplan/10-xyz.yaml would be updated by /lib/netplan/20-abc.yaml.</p>
<p>If you have two files with the same key/setting, the following rules apply:</p>
<ul> <li>If the values are YAML boolean or scalar values (numbers and strings) the old value is overwritten by the new value.</li> <li>If the values are sequences, the sequences are concatenated - the new values are appended to the old list.</li> <li>If the values are mappings, Netplan will examine the elements of the mappings in turn using these rules.</li>
</ul> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-apply</b><b></b>(8), <b></b><b>netplan-try</b><b></b>(8), <b></b><b>systemd-networkd</b><b></b>(8), <b></b><b>NetworkManager</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Daniel Axtens (<a href="mailto:daniel.axtens@canonical.com">daniel.axtens@canonical.com</a>).</p>
