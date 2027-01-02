---
title: "dsc(1)"
name: "dsc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dsc/"
description: "dsc – DNS Statistics Collector"
---

<p>dsc – DNS Statistics Collector</p> <h2>SYNOPSIS</h2>
<pre><code>dsc [ -dfpmiTv ] dsc.conf</code></pre><h2>DESCRIPTION</h2>
<p>DNS Statistics Collector (<i>dsc</i>) is a tool used for collecting and exploring statistics from busy DNS servers. It can be set up to run on or near nameservers to generate aggregated data that can then be transported to central systems for processing, displaying and archiving.</p>
<p>Together with <b>dsc-datatool</b> the aggregated data can be furthur enriched and converted for import into for example InfluxDB which can then be accessed by Grafana for visualzation, see this wiki on how to set up that:</p>

<p><i>https://codeberg.org/DNS-OARC/dsc-datatool/wiki/Setting-up-a-test-Grafana</i></p>
<p><i>dsc</i> will chroot to a directory on startup and output statistics into files in various formats.</p>
<p>See <i>dsc.conf(5)</i> on how to configure <i>dsc</i>, what formats exists, their structure and output filenames.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Debug mode. Exits after first write.</dd> 
<dt><b>-f</b></dt> 
<dd>Foreground mode. Don't become a daemon.</dd> 
<dt><b>-p</b></dt> 
<dd>Don't put interface in promiscuous mode.</dd> 
<dt><b>-m</b></dt> 
<dd>Enable monitor mode on interfaces.</dd> 
<dt><b>-i</b></dt> 
<dd>Enable immediate mode on interfaces.</dd> 
<dt><b>-T</b></dt> 
<dd>Disable the usage of threads.</dd> 
<dt><b>-D</b></dt> 
<dd>Don't exit after first write when in debug mode.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/dsc/dsc.conf</dt> 
<dd>Default configuration file for dsc</dd>
</dl> <h2>SEE ALSO</h2>
<p>dsc.conf(5), dsc-datatool(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC <br/> Duane Wessels, Measurement Factory / Verisign <br/> Ken Keys, Cooperative Association for Internet Data Analysis <br/> Sebastian Castro, New Zealand Registry Services</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>KNOWN ISSUES</h2>
<p>This program and/or components uses <i><a href="/docs/linux/man/2-select/">select</a>(2)</i> to wait for packets and there may be an internal delay within that call during startup that results in missed packets. As a workaround, set <i>pcap_thread_timeout</i> ( see <i>dsc.conf(5)</i> ) to a relevant millisecond timeout with regards to the queries per second (QPS) received. For example if your receiving 10 QPS then you have 20 packets per second (PPS) and if spread out equally over a second you have a packet per 50 ms which you can use as timeout value. Since version 2.4.0 the default is 100 ms.</p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dsc/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
