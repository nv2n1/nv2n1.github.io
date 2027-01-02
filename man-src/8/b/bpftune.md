---
title: "bpftune(8)"
name: "bpftune"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bpftune/"
description: "BPFTUNE – tool for auto-tuning of Linux kernel parameters via BPF"
---

<p>BPFTUNE - tool for auto-tuning of Linux kernel parameters via BPF</p> <h2>SYNOPSIS</h2>
<p>bpftune [OPTIONS]</p><p>OPTIONS := { { -V | --version } | { -h | --help } | { [-s | --stderr } | { [-c | --cgroup] cgroup} | { [-l | --libdir ] libdir} | [{ -d | --debug }] } { [-r | --learning_rate ] learning_rate} { [-R | --rollback ]} { [-S | --support ]} { [-p | --port ] port} { [-q | --query] query}</p><h2>DESCRIPTION</h2> <p><i>bpftune</i> supports a set of &quot;tuners&quot; for sysctl parameters, congestion control algorithms etc to optimize performance and avoid imposing unnecessary limits on tunables.</p><p><b>bpftune</b> requires <i>CAP_BPF</i> and <i>CAP_TRACING</i> capabilities, or <i>CAP_SYS_ADMIN</i> on older systemes. It is run via a systemd service, but can also be run standalone if required. To probe if your system supports the BPF features required for bpftune, run &quot;bpftune -S&quot;. Basic bptune support requires BPF ring buffer, BPF hashmap and BPF sock ops and k[ret]probe support. On more modern systems, BPF tracing programs and BPF iterators are used. Individual tuners support legacy mode operation where possible. In order to support per-network-namespace tuning, netns cookie support is required; without that, only global tuning is supported.</p>
<h2>OPTIONS</h2> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Show help information</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Show version.</dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>Show debug output.</dd> 
<dt><b>-a<b>,</b><b> --allow</b></b></dt> 
<dd>Allow tuner only, e.g. foo.so . Multiple -a options can be supplied to allow specific tuners. Used for testing.</dd> 
<dt><b>-c<b>,</b><b> --cgroup</b></b></dt> 
<dd>Filter events for cgroup.</dd> 
<dt><b>-D<b>,</b><b> --daemon</b></b></dt> 
<dd>Run in daemon mode.</dd> 
<dt><b>-s<b>,</b><b> --stderr</b></b></dt> 
<dd>Log to standard error instead of syslog.</dd> 
<dt><b>-S<b>,</b><b> --support</b></b></dt> 
<dd>Scan system to see what level of bpftune support is present.</dd> 
<dt><b>-l<b>,</b><b> --libdir</b></b></dt> 
<dd>bptune extra plugin directory; defaults to /usr/local/lib64/bpftune . Both /usr/lib64/bpftune and /usr/local/lib64/bpftune can be used to install plugin tuners; if an alternative to /usr/local/lib64/bpftune is wanted, it must be specified via library path.</dd> 
<dt><b>-r<b>,</b><b> --learning_rate</b></b></dt> 

</dl> <p>Specify learning rate; supported values range from</p>
<p>0: tunables are changed by/within 1.0625 % of limit</p><p>1: tunables are changed by/within 3.125% of limit</p>
<p>2: tunables are changed by/within 6.25% of limit</p>
<p>3: tunables are changed by/within 12.5% of limit</p>
<p>4: tunables are changed by/within 25% of limit</p>
<p>So for example at rate 4, if we are within 25% of a limit, the limit is increased by 25%. Default learning rate is 4. Lower values are more conservative as they change only when closer to limits, but may require more frequent changes as a result.</p>
<dl> 
<dt><b>-R<b>,</b><b> --rollback</b></b></dt> 

</dl> <p>Roll back sysctl settings on exit; this allows us to explore tunable updates bpftune makes without making long-term changes to the system. On exit, bpftune summarizes the changes made and rolls back to the sysctl values that were set prior to bpftune running.</p>
<dl> 
<dt><b>-p<b>,</b><b> --port</b></b></dt> 
<dd>TCP port to listen on for queries. If not specified, use an ephemeral localhost port.</dd> 
<dt><b>-q<b>,</b><b> --query</b></b></dt> 
<dd>Query bpftune. Supported queries include <p>help - show supported queries summary - show summary of changes made by tuners tuners - show loaded tuners and their state tunables - show supported tunables for loaded tuners jtunables - show supported tunables in json format status - show current status of tunables jstatus - show current status of tunables in json format rollback - show changes needed to roll back bpftune changes</p> </dd>
</dl>
<h2>SEE ALSO</h2> <p><b><a href="/docs/linux/man/2-bpf/">bpf</a></b>(2), <b>bpftune</b>(8),</p>
