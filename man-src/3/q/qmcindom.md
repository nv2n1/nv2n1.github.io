---
title: "qmcindom(3)"
name: "qmcindom"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qmcindom/"
description: "QmcIndom – container for a instance domain description"
---

<p><b>QmcIndom</b> - container for a instance domain description</p> <h2>C++ SYNOPSIS</h2>
<p><b>#include &lt;QmcIndom.h&gt;</b></p>
<p>c++ ... -lpcp_qmc -lpcp</p> <h2>DESCRIPTION</h2>
<p>A <b>QmcIndom</b> object represents a <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) instance domain. This includes a description of all the instances in the instance domain.</p>
<p>A <b>QmcInstance</b> is a structure used to describe each instance in the instance domain. This includes:</p>
<p> <br/> - internal identifier. If this is less than zero, the instance is treated as a NULL entry in the instance table.</p>
<p>- external name</p>
<p>- reference count, i.e. the number of <b>QmcMetric</b> objects referring to this instance.</p>
<p>- the likely position of the instance in the <b>pmResult</b> from a <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3). This is also used to indicate the position of the next NULL instance in the instance table, if this entry is also NULL.</p>
<p>- a flag indicating if the instance was in the last <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3). <br/>
</p>
<p>The <b>QmcIndom</b> object has a list of <b>QmcInstance</b> structures, and various flags and counters to support dynamic instance domains where instances may come and go with each fetch and efficient profile generation. <br/>
</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>QmcIndom::QmcIndom(int type, QmcDesc &amp;desc);</b></dt> 
<dd>Calls <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3) and <b><a href="/docs/linux/man/3-pmgetindomarchive/">pmGetInDomArchive</a></b>(3) for host and archive contexts to obtain the entire instance list for the instance domain of <i>type</i> and identified in <i>desc</i>.</dd>
</dl> <h2>DYNAMIC INDOMS</h2>
<p>The support of dynamic instance domains for live contexts is complex since many metrics may be referencing any of the instances in the domain. Therefore the instance list may be sparse as the position of instances in the list must be maintained.</p>
<p>When the instance domain is updated, instances may be removed from the list if they are not in the new instance list (as returned by <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3)) and is not referenced by any metrics. Each instance in the new list is then compared with the old list to determine which instances are still active, and any new instances need to be added. An instance is considered the same if both the internal and external identifiers are the same. New instances are first inserted into positions of deleted instances before being appended to the list.</p>
<p>This algorithm is expensive (potentially O(N^2)).</p>
<dl> 
<dt><b>bool changed() const;</b></dt> 
<dd>Returns <b>true</b> if the instance domain may have changed in the last fetch.</dd> 
<dt><b>void newFetch();</b></dt> 
<dd>Reset the flags that may have indicated that the instance domain had changed. This is called by <b>QmcContext::fetch</b>.</dd> 
<dt><b>void hasChanged();</b></dt> 
<dd>Set the flags to indicate that the instance domain may have changed. This is called by <b>QmcMetric::extractValues</b>.</dd> 
<dt><b>int update();</b></dt> 
<dd>Update the instance domain as described above. On subsequent calls, before the next fetch, this method will remove any instances that are no longer referenced without updating the instance list with a <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3) call.</dd> 
<dt><b>uint_t numInsts() const;</b></dt> 
<dd>Returns the number of instances that are not NULL.</dd> 
<dt><b>uint_t numActiveInsts() const;</b></dt> 
<dd>Returns the number of instances that are active according to the last <b>QmcIndom::update</b> call.</dd> 
<dt><b>uint_t listLen() const;</b></dt> 
<dd>Returns the length of the instance list, including NULL instances.</dd>
</dl> <h2>PROFILES</h2>
<p>The algorithm for determining the most compact profile uses the number of instances (<b>_instances.length()</b>), the number of referenced instances (<b>_count</b>), the number of active instances (<b>_numActive</b>) and the number of referenced active instances (<b>_numActiveRef</b>).</p>

<pre>if (all active instances are referenced
    or there are no active instances)
        request all instances implicitly
else if (the number of referenced instances
         is less than the number of active
         instances that are not referenced)
        delete all instances from profile
        add all referenced instances
else
        add all instances to profile
        delete all instances that are not referenced</pre><dl> 
<dt><b>bool diffProfile() const;</b></dt> 
<dd>Returns <b>true</b> if the profile has potentially changed since the last call to <b>QmcIndom::genProfile</b>.</dd> 
<dt><b>int genProfile();</b></dt> 
<dd>Generates a new profile for the instance domain. a <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error code is returned if the profile failed.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Error messages are generated using <b>pmprintf</b>(3) but are not flushed. It is the responsibility of the user to call <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) to output any messages.</p>
<p>Additional diagnostics may be activated by adding the options <b>pmc</b> and/or <b>indom</b> to the global debugging specification, as described in <b>pmSetDebug</b>(3).</p> <h2>BUGS</h2>
<p>Users have no control over the algorithm used to generate the profile. In the case of <i>proc</i> metrics, an implicit profile could be generated if all process instances are required, even though this will result in no values being returned in the fetch.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-qmc/">QMC</a></b>(3), <b><a href="/docs/linux/man/3-qmccontext/">QmcContext</a></b>(3), <b><a href="/docs/linux/man/3-qmcdesc/">QmcDesc</a></b>(3), <b><a href="/docs/linux/man/3-qmcmetric/">QmcMetric</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindomarchive/">pmGetInDomArchive</a></b>(3) and <b>pmprintf</b>(3).</p>
