---
title: "lctl-get_param(8)"
name: "lctl-get_param"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-get_param/"
description: "lctl-get_param – retrieve configuration parameters"
---

<p>lctl-get_param – retrieve configuration parameters</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl get_param</code></td> <td>[<b>--dshbak</b>|<b>-b</b>] [<b>--color</b>|<b>-c</b>] [<b>--classify</b>|<b>-F</b>] [<b>--header</b>|<b>-H</b>] [<b>--links</b>|<b>-l</b>] [<b>--no-links</b>|<b>-L</b>] [<b>--merge</b>|<b>-m</b>] [<b>--no-merge</b>|<b>-M</b>] [<b>--no-name</b>|<b>-n</b>] [<b>--only-name</b>|<b>-N</b>] <b>[</b>--module<b>|</b>-o<b>]</b> [<b>--path</b>|<b>-p</b>] [<b>--readable</b>|<b>-r</b>] [<b>--recursive</b>|<b>-R</b>] [<b>--tunable</b>|<b>-t</b>] [<b>--writable</b>|<b>-w</b>] [<b>--yaml</b>|<b>-y</b>] <i>PARAM_PATH1</i> [<i>PARAM_PATH2</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Get the value of the named Lustre or LNet <i>PARAMETER</i> on the local node. Parameter names consist of one or more components, separated by a '.' (period). Each component may be specified by plain text or by a wildcard in the <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) format. When wildcards are used, more than one parameter may match and be returned. Parameters are often, but not always, of the form <i>obd_name</i>.<i>obd_instance</i>.<i>parameter_name</i>, where <i>obd_name</i> is one of the OBD object types, like <b>ldlm</b>, <b>llite</b>, <b>lmv</b>, <b>lov</b>, <b>mdc</b>, <b>osc</b>, etc., and <i>obd_instance</i> is the name of a Lustre device, like <b>testfs-OST0000</b>, but may be a specific component, or contain wildcards to match some or all devices on the node. Many parameters are readable as a regular user, though some of them are accessible only by the root user for security or implementation reasons. Parameters that match a directory will be shown in blue and symlinks will be shown in cyan.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--dshbak</b></dt> 
<dd>Aggregate parameters with wildcards whenever a device number appears in the parameter name. By default --merge is enabled with this option to merge the simplified names. Specify --no-merge if you want the parameter names with wildcards but do not want them to be merged. See <b>lctl-list_param</b>(8) for examples.</dd> 
<dt><b>-c</b>, <b>--color=auto|always|never</b></dt> 
<dd>Use one of auto|always|never as the rule of when to apply color. The default is auto which will display color only when the output is to a terminal. The NO_COLOR environment variable is supported.</dd> 
<dt><b>-F</b>, <b>--classify</b></dt> 
<dd>Append a '/', '@', or '=' suffix for directories, symlinks, and writeable parameters, respectively. <b>lctl get_param -NF</b> is equivalent to <b>lctl list_param -F</b>.</dd> 
<dt><b>-H</b>, <b>--header</b></dt> 
<dd>Prefix each parameter value line with the parameter name, as a header. It also print a line for empty values. It could be useful when wildcards are used and filtering the output.</dd> 
<dt><b>-l</b>, <b>--links</b></dt> 
<dd>Follow symlinks while searching for parameters. (enabled by default)</dd> 
<dt><b>-L</b>, <b>--no-links</b></dt> 
<dd>Do not follow symlinks while searching for parameters.</dd> 
<dt><b>-n</b>, <b>--no-name</b></dt> 
<dd>Print only the parameter value and not parameter name. This may be confusing if multiple parameter names are specified, as the parameters are not identified, and may not be returned in the order that they are specified.</dd> 
<dt><b>-m</b>, <b>--merge</b></dt> 
<dd>Merge all parameters that have the same name and value such that only the first one will be shown. Parameters with the same name but different values have the difference highlighted in red.</dd> 
<dt><b>-M</b>, <b>--no-merge</b></dt> 
<dd>Do not merge parameters. All parameters will be shown, regardless if they are have the same name and value or not. Duplicate parameters will be printed in yellow, if the values are different the difference will be highlighted in red.</dd> 
<dt><b>-N</b>, <b>--only-name</b></dt> 
<dd>Print only matched parameter names and not the values. This is especially useful when using patterns. This option is equivalent to</dd> 
<dt><b>-o</b>, <b>--module</b></dt> 
<dd>Include modules params in the parameter search path, meaning that matching module parameters will be shown along side with Lustre parameters.</dd> 
<dt><b>-p</b>, <b>--path</b></dt> 
<dd>Print the parameter path instead of the parameter name.</dd> 
<dt><b>-r</b>, <b>--readable</b></dt> 
<dd>Print only parameters that are have read permission. Can be used with [<b>-w</b>|<b>--writable</b>] to print parameters that are both readable and writable.</dd> 
<dt><b>-R</b>, <b>--recursive</b></dt> 
<dd>Recursively show all of the parameter names below the specified name.</dd> 
<dt><b>-t</b>, <b>--tunable</b></dt> 
<dd>Print only tunable parameters. This avoids all parameters containing any of the following: <br/> <b>console</b>|<b>debug_</b>|<b>fail_</b>|<b>force</b>|<b>import</b>|<b>nis</b>|<b>panic_</b>|<b>srpc_sepol</b>|<b>stats</b>|<b>target_obd</b></dd> 
<dt><b>-w</b>, <b>--writable</b></dt> 
<dd>Print only parameters that are have write permission. Can be used with [<b>-r</b>|<b>--readable</b>] to print parameters that are both readable and writable.</dd> 
<dt><b>-y</b>, <b>--yaml</b></dt> 
<dd>Some paramters can be presented in a YAML format but are not by default. This will format the parameter data in YAML. If the YAML provides a source: field it can be suppressed with the -n option.</dd>
</dl> <h2>BASH COMPLETION</h2>
<p>This command supports <b>bash-completion</b>(1) for tab completion of parameter names available on the local node, with suitable shell and package installation. This can greatly simplify finding which parameters are available, instead of running <b>lctl-list_param</b>(8) repeatedly. To list long options (more descriptive and easily understood) type '<b>--TAB</b>', and to list short options type '<b>-TAB</b>'.</p> <h2>EXAMPLES</h2>
<p>Use wildcards to obtain all matching parameters:</p> <pre><b># lctl get_param osc.*.max_pages_per_rpc</b>
osc.myth-OST0000-osc-ffff8803c9c0f000.max_pages_per_rpc=1024
osc.myth-OST0001-osc-ffff8803c9c0f000.max_pages_per_rpc=1024
osc.testfs-OST0000-osc-ffff8803c9c0f000.max_pages_per_rpc=1024
osc.testfs-OST0001-osc-ffff8803c9c0f000.max_pages_per_rpc=1024
osc.testfs-OST0002-osc-ffff8803c9c0f000.max_pages_per_rpc=1024</pre>
<pre><b># lctl get_param {mdc,osc}.testfs-*.max_rpcs_in_flight</b>
mdc.testfs-MDT0000-mdc-ffff8803c9c0f000.max_rpcs_in_flight=16
osc.testfs-OST0000-osc-ffff8803c9c0f000.max_rpcs_in_flight=8
osc.testfs-OST0001-osc-ffff8803c9c0f000.max_rpcs_in_flight=8
osc.testfs-OST0002-osc-ffff8803c9c0f000.max_rpcs_in_flight=8
</pre> <p>Use -n to obtain output that can be pipped into further commands:</p> <pre><b># lctl get_param -n debug</b>
super warning dlmtrace error emerg rpctrace vfstrace config console</pre>
<pre><b># lctl get_param -n devices</b>
0 UP osd-ldiskfs MGS-osd MGS-osd_UUID 4
</pre> <p>Some parameters can be shown in a YAML format but require the <b>-y</b> option to do so:</p> <pre><b># lctl get_param -y devices</b>
devices:
- index: 0
  status: UP
  type: osd-ldiskfs
  name: MGS-osd
  uuid: MGS-osd_UUID
  refcount: 4
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl get_param</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl</b>(8), <b>lctl-find_param</b>(8), <b>lctl-help_param</b>(8), <b>lctl-list_param</b>(8), <b>lctl-set_param</b>(8)</p>
