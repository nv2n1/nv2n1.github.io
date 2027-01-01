---
title: "sge_hostnameutils(1)"
name: "sge_hostnameutils"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sge_hostnameutils/"
description: "gethostname, gethostbyname, gethostbyaddr, getservbyname – get local host information"
---

<p>gethostname, gethostbyname, gethostbyaddr, getservbyname – get local host information</p> <h2>SYNTAX</h2>
<p><b>$SGE_ROOT/utilbin/$ARCH/gethostname </b>[<b>-help</b>|<b>-name</b>|<b>-aname</b>|<b>-all</b>]</p>
<p><b>$SGE_ROOT/utilbin/$ARCH/gethostbyname </b>[<b>-help</b>|<b>-name</b>|<b>-aname</b>|<b>-all</b>] <i>name</i></p>
<p><b>$SGE_ROOT/utilbin/$ARCH/gethostbyaddr </b>[<b>-help</b>|<b>-name</b>|<b>-aname</b>|<b>-all</b>] <i>ip</i></p>
<p><b>$SGE_ROOT/utilbin/$ARCH/getservbyname </b>[<b>-help</b>|<b>-number</b>] <i>service</i></p> <h2>DESCRIPTION</h2>
<p><i>gethostname</i> and <i>gethostbyname</i> are used to get the local resolved host name. <i>gethostbyaddr</i> is used to get the hostname of a specified IP address (dotted decimal notation). <i>getservbyname</i> can be used to get the configured port number of a service (e.g. from /etc/services).</p>
<p>The hostname utils are primarily used by the Grid Engine installation scripts. <i>gethostname</i> , <i>gethostbyname</i> and <i>gethostbyaddr</i> called without any option will print out the hostname, all specified aliases, and the IP address of the locally resolved hostname. Calling <i>getservbyname</i> without any option will print out the full service entry.</p> <h2>OPTIONS</h2> <h3><b>-help</b></h3>
<p>Prints a list of all options.</p> <h3><b>-name</b></h3>
<p>This option only reports the primary name of the host.</p> <h3><b>-aname</b></h3>
<p>If this option is set, the Grid Engine host alias file is used for host name resolving. It is necessary to set the environment variable SGE_ROOT and, if more than one cell is defined, also SGE_CELL.</p>
<p>This option will print out the Grid Engine host name.</p> <h3><b>-all</b></h3>
<p>By using the <b>-all</b> option all available host information will be printed. This information includes the host name, the Grid Engine host name, all host aliases, and the IP address of the host.</p> <h3><b>-number</b></h3>
<p>This option will print out the port number of the specified service name.</p> <h3><b>&lt;name&gt;</b></h3>
<p>The host name for which the information is requested.</p> <h3><b>&lt;ip&gt;</b></h3>
<p>The IP address (dotted decimal notation) for which the information is requested.</p> <h3><b>&lt;service&gt;</b></h3>
<p>The service name for which the information is requested (e.g. ftp, sge_qmaster or sge_execd).</p> <h2>EXAMPLES</h2>
<p>The following example shows how to get the port number of the FTP service:</p>
 <pre>&gt;/opt/sge/default/lx-amd64/getservbyname -number ftp
21</pre> <p>The next example shows the output of <b>gethostname -all</b> when the host alias file contains this line:</p>
<p>gridmaster extern_name extern_name.mydomain</p>
<p>The local host resolving must also provide the alias name &quot;gridmaster&quot;. Each Grid Engine host that wants to use the cluster must be able to resolve the host name &quot;gridmaster&quot;.</p>
<p>To setup an alias name, edit your /etc/hosts file or modify your NIS setup to provide the alias for the NIS clients.</p>
<p>The host alias file must be readable from each host (use e.g. NFS shared file location).</p>
 <pre>&gt;/opt/sge/default/lx-amd64/gethostname -all
Hostname: extern_name.mydomain
SGE name: gridmaster
Aliases:  loghost gridmaster
Host Address(es): 192.168.143.99</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-host_aliases/">host_aliases</a></i>(5),</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
