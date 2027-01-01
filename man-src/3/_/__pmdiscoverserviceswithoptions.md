---
title: "__pmDiscoverServicesWithOptions(3)"
name: "__pmdiscoverserviceswithoptions"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmdiscoverserviceswithoptions/"
description: "pmDiscoverServices, __pmDiscoverServicesWithOptions – discover PCP services on the network"
---

<p><b>pmDiscoverServices</b>, <b>__pmDiscoverServicesWithOptions</b> - discover PCP services on the network</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmDiscoverServices(const char *<i>service</i>, <br/> const char *<i>mechanism</i>, char ***<i>urls</i>); <br/>
</p>
<p>#include &lt;pcp/libpcp.h&gt;</p>
<p>int __pmDiscoverServicesWithOptions(const char *<i>service</i>, <br/> const char *<i>mechanism</i>, const char *<i>optionsString</i>, const volatile unsigned *<i>flags</i>, char ***<i>urls</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Given a PCP service name, as identified by <i>service</i>, and using the type of discovery optionally specified in <i>mechanism</i>, <b>pmDiscoverServices</b> returns, via <i>urls</i>, a list of URLs representing the services discovered on the network.</p>
<p>The internal function <b>__pmDiscoverServicesWithOptions</b> performs the same function and adds arguments for global options and a mechanism for interrupting the discovery process.</p>
<p>The <b><a href="/docs/linux/man/1-pmfind/">pmfind</a></b>(1) utility provides command line access to both of these interfaces.</p>
<p>Calling</p>
<p>pmDiscoverServices(<i>service</i>, <i>mechanism</i>, <i>urls</i>)</p>
<p>is equivalent to calling</p>
<p>__pmDiscoverServicesWithOptions(<i>service</i>, <i>mechanism</i>, NULL, NULL, <i>urls</i>);</p>
<p><i>service</i> specifies the PCP service to be discovered. Currently supported services are <b>PM_SERVER_SERVICE_SPEC</b> and <b>PM_SERVER_PROXY_SPEC</b> which search for <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), and <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) servers respectively.</p>
<p><i>mechanism</i> specifies the style of discovery to be used.</p>
<p>The currently supported mechanisms are:</p>
<dl> 
<dt><b>probe=&lt;net-address&gt;/&lt;mask-bits&gt;</b></dt> 
<dd>Actively probes the given subnet for the requested PCP service(s). &lt;net-address&gt; is an inet or ipv6 network address and &lt;mask-bits&gt; is the number of bits used to define the subnet. For example, 192.168.1.0/24 defines an 8 bit subnet consisting of the addresses 192.168.1.0 through 192.168.1.255. An optional suffix <b>&quot;,maxThreads=N&quot;</b> may be added to limit the number of threads used while probing. The default is the value of __FD_SETSIZE (which is typically 1024) or the number of addresses in the subnet, whichever is less. An optional suffix <b>&quot;,timeout=N&quot;</b> may be added to specify the timeout for each connection attempt in floating-point multiples of one second. The default is 0.02 seconds (20 milliseconds).</dd> 
<dt><b>shell</b></dt> 
<dd>Probes the list of addresses provided by scripts for requested PCP service(s). Several optional, comma-separated parameters can also be provided. Firstly, the <b>&quot;path=DIR&quot;</b> option specifies the directory where commands like <b>pcp-kube-pods</b>(1) are located (defaults to <i>$PCP_BINADM_DIR/discover/</i>). This setting can be further restricted to an individual command using the <b>command=CMD</b> option, but the default is to use all available commands from the <b>path</b>. The <b>&quot;maxThreads=N&quot;</b> option limits the number of threads used while probing. The default is the value of __FD_SETSIZE (which is typically 1024) or the number of addresses returned by the scripts, whichever is less. The <b>&quot;timeout=N&quot;</b> option may be added to limit the amount of time spent waiting for each connection attempt. N is a floating point number specifying the number of seconds to wait. The default is 0.02 seconds (20 milliseconds).</dd>
</dl>
<p><i>mechanism</i> may also be NULL, which means to use all available discovery mechanisms.</p>
<p>For <b>__pmDiscoverServicesWithOptions,</b> <i>optionsString</i> specifies global options to be applied to the discovery process. Options are comma-separated and may be one or more of the following:</p>
<dl> 
<dt><b>resolve</b></dt> 
<dd>This requests that DNS name resolution be attempted for the addresses of any discovered services.</dd> 
<dt><b>timeout=N</b></dt> 
<dd>This specifies a timeout period after which the discovery process will be interrupted. N is a floating point number representing the number of seconds before timing out.</dd>
</dl>
<p><i>optionsString</i> may also be NULL, which means that no global options are specified.</p>
<p>For <b>__pmDiscoverServicesWithOptions,</b> <i>flags</i> specifies a pointer to an object of type <i>unsigned</i> which is a bit mask of options/status flags for the discovery process. The supported flags are:</p>
<dl> 
<dt><b>PM_SERVICE_DISCOVERY_RESOLVE</b></dt> 
<dd>Specifying this flag is equivalent to specifying <i>resolve</i> in the <i>optionsString</i></dd> 
<dt><b>PM_SERVICE_DISCOVERY_INTERRUPTED</b></dt> 
<dd>This flag must be unset when calling <b>__pmDiscoverServicesWithOptions</b> but may be set asynchronously (by an interrupt handler, for example) in order to interrupt the service discovery process.</dd>
</dl>
<p><i>flags</i> may also be NULL, which indicates that no flags are set.</p>
<p><b>pmDiscoverServices</b> and <b>__pmDiscoverServicesWithOptions</b> will return the number of services discovered, else a value less than zero for an error. The value zero indicates that no services were discovered.</p>
<p>The resulting list of pointers, <i>urls</i>, <b>and</b> the values (the URLs) that the pointers reference will have been allocated by <b>pmDiscoverServices</b> or <b>__pmDiscoverServicesWithOptions</b> with a single call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the responsibility of the <b>pmDiscoverServices</b> or <b>__pmDiscoverServicesWithOptions</b> caller to <b>free</b>(<i>urls</i>) to release the space when it is no longer required.</p>
<p>When an error occurs, or no services are discovered, <i>urls</i> is undefined (no space will have been allocated, and so calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) is a singularly bad idea).</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>An invalid argument has been specified.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>Unable to allocate memory required to process the request.</dd> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>The specified <i>mechanism</i> is not supported.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmfind/">pmfind</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b>pcp-kube-pods</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
