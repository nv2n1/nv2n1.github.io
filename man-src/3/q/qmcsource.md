---
title: "qmcsource(3)"
name: "qmcsource"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qmcsource/"
description: "QmcSource – manages contexts created by all groups"
---

<p><b>QmcSource </b> - manages contexts created by all groups</p> <h2>C++ SYNOPSIS</h2>
<p><b>#include &lt;QmcSource.h&gt;</b></p>
<p>c++ ... -lpcp_qmc -lpcp</p> <h2>DESCRIPTION</h2>
<p>The <b>QmcSource</b> class maintains a unique list of all metric sources in use to minimize the creation of new contexts (see <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3)) when the context could have been duplicated (see <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3)). This also reduces the duplication of descriptions of each source.</p>
<p>In general, <b>QMC</b> users should only need to access <b>QmcSource</b> methods to obtain source descriptions for a <b><a href="/docs/linux/man/3-qmccontext/">QmcContext</a></b>(3) object. All context creation by the user should be handled through <b><a href="/docs/linux/man/3-qmcgroup/">QmcGroup</a></b>(3).</p> <h2>DESTRUCTOR</h2>
<dl> 
<dt><b>~QmcSource();</b></dt> 
<dd>Destructor.</dd>
</dl> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>static QmcSource* getSource(int type, const char* source,</b></dt> 
<dd><b>bool matchHosts)</b> <p>This method will return a <b>QmcSource</b> object that represents a context of <i>type</i> to <i>source</i>. The <b>QmcSource</b> object may be a new object if the <i>source</i> has not been previously requested. Memory management of the <b>QmcSource</b> objects is handled by <b>QmcSource</b>. If all <b><a href="/docs/linux/man/3-qmccontext/">QmcContext</a></b>(3)s to the <b>QmcSource</b> have been deleted, the <b>QmcSource</b> object will also be deleted.</p> <p>The <i>matchHosts</i> flag controls the algorithm that is used to match hosts to archives. If <i>matchHosts</i> is equal to <b>false</b> then no attempt will be made by this method to match a host context to an existing source context. A <b>QmcSource</b> object will always be returned in this case, although the <b>QmcSource::status</b> method may indicate that a context to <i>source</i> failed.</p> <p>If <i>matchHosts</i> is equal to <b>true</b>, host contexts will be matched to a predefined archive source collected from that <i>source</i>. If no archive sources for the <i>source</i> have been previous specified, <b>getSource</b> will return a NULL pointer.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Error messages are generated using <b>pmprintf</b>(3) but are not flushed. It is the responsibility of the user to call <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) to output any messages.</p>
<p>Additional diagnostics may be activated by adding the option <b>pmc</b> to the global debugging specification, as described in <b>pmSetDebug</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-qmc/">QMC</a></b>(3), <b><a href="/docs/linux/man/3-qmccontext/">QmcContext</a></b>(3), <b><a href="/docs/linux/man/3-qmcgroup/">QmcGroup</a></b>(3), <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b>pmprintf</b>(3).</p>
