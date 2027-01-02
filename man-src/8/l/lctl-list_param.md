---
title: "lctl-list_param(8)"
name: "lctl-list_param"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-list_param/"
description: "lctl-list_param – list configuration parameter names"
---

<p>lctl-list_param – list configuration parameter names</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl list_param</code></td> <td>[<b>--dshbak</b>|<b>-b</b>] [<b>--color</b>|<b>-c</b>] [<b>--dir-only</b>|<b>-D</b>] [<b>--classify</b>|<b>-F</b>] [<b>--links</b>|<b>-l</b>] [<b>--no-links</b>|<b>-L</b>] [<b>--merge</b>|<b>-m</b>] [<b>--no-merge</b>|<b>-M</b>] [<b>--module</b>|<b>-o</b>] [<b>--path</b>|<b>-p</b>] [<b>--readable</b>|<b>-r</b>] [<b>--recursive</b>|<b>-R</b>] [<b>--tunable</b>|<b>-t</b>] [<b>--writeable</b>|<b>-w</b>] <i>PARAM_PATH1</i> [<i>PARAM_PATH2</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>List the Lustre or LNet parameter name(s) matching <i>param_search</i>. The parameter name(s) may contain wildcards using <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) pathname patterns.</p> <h2>OPTIONS</h2>
<p>The various options supported by <b>lctl</b>list_param are listed and explained below:</p>
<dl> 
<dt><b>-b</b>, <b>--dshbak</b></dt> 
<dd>Aggregate parameters with wildcards whenever a device number appears in the parameter name. By default --merge is enabled with this option to merge the simplified names. Specify --no-merge if you want the parameter names with wildcards but do not want them to be merged.</dd> 
<dt><b>-c</b>, <b>--color=auto|always|never</b></dt> 
<dd>Use one of auto|always|never as the rule of when to apply color. The default is auto which will display color only when the output is a terminal.</dd> 
<dt><b>-D</b>, <b>--dir-only</b></dt> 
<dd>Only list directories.</dd> 
<dt><b>-F</b>, <b>--classify</b></dt> 
<dd>Append '/', '@' or '=' for dirs, symlinks and writeable files, respectively.</dd> 
<dt><b>-l</b>, <b>--links</b></dt> 
<dd>Follow symlinks while searching for parameters. (enabled by default)</dd> 
<dt><b>-L</b>, <b>--no-links</b></dt> 
<dd>Do not follow symlinks while searching for parameters.</dd> 
<dt><b>-m</b>, <b>--merge</b></dt> 
<dd>Merge all parameters that have the same name such that only one will be shown. Enabled by default.</dd> 
<dt><b>-M</b>, <b>--no-merge</b></dt> 
<dd>Do not merge parameters. All parameters will be shown, regardless if they are have the same name or not. Duplicate parameters will be printed in yellow.</dd> 
<dt><b>-o</b>, <b>--module</b></dt> 
<dd>Include modules params in the parameter search path, meaning that matching module parameters will be shown along side with Lustre parameters.</dd> 
<dt><b>-p</b>, <b>--path</b></dt> 
<dd>Print the parameter path instead of the parameter name.</dd> 
<dt><b>-r</b>, <b>--readable</b></dt> 
<dd>Print only parameters that have read permission. Can be used with [<b>-w</b>|<b>--writable</b>] to print parameters that are both readable and writable.</dd> 
<dt><b>-R</b>, <b>--recursive</b></dt> 
<dd>Recursively list all parameters under the specified parameter search string. If <i>param_search</i> is unspecified, all the parameters will be shown.</dd> 
<dt><b>-t</b>, <b>--tunable</b></dt> 
<dd>Print only tunable parameters. This avoids printing directories and all parameters containing any of the following: <br/> <b>console</b>|<b>debug_</b>|<b>fail_</b>|<b>force</b>|<b>import</b>|<b>nis</b>|<b>panic_</b>|<b>srpc_sepol</b>|<b>stats</b>|<b>target_obd</b></dd> 
<dt><b>-w</b>, <b>--writable</b></dt> 
<dd>Print only parameters that have write permission. Can be used with [<b>-r</b>|<b>--readable</b>] to print parameters that are both readable and writable.</dd>
</dl> <h2>BASH COMPLETION</h2>
<p>This command supports <b>bash-completion</b>(1) for tab completion of parameter names available on the local node, with suitable shell and package installation. This can greatly simplify finding which parameters are available, instead of running <b>lctl-list_param</b>(8) repeatedly. To list long options (more descriptive and easily understood) type '<b>--TAB</b>', and to list short options type '<b>-TAB</b>'.</p> <h2>EXAMPLES</h2>
<p>Use wildcards to obtain all matching parameters:</p> <pre><b># lctl list_param ost.*</b>
ost.OSS
ost.num_refs
</pre> <p>Show the file type with <b>-F</b>, this can be useful in combination with <b>grep</b> to find certain types of parameters:</p> <pre><b># lctl list_param -F ost.* debug</b>
ost.OSS/
ost.num_refs
debug=
</pre> <p>Since there are multiple location that hold paramters, use <b>-p</b> to get the full filepath for more efficient use by external mornitoring tools:</p> <pre><b># lctl list_param -p ost.*</b>
/sys/fs/lustre/ost/OSS
/sys/fs/lustre/ost/num_refs
</pre> <p>Search recursively through the directory tree with <b>-R</b> to get the full list of both directories and parameters in the tree:</p> <pre><b># lctl list_param -R mdt</b>
mdt
mdt.lustre-MDT0000
mdt.lustre-MDT0000.capa
mdt.lustre-MDT0000.capa_count
mdt.lustre-MDT0000.capa_key_timeout
mdt.lustre-MDT0000.capa_timeout
mdt.lustre-MDT0000.commit_on_sharing
mdt.lustre-MDT0000.evict_client
<b>...</b>
</pre> <p>To avoid following symlinks which can lead to duplicate output use <b>--no-links</b>. Note that <i>mgs.MGS.osd</i> is a symlink to <i>../../ost-ldiskfs/lustre-MDT0000:</i></p> <pre><b># lctl list_param -L -R mgs.MGS</b>
<b>...</b>
mgs.MGS.mgs.timeouts
mgs.MGS.mntdev
mgs.MGS.num_exports
mgs.MGS.uuid
mgs.MGS.filesystems
mgs.MGS.gss
<b>...</b>
</pre><p>Compare this to the same command with --links enabled:</p><pre><b># lctl list_param -l -R mgs.MGS</b>
<b>...</b>
mgs.MGS.mgs.timeouts
mgs.MGS.mntdev
mgs.MGS.num_exports
mgs.MGS.osd
mgs.MGS.osd.auto_scrub
<b>...</b>
mgs.MGS.osd.quota_slave_md.root_prj_enable
mgs.MGS.osd.quota_slave_md.timeout
mgs.MGS.uuid
mgs.MGS.filesystems
mgs.MGS.gss
<b>...</b>
</pre> <p>To get a full list of tunable parameters on the filesystem combine -t with -wr:</p> <pre><b># lctl list_param -R -L -t -wr ost.OSS.ost_seq</b>
ost.OSS.ost_seq.high_priority_ratio
ost.OSS.ost_seq.threads_max
ost.OSS.ost_seq.threads_min
ost.OSS.ost_seq.nrs_crrn_quantum
ost.OSS.ost_seq.nrs_delay_max
ost.OSS.ost_seq.nrs_delay_min
ost.OSS.ost_seq.nrs_delay_pct
ost.OSS.ost_seq.nrs_policies
ost.OSS.ost_seq.nrs_tbf_rule
ost.OSS.ost_seq.req_buffer_history_max
ost.OSS.ost_seq.req_buffers_max
</pre> <p>Using --merge will collapse copies of the same parameter if they have the exact same name. Multiple copies are often caused by symlinks pointing to the same directory that has already been searched. To show all parameters:</p> <pre><b># lctl list_param -R --no-merge osp.lustre-OST0000-osc-MDT0000</b>
osp.lustre-OST0000-osc-MDT0000
<i>osp.lustre-OST0000-osc-MDT0000 &lt;- symlink</i>
osp.lustre-OST0000-osc-MDT0000.active
osp.lustre-OST0000-osc-MDT0000.active
osp.lustre-OST0000-osc-MDT0000.blocksize
osp.lustre-OST0000-osc-MDT0000.blocksize
<b>...</b></pre>
<pre><b># lctl list_param -R --merge osp.lustre-OST0000-osc-MDT0000</b>
osp.lustre-OST0000-osc-MDT0000
osp.lustre-OST0000-osc-MDT0000.active
osp.lustre-OST0000-osc-MDT0000.blocksize
osp.lustre-OST0000-osc-MDT0000.create_count
<b>...</b>
</pre> <p>Use --dshbak will collapse multiple OSTs and MDTs so params are easier to read:</p> <pre><b># lctl list_param -R osp.*</b>
osp.lustre-OST0000-osc-MDT0000.active
osp.lustre-OST0000-osc-MDT0000.blocksize
osp.lustre-OST0000-osc-MDT0000.create_count
osp.lustre-OST0000-osc-MDT0000.destroys_in_flight
<b>...</b>
osp.lustre-OST0001-osc-MDT0000.active
osp.lustre-OST0001-osc-MDT0000.blocksize
osp.lustre-OST0001-osc-MDT0000.create_count
osp.lustre-OST0001-osc-MDT0000.destroys_in_flight
<b>...</b></pre>
<pre><b># lctl list_param -R --dshbak osp.*</b>
osp.lustre-OST*-osc-MDT*.active
osp.lustre-OST*-osc-MDT*.blocksize
osp.lustre-OST*-osc-MDT*.create_count
osp.lustre-OST*-osc-MDT*.destroys_in_flight
<b>...</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl list_param</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b>lustre</b>(7), <b>lctl-find_param</b>(8), <b>lctl-get_param</b>(8), <b>lctl-help_param</b>(8), <b>lctl-set_param</b>(8)</p>
