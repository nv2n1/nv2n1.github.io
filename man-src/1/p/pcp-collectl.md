---

title: "pcp-collectl(1)"
name: "pcp-collectl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-collectl/"
description: "PCPCompat, pcp-collectl, pmmgr, pmwebd – backward-compatibility in the Performance Co-Pilot (PCP)"
---

<p><b>PCPCompat</b>, <b>pcp-collectl</b>, <b>pmmgr</b>, <b>pmwebd</b> - backward-compatibility in the Performance Co-Pilot (PCP)</p> <h2>INTRODUCTION</h2>
<p>The Performance Co-Pilot (PCP) is a toolkit designed for monitoring and managing system-level performance. These services are distributed and scalable to accommodate the most complex system configurations and performance problems.</p>
<p>In order to achieve these goals effectively, protocol and on-disk compatibility is provided between different versions of PCP. It is feasible (and indeed encouraged) to use current PCP tools to interrogate any remote, down-rev or up-rev <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and also to replay any historical PCP archive (the PCP testsuite includes PCP archives created over 20 years ago!).</p>
<p>From time to time the PCP developers deprecate and remove PCP utilities, replacing them with new versions of utilities providing comparable features. This page describes replacement utilities for historical PCP tools.</p> <h2>PYTHON2</h2>
<p>PCP provides <b><a href="/docs/linux/man/1-python/">python</a></b>(1) interfaces for the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) (Performance Metrics API), the <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) API (Performance Metrics Domain Agents), the <b>mmv_stats_register</b>(3) API (Memory-Mapped Values) and PCP archive creation <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3) API.</p>
<p>With <b>python</b> version 2 reaching end-of-life in 2020 we have now removed all support for this version (from PCP version 7 and later). All PCP APIs and <b>python</b>-based tools support <b>python</b> version 3 and have for several years - upgrading is strongly recommended.</p> <h2>QT4</h2>
<p>PCP provides optional graphical user interfaces built on the cross-platform Qt library, particularly <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1) and <b><a href="/docs/linux/man/1-pmtime/">pmtime</a></b>(1).</p>
<p>With Qt v4 reaching end-of-life in 2015 we have removed support for all versions before Qt v5. In addition, some features are missing in early versions of Qt v5 that are now mandatory when building and using PCP Qt tools. As a result the minimum required version of Qt for PCP v6 and beyond is now Qt 5.6.</p> <h2>NSS</h2>
<p>Versions of PCP before v6 used a combination of both Mozilla NSS (Network Security Services) and OpenSSL for the encryption component of the secure sockets functionality. Starting with PCP v6 this has been simplified into exclusive use of OpenSSL for all use of encryption across PCP. This change affects configuration of optional functionality in <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) client tools using secure sockets.</p>
<p>The net effect of this change is that encryption is configured in the same ways, using the same certificates, across the HTTPS functionality in <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), as well as the encrypted PCP protocol functionality between <b>pmcd</b>, <b>pmproxy</b> and <b>PMAPI</b> client tools. Additionally, the key-value server service used by <b>pmseries</b>(1) and <b>pmproxy</b> also exclusively uses OpenSSL, and in a manner similar to PCP, which makes administering these services significantly simpler.</p> <h2>SAR2PCP, IOSTAT2PCP</h2>
<p>The <b><a href="/docs/linux/man/1-sar2pcp/">sar2pcp</a></b>(1) and <b><a href="/docs/linux/man/1-iostat2pcp/">iostat2pcp</a></b>(1) utilities are deprecated, and will be retired in a future version of PCP (v7). This is being replaced by native support for generating PCP archives within the tools of the <i>sysstat</i> package (which provides <b>sar</b> itself, as well as the <b>sadf</b> utility which produces PCP archives via the <b>-l</b> option).</p> <h2>PMLOGCONF-SETUP</h2>
<p>Earlier versions of PCP (prior to v5.1.1) provided a shell script that was used internally by <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1), located in the <b>PCP_BINADM_DIR</b> directory, named <b>pmlogconf-setup</b>. This script has been retired. The equivalent functionality remains available in the unlikely event it should be needed via the <b>-s</b> or <b>--setup</b> option to <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1).</p>
<p>The version 1 <b>pmlogconf-setup</b> configuration file format (from IRIX) was also retired in this release, after more than 10 years of automatic transition to version 2 format by <b>pmlogconf</b>.</p> <h2>PMMGR</h2>
<p>The stand-alone PCP daemon manager <b>pmmgr</b> has been retired from PCP v5.2.0 onward. It was phased out in favour of the simpler <b><a href="/docs/linux/man/1-pmfind/">pmfind</a></b>(1) service for setting up <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) and <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) ``farms'' of discovered PCP collector systems with <b>pmfind_check</b>(1). The new mechanisms, especially when integrated with <b>systemd</b>, require no additional daemons and are better integrated with the <b>pmie</b> and <b>pmlogger</b> service management used elsewhere in PCP.</p> <h2>PCP-COLLECTL</h2>
<p>The <b>pcp-collectl</b> utility has been superseded by <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1) from PCP v5 onward.</p>
<p>The equivalent of <b>pcp-collectl</b> subsystem reporting is achieved as follows:</p>
<dl> 
<dt><b>pmrep :collectl-sc</b></dt> 
<dd>Processor subsystem view.</dd> 
<dt><b>pmrep :collectl-sm</b></dt> 
<dd>Memory subsystem view.</dd> 
<dt><b>pmrep :collectl-sd</b></dt> 
<dd>Aggregate disks view.</dd> 
<dt><b>pmrep :collectl-sD</b></dt> 
<dd>Per-disk-device view.</dd> 
<dt><b>pmrep :collectl-dm-sD</b></dt> 
<dd>Device mapper view.</dd> 
<dt><b>pmrep :collectl-sn</b></dt> 
<dd>Network subsystem view.</dd>
</dl> <h2>PCP-WEBAPPS</h2>
<p>The stand-alone web applications packaged with older PCP versions have been superseded by <b>grafana-server</b>(1) with the <b>grafana-pcp</b> plugin <b>https://github.com/performancecopilot/grafana-pcp</b>.</p>
<p>This plugin provides an implementation of the Vector application, as well as data sources for <b>pmdabpftrace</b>(1) (<b></b><b><a href="/docs/linux/man/8-bpftrace/">bpftrace</a></b>(8) scripts) and <b>pmseries</b>(1) (fast, scalable, distributed time series analysis).</p> <h2>PMWEBD</h2>
<p>The <b>pmwebd</b> daemon has been superseded by <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) from PCP v5 onward.</p>
<p>By default, <b>pmproxy</b> will now listen on both its original port (44322) and the PCP web API port (44323) when the time series support is built.</p>
<p><b>pmproxy</b> provides a compatible implementation of the live <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3) interfaces used traditionally by the Vector web application (see the ``PCP-WEBAPPS'' section). It also provides extensions to the original <b>pmwebd</b> REST APIs (such as derived metrics, namespace lookups and instance domain profiles), support for the HTTPS protocol, and fast, scalable time series querying using the <b>pmseries</b>(1) REST API with a distributed key-value server such as <b>https://valkey.io/</b>.</p>
<p>The partial Graphite API emulation provided by <b>pmwebd</b> has not been re-implemented - applications wishing to use similar services could use the scalable time series REST APIs described on <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-iostat2pcp/">iostat2pcp</a></b>(1), <b><a href="/docs/linux/man/1-sar2pcp/">sar2pcp</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b><a href="/docs/linux/man/1-pmfind/">pmfind</a></b>(1), <b>pmfind_check</b>(1), <b><a href="/docs/linux/man/1-pmlogconf/">pmlogconf</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b>pmseries</b>(1), <b>pmdabpftrace</b>(1), <b><a href="/docs/linux/man/1-python/">python</a></b>(1), <b>grafana-server</b>(1), <b>mmv_stats_register</b>(3), <b><a href="/docs/linux/man/3-logimport/">LOGIMPORT</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
