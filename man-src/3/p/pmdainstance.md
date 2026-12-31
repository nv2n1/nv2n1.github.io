---
title: "pmdainstance(3)"
name: "pmdainstance"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdainstance/"
description: "pmdaInstance – return instance descriptions for a PMDA"
---

<p><b>pmdaInstance</b> - return instance descriptions for a PMDA</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaInstance(pmInDom <i>indom</i>, <br/> int <i>inst</i>, char *<i>name</i>, pmInResult **<i>result</i>, pmdaExt *<i>pmda</i>); <br/>
</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmdaInstance</b> uses the standard <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) data structures to return information concerning the instance domain <i>indom</i>.</p>
<p>The <i>result</i> structure is constructed by <b>pmdaInstance</b> and will contain one or more instance names and/or identifiers as specified by the <i>inst</i> and <i>name</i> arguments.</p>
<p>If <i>inst</i> has the value <b>PM_IN_NULL</b> and <i>name</i> is a null string, <i>result</i> will contain all the instances names and identifiers in the instance domain.</p>
<p>If <i>inst</i> is <b>PM_IN_NULL</b> but <i>name</i> is the name of an instance in the instance domain <i>indom</i>, then <i>result</i> will contain the instance identifier for instance <i>name</i>. Note that if <i>name</i> contains no spaces, partial matching up to the first space in the instance name is performed, i.e. ``<b>1</b>'' will match instance name ``<b>1</b> <b>minute</b>''. If <i>name</i> contains an embedded space, then no partial matching is performed and <i>name</i> should match one of the instance names exactly.</p>
<p>If <i>name</i> is a null string but <i>inst</i> is an instance identifier in the instance domain <i>indom</i>, then <i>result</i> will contain the name for instance <i>inst</i>. The <i>result</i> structure is allocated with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and should be released by the caller with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>MULTI-DIMENSIONAL INSTANCE NAMING</h2>
<p>Further to the above description of <i>name</i>, the set of rules describing external instance names is provided in the <b>pmdaCacheStore</b>(3) manual page.</p>
<p>Instance domains adds another dimension (set of values) to metrics. However, this may not suffice to describe complex multi-dimensional instance domain situations. For this case the approach used by a number of PMDAs is to structure the external instance names using a delimiter (``/'' or ``::'' are most commonly used) to allow separation of the other dimensions. In this situation, instance domain labels should be used to define names for each instance name component. This allows <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) client tools to identify and refine value fetches to specific dimensions of interest.</p>
<p>For example, some of the Linux kernel cgroup (control group) metric instance domains are multi-dimensional. The instance domain represents individual values across both control groups and CPUs, making this a two-dimensional instance domain. The instance names associated with this cgroup metrics indom have been structured using the ``::'' delimiter to separate the two dimensions. The instance domain itself has been labeled accordingly, as follows.</p>

<pre><b>$ pminfo --desc --fetch --labels cgroup.cpuacct.usage_percpu</b>
cgroup.cpuacct.usage_percpu
Data Type: 64-bit unsigned int  InDom: 3.22 0xc00016
Semantics: counter  Units: nanosec
inst [0 or &quot;/::cpu0&quot;] value 713787
inst [1 or &quot;/::cpu1&quot;] value 353969
inst [2 or &quot;/app::cpu0&quot;] value 407816
inst [3 or &quot;/app::cpu1&quot;] value 202747
inst [0 or &quot;/::cpu0&quot;] labels {&quot;device_type&quot;:&quot;cpu&quot;,&quot;cgroup&quot;:&quot;/&quot;,&quot;cpu&quot;:0}
inst [1 or &quot;/::cpu1&quot;] labels {&quot;device_type&quot;:&quot;cpu&quot;,&quot;cgroup&quot;:&quot;/&quot;,&quot;cpu&quot;:1}
inst [2 or &quot;/app::cpu0&quot;] labels {&quot;device_type&quot;:&quot;cpu&quot;,&quot;cgroup&quot;:&quot;/app&quot;,&quot;cpu&quot;:0}
inst [3 or &quot;/app::cpu1&quot;] labels {&quot;device_type&quot;:&quot;cpu&quot;,&quot;cgroup&quot;:&quot;/app&quot;,&quot;cpu&quot;:1}
</pre>

<pre><b>$ pminfo --labels 3.22</b>
InDom: 3.22 0xc00016
labels {&quot;device_type&quot;:&quot;cpu&quot;}
</pre>
<p>As shown above the individual instances inherit the labels from the instance domain, and the PMDA also applies additional per-instance labels describing individual cgroup and CPU names. When this model has been used by the PMDA, PMAPI clients are able to restrict their queries to the cgroup metric instances - in the example, restricting to processor &quot;cpu0&quot; using the &quot;cpu&quot; label, perhaps, or to just the &quot;/app&quot; cgroup metrics using the &quot;cgroup&quot; label.</p>
<p>Furthermore, using this labeling scheme client tools can also correlate related instances across different instance domains.</p>

<pre><b>$ pminfo --desc --fetch --labels kernel.percpu.cpu.irq.soft</b>
kernel.percpu.cpu.irq.soft
Data Type: 64-bit unsigned int  InDom: 60.0 0xf000000
Semantics: counter  Units: millisec
inst [0 or &quot;cpu0&quot;] value 6770
inst [1 or &quot;cpu1&quot;] value 100
inst [0 or &quot;cpu0&quot;] labels {&quot;device_type&quot;:&quot;cpu&quot;}
inst [1 or &quot;cpu1&quot;] labels {&quot;device_type&quot;:&quot;cpu&quot;}
</pre>

<pre><b>$ pminfo --labels 60.0</b>
InDom: 60.0 0xf000000
labels {&quot;device_type&quot;:&quot;cpu&quot;}
</pre>
<p>Although these two metrics have different instance domains (<i>60.0</i> and <i>3.22</i> respectively) and are sourced from different PMDAs, the &quot;device_type&quot; label identifies the common device to which these values relate.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3). If labeling of multi-dimensional instance names is performed, the PMDA must use <b>PMDA_INTERFACE_7</b> or later.</p>
<p>Because of optional partial matching up to the first space in the instance name, the <b>PMDA</b> developer should ensure that if instance names are allowed to have spaces, the names are unique up to the first space.</p> <h2>DIAGNOSTICS</h2>
<p>If any errors occur during the execution of <b>pmdaInstance</b>, the <i>result</i> structure is deallocated. If the instance domain <i>indom</i> is not supported by the PMDA, <b>pmdaInstance</b> will return <b>PM_ERR_INDOM</b>.</p>
<p>If the <i>inst</i> or <i>name</i> does not correspond to any instances in the <i>indom</i> domain, <b>pmdaInstance</b> will return <b>PM_ERR_INST</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b>pmdaCacheStore</b>(3), <b>pmdaLabel</b>(3) and <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3).</p>
