---
title: "qmcgroup(3)"
name: "qmcgroup"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qmcgroup/"
description: "QmcGroup – container representing a single fetch group of metrics from multiple sources"
---

<p><b>QmcGroup</b> - container representing a single fetch group of metrics from multiple sources</p> <h2>C++ SYNOPSIS</h2>
<p><b>#include &lt;QmcGroup.h&gt;</b></p>
<p>c++ ... -lpcp_qmc -lpcp</p> <h2>DESCRIPTION</h2>
<p>A <b>QmcGroup</b> object is a container for contexts and metrics that should be fetched at the same time. The class manages the <b><a href="/docs/linux/man/3-qmccontext/">QmcContext</a></b>(3) objects, timezones and bounds for every context created with <b>QmcGroup::use</b> and <b>QmcGroup::addMetric</b>.</p> <h2>CONSTRUCTORS &amp; DESTRUCTOR</h2>
<dl> 
<dt><b>~QmcGroup();</b></dt> 
<dd>Destructor which destroys all metrics and contexts created by this group.</dd> 
<dt><b>QmcGroup(bool restrictArchives = false);</b></dt> 
<dd>Construct a new fetch group. <i>restrictArchives</i> will restrict the creating of multiple archive contexts created from the same host.</dd>
</dl> <h2>CONTEXTS</h2>
<p>The default context of the group is defined as the first context created with <b>QmcGroup::use</b> before the first call to <b>QmcGroup::addMetric</b>. If no context is created before the first metric is added, the localhost is used as the default context. Therefore, if any metrics specifications contain archive sources, an archive source must have been created with <b>QmcGroup::use</b> to avoid an error for mixing context types.</p>
<dl> 
<dt><b>uint_t numContexts() const;</b></dt> 
<dd>The number of valid contexts created in this group.</dd> 
<dt><b>QmcContext const&amp; context(uint_t index) const</b></dt> 
<dd>Return a handle to a context.</dd> 
<dt><b>QmcContext&amp; context(uint_t index);</b></dt> 
<dd>Return a modifiable handle to a context.</dd> 
<dt><b>int mode() const;</b></dt> 
<dd>Return the type of context, either <b>PM_CONTEXT_LOCAL</b>, <b>PM_CONTEXT_HOST</b> or <b>PM_CONTEXT_ARCHIVE</b>.</dd> 
<dt><b>QmcContext* which() const;</b></dt> 
<dd>Return a handle to the current context of this group. This does not call <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3) so it may not be the current <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) context.</dd> 
<dt><b>uint_t contextIndex() const</b></dt> 
<dd>The index to the current group context.</dd> 
<dt><b>int use(int type, char const* source);</b></dt> 
<dd>Use the context of <i>type</i> from <i>source</i>. If a context to this <i>source</i> already exists in this group, that context will become the current <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) context. Otherwise a new context will be created. The result is the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) context handle for the <b>QmcGroup::context</b> or a <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error code if the context failed.</dd> 
<dt><b>bool defaultDefined() const;</b></dt> 
<dd>Returns <b>true</b> if a default context has been determined.</dd> 
<dt><b>int useDefault();</b></dt> 
<dd>Use the default context. If a default context has not been created, the context to the local host will be attempted. A result less than zero indicates that the method failed with the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error encoded in the result.</dd> 
<dt><b>void createLocalContext();</b></dt> 
<dd>Create and use a context to the local host. A result less than zero indicates that the method failed with the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error encoded in the result.</dd>
</dl> <h2>METRICS</h2>
<p>These <b>addMetric</b> methods should be used to create new metrics as the <b>QmcMetric</b> constructors are private. These methods will always return a pointer to a <b>QmcMetric</b> object, however the <b>QmcMetric::status()</b> field should be checked to ensure the metric is valid.</p>
<dl> 
<dt><b>QmcMetric* addMetric(char const* str, double theScale = 0.0,</b></dt> 
<dd><b>bool active = false);</b> <p>Add the metric <i>str</i> to the group, with a scaling factor of <i>scale</i>. If <i>active</i> is set the metric will use only active instances (see <b><a href="/docs/linux/man/3-qmcmetric/">QmcMetric</a></b>(3)).</p> </dd> 
<dt><b>QmcMetric* addMetric(pmMetricSpec* theMetric, double theScale</b></dt> 
<dd><b>= 0.0, bool active);</b> <p>Add the metric <i>theMetric</i> to the group, with a scaling factor of <i>scale</i>. If <i>active</i> is set the metric will use only active instances (see <b><a href="/docs/linux/man/3-qmcmetric/">QmcMetric</a></b>(3)).</p> </dd> 
<dt><b>int fetch(bool update = true);</b></dt> 
<dd>Fetch all the metrics in all the contexts in this group. If <i>update</i> is equal to <b>true</b>, all counter metrics will be automatically converted to rates (see <b><a href="/docs/linux/man/3-qmcmetric/">QmcMetric</a></b>(3)).</dd> 
<dt><b>int setArchiveMode(int mode, const struct timeval *when,</b></dt> 
<dd><b>int interval);</b> <p>Set the mode and time to access all archive contexts in this group. See <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3) for more details.</p> </dd>
</dl> <h2>TIMEZONES</h2>
<p>These methods assist in the management of multiple timezones and help to control the current timezone.</p>
<dl> 
<dt><b>enum TimeZoneFlag { localTZ, userTZ, groupTZ, unknownTZ };</b></dt> 
<dd>Enumeration used to describe the origin of the default timezone. <b>localTZ</b>, <b>userTZ</b> and <b>groupTZ</b> indicate that the timezone was set with <b>QmcGroup::useLocalTZ</b>, <b>QmcGroup::useTZ(QString const&amp;)</b> and <b>QmcGroup::useTZ()</b> respectively. <b>unknownTZ</b> indicates that a timezone has not been set. <b>userTZ</b> indicates that the timezone was</dd> 
<dt><b>int useTZ();</b></dt> 
<dd>Use the timezone of the current group context as the default.</dd> 
<dt><b>int useTZ(const QString &amp;tz);</b></dt> 
<dd>Add and use <i>tz</i> as the default timezone of this group.</dd> 
<dt><b>int useLocalTZ();</b></dt> 
<dd>Use the timezone of the localhost as the default for this group.</dd> 
<dt><b>void defaultTZ(QString &amp;label, QString &amp;tz);</b></dt> 
<dd>Return the <i>label</i> and <i>tz</i> string of the default timezone of this group.</dd> 
<dt><b>TimeZoneFlag defaultTZ() const</b></dt> 
<dd>Return the origin of the default timezone.</dd> 
<dt><b>int useDefaultTZ();</b></dt> 
<dd>Set the timezone to be the default timezone as defined in a previous call to <b>QmcGroup::useTZ</b> or <b>QmcGroup::useLocalTZ</b>.</dd> 
<dt><b>struct timeval const&amp; logStart() const;</b></dt> 
<dd>Return the earliest starting time of any archives in this group. Assumes that <b>QmcGroup::updateBounds</b> has been called.</dd> 
<dt><b>struct timeval const&amp; logEnd() const;</b></dt> 
<dd>Return the latest finish time of any archives in this group. Assumes that <b>QmcGroup::updateBounds</b> has been called.</dd> 
<dt><b>void updateBounds();</b></dt> 
<dd>Determine the earliest start and latest finish times of all archives in this group.</dd>
</dl> <h2>DEBUGGING</h2>
<dl> 
<dt><b>void dump(ostream &amp;os);</b></dt> 
<dd>Dump state information about this group to <i>os</i>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Error messages are generated using <b>pmprintf</b>(3) but are not flushed. It is the responsibility of the user to call <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) to output any messages.</p>
<p>Additional diagnostics may be activated by adding the option <b>pmc</b> to the global debugging specification, as described in <b>pmSetDebug</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-qmc/">QMC</a></b>(3), <b><a href="/docs/linux/man/3-qmccontext/">QmcContext</a></b>(3), <b><a href="/docs/linux/man/3-qmcmetric/">QmcMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3), <b>pmprintf</b>(3) and <b><a href="/docs/linux/man/3-pmsetmode/">pmSetMode</a></b>(3).</p>
