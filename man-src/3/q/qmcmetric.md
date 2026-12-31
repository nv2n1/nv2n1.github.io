---
title: "qmcmetric(3)"
name: "qmcmetric"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qmcmetric/"
description: "QmcMetric – container for a metric and all its values"
---

<p><b>QmcMetric</b> - container for a metric and all its values</p> <h2>C++ SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmc/Metric.h&gt;</b></p>
<p>c++ ... -lpcp_qmc -lpcp</p> <h2>DESCRIPTION</h2>
<p>A <b>QmcMetric</b> object is a container for a single metric and all its values.</p>
<p>The <b>QmcMetricValue</b> structure is used to hold the instance index, values and errors of each instance. In the case of a singular metric, a single <b>QmcMetricValue</b> object is used.</p>
<p>A <b>QmcMetric</b> object consists of a list of <b>QmcMetricValue</b> objects, indexes to the descriptors in the metric's <b>QmcGroup</b> and <b>QmcContext</b> and flags to indicate if the instances are explicit or implicit, and if only active metrics are required after <b>QmcMetric::updateIndom</b> is called.</p> <h2>CONSTRUCTORS</h2>
<p>Metrics should be constructed through the <b>QmcGroup::addMetric</b> methods as this will ensure that the references to the metric's context, descriptor and instance domain are correctly initialized.</p> <h2>INSTANCES</h2>
<p>For metrics with an instance domain it is possible to add and remove any instance, and also update the instance list to reflect changes in a dynamic instance domain.</p>
<dl> 
<dt><b>bool updateIndom();</b></dt> 
<dd>Update the metric to include new instances. This method will first call <b>QmcContext::update</b> to update the instance domain. If the <i>active</i> flag is set in the <b>QmcGroup::addMetric</b> call, only instances will exported by the metric, otherwise the metric will export all instances listed in the domain. <p>The ordering of instances may change as a result of this call. Instances that already existed will keep their current and previous values and errors, even if they are in a different order.</p> </dd> 
<dt><b>int addInst(QString const&amp; name);</b></dt> 
<dd>Add the instance <b>name</b> to the metric. If the instance does not exist in the instance domain, a <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error will be returned. This method ignores the value of the <i>active</i> flag set in the <b>QmcMetric</b> constructor.</dd> 
<dt><b>void removeInst(uint_t index);</b></dt> 
<dd>Remove the instance at position <i>index</i> from the metric.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Error messages are generated using <b>pmprintf</b>(3) but are not flushed. It is the responsibility of the user to call <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) to output any messages.</p>
<p>Additional diagnostics may be activated by adding the option <b>pmc</b> to the global debugging specification, as described in <b>pmSetDebug</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-qmc/">QMC</a></b>(3), <b><a href="/docs/linux/man/3-qmccontext/">QmcContext</a></b>(3), <b><a href="/docs/linux/man/3-qmcgroup/">QmcGroup</a></b>(3), <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) and <b>pmprintf</b>(3).</p>
