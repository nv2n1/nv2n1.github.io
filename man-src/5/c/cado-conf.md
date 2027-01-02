---
title: "cado.conf(5)"
name: "cado-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cado-conf/"
description: "cado.conf – Capability Ambient DO: configuration file"
---

<p>cado.conf – Capability Ambient DO: configuration file</p>
 <h2>DESCRIPTION</h2>
<p>The <b>/etc/cado.conf</b> file is used to configure which ambient cabalities can be provided by <b>cado</b> to users. <b>cado</b> uses the capability cap_dac_read_search to access <b>/etc/cado.conf</b>, so this configuration does not need to be readable by users.</p>
<p>All lines beginning with the sign '#' are comments.</p>
<p>Non-comment lines have the following syntax</p>
<pre>       <i>list_of_capabilities</i><b>:</b><i> list_of_users_and_groups</i></pre><p>or</p><pre>       <i>list_of_capabilities</i><b>:</b><i> list_of_users_and_groups</i><b>:</b> <i>list_of_auth_commands</i></pre>
<p>Both <i>list_of_capabilities</i> and <i>list_of_users_and_groups</i> are comma separated lists of identifiers.</p>
<p>Items of <i>list_of_capabilities</i> are capability names or capability masks (exadecimal numbers). For brevity, the <b>cap_</b> prefix of capability names can be omitted (e.g. <b>net_admin</b> and <b>cap_net_admin</b> have the same meaning).</p>
<p>Items of <i>list_of_users_and_groups</i> are usernames or groupnames (groupnames must be prefexed by '@').</p>
<p><i>list_of_auth_commands</i> is a command or a list of commands separated by semicolon (;). If present, cado runs all the sequence of commands it grants the capabilities as defined in the current line only if all return zero as their exit status.</p>
<p>Example of <b>cado.conf</b> file:</p>

<pre>	# Capability Ambient DO configuration file
	# cado.conf
	
	net_admin: @netadmin,renzo: /usr/bin/logger cado net_admin $USER; /bin/echo OK
	net_admin: @privatenet: /usr/local/lib/cado_autorize_privatenet
	net_admin,net_bind_service,net_raw,net_broadcast: @vxvdex
	cap_kill: renzo</pre>
<p>In this example the renzo's processes can be granted (by <b>cado</b>) cap_net_admin and cap_kill. cap_net_admin can be acquired by processes owned by users belonging to the netadmin group. Users in vxvdex can provide their processes with a subset of cap_net_admin, cap_net_bind_service, cap_net_raw and cap_net_broadcast</p>
 <h2>SEE ALSO</h2>
<p><b>cado</b>(1), <b>caprint</b>(1), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
