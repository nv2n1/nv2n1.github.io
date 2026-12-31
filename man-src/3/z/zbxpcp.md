---
title: "zbxpcp(3)"
name: "zbxpcp"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zbxpcp/"
description: "zbxpcp – Zabbix Agent Loadable PCP Module"
---

<p><b>zbxpcp</b> - Zabbix Agent Loadable PCP Module</p> <h2>DESCRIPTION</h2>
<p>The <b>zbxpcp</b> loadable module extends Zabbix agent by making Performance Co-Pilot (PCP) metrics available to it. With the <b>zbxpcp</b> module configured in <i>zabbix_agentd.conf</i> all the PCP metrics are available from the Zabbix agent like any other agent items. As a loadable module (DSO) <b>zbxpcp</b> does not rely on any external programs but directly uses the PCP APIs to fetch PCP metrics when requested.</p>
<p>A typical Linux PCP installation offers over 1,000 metrics by default and is in turn extensible with its own plugins, or PMDAs (``Performance Metrics Domain Agents''). In addition to very complete <i>/proc</i> based statistics, readily available PCP PMDAs provide support for such system and application level components as 389 Directory Server, Apache, containers, HAProxy, GFS2, Gluster, libvirt, MySQL, NFS, Oracle, Postfix, PostgreSQL, Samba, and Sendmail, among others. PCP also runs on many platforms, including Linux, macOS, FreeBSD, NetBSD, Solaris, and Windows.</p>
<p>For PCP introduction, see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). To investigate the available PCP metrics, use for example <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1). The <i>PCP Quick Reference Guide</i> is available at the PCP home page https://pcp.io/.</p>
<p>For general information about Zabbix data collection and loadable modules, see https://www.zabbix.com/documentation/3.0/manual/config/items. For Zabbix introduction and downloads, see https://www.zabbix.com/.</p>
<p><b>zbxpcp</b> is compatible with the Zabbix module API version <b>1</b>.</p> <h2>CONFIGURATION</h2>
<p>First make sure PCP is installed and configured properly, see the above references for instructions and use for example <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1) to make sure the PCP metrics can be fetched. To enable the <b>zbxpcp</b> loadable module in a Zabbix agent, the following lines must be added to the Zabbix agent configuration file <i>zabbix_agentd.conf</i> (make sure to use the correct <i>LoadModulePath</i>):</p>
 <pre>LoadModulePath=/usr/lib64/zabbix/agent/
LoadModule=zbxpcp.so</pre> <p>After restarting the Zabbix agent all the PCP metrics will be available with the ``<b>pcp.</b>'' prefix like all the other agent items. This can be verified with the commands:</p>
 <pre>$ pminfo -t
$ zabbix_agentd -p
$ pminfo -f kernel.all.sysfork
$ zabbix_get -s 127.0.0.1 -p 10050 -k pcp.kernel.all.sysfork</pre> <p>Then to collect PCP metrics from Zabbix agents, the Zabbix server side configuration is as usual (see Zabbix documentation if needed).</p>
<p>The PCP <b>pmcd</b> service must always be running when starting up a <b>zbxpcp</b> enabled Zabbix agent, otherwise the module will fail to load and the PCP metrics will not become available. Special care must be taken to make sure this happens also when rebooting the system.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/zabbix/zabbix_agentd.conf</i></dt> 
<dd>Typical Zabbix agent configuration file location.</dd> 
<dt><i>/etc/zabbix/zbxpcp-derived-metrics.conf</i></dt> 
<dd>Optional PCP derived metrics configuration file for <b>zbxpcp</b>. See <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3) for more info on derived metrics.</dd> 
<dt><i>$PCP_LIB_DIR/zabbix/agent/zbxpcp.so</i></dt> 
<dd>Zabbix agent loadable PCP module.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b>zabbix_get</b>(1), <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3) and <b>zabbix_agentd</b>(8).</p>
