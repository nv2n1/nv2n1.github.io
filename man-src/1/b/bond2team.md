---

title: "bond2team(1)"
name: "bond2team"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bond2team/"
description: "bond2team – Converts bonding configuration to team"
---

<p>bond2team – Converts bonding configuration to team</p> <h2>SYNOPSIS</h2>
<pre><code>bond2team [options]</code></pre><h2>DESCRIPTION</h2>
<p>bond2team is a tool to convert bonding options to team trying as much as possible to keep the original functionality.</p>
<p>The resulting files are saved in a temporary directory using ifcfg style by default. In the case of converting an ifcfg file, it translates the bonding options to team, preserving all other options. In that case, it converts the respective slave ifcfg files to team port, preserving all their other options too. In case of converting from given bonding options in the command line, the tool can use the specified ports as team ports.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--master &lt;interface&gt;</b></dt> 
<dd>Specify the interface name or ifcfg file to convert. If the interface name is specified, the tool will look at /etc/sysconfig/network-scripts/ for the respective ifcfg file.</dd> 
<dt><b>--rename &lt;interface&gt;</b></dt> 
<dd>This is a convenient option to replace the original interface name by the specified name. For instance, if --master specifies bond0, it is possible to use --rename team0 to change the final interface name to team0.</dd> 
<dt><b>--ifcfg</b></dt> 
<dd>Set the output format to ifcfg config style. [default]</dd> 
<dt><b>--json</b></dt> 
<dd>Set the output format to JSON style. See <b><a href="/docs/linux/man/5-teamd-conf/">teamd.conf</a></b>(5) for further details.</dd> 
<dt><b>--bonding_opts '&lt;bonding options&gt;'</b></dt> 
<dd>Specify the bonding options to be converted instead of reading them from the ifcfg file.</dd> 
<dt><b>--port &lt;interface&gt;</b></dt> 
<dd>Set the specified interface as a team port.</dd> 
<dt><b>--configdir &lt;directory&gt;</b></dt> 
<dd>Change the ifcfg configuration path from /etc/sysconfig/network-scripts to the specified &lt;directory&gt;.</dd> 
<dt><b>--outputdir &lt;directory&gt;</b></dt> 
<dd>Set the output directory to &lt;directory&gt;.</dd> 
<dt><b>--stdout</b></dt> 
<dd>Print the result to the screen instead of writing to files.</dd> 
<dt><b>--debug</b></dt> 
<dd>Increase the debugging level.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Disallow any messages to be printed to console.</dd> 
<dt><b>--version</b></dt> 
<dd>Print tool version to console and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print help text to console and exit.</dd> 
<dt><b>--examples</b></dt> 
<dd>Print common usage examples to console and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To convert the current 'bond0' ifcfg configuration to team ifcfg:</p>
<dl> 
<dt># bond2team --master bond0</dt> 

</dl>
<p>To convert the current 'bond0' ifcfg configuration to team ifcfg renaming the interface name to 'team0'. <b>Caution</b> : firewall rules, alias interfaces, etc., that might be tied to the original interface name can break after the renaming because the tool will only change the ifcfg file, nothing else.</p>

<pre># bond2team --master bond0 --rename team0</pre>
<p>To convert given bonding parameters with ports without any ifcfg:</p>

<pre># bond2team --bonding_opts 'mode=1 miimon=500 primary=eth1 primary_reselect=0' --port eth1 --port eth2 --port eth3 --port eth4</pre>
<p>For more examples, see the option <b>--examples.</b></p> <h2>CAVEATS</h2>
<p>The tool will not convert any other configuration which might be tied to the current setup. For instance, firewall rules, alias interfaces, bridges, and so on.</p> <h2>AUTHOR</h2>
<p>Flavio Leitner is the original author of the tool. Jiri Pirko is the original author and current maintainer of libteam.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-teamd/">teamd</a></b>(8), <b><a href="/docs/linux/man/8-teamdctl/">teamdctl</a></b>(8), <b><a href="/docs/linux/man/5-teamd-conf/">teamd.conf</a></b>(5), <b><a href="/docs/linux/man/8-teamnl/">teamnl</a></b>(8)</p>
