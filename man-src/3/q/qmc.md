---
title: "qmc(3)"
name: "qmc"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qmc/"
description: "QMC – library for managing groups of Performance Co-Pilot metrics"
---

<p><b>QMC</b> - library for managing groups of Performance Co-Pilot metrics</p> <h2>C++ SYNOPSIS</h2>
<p><b>#include &lt;qmc.h&gt;</b></p>
<p>c++ ... -lpcp_qmc -lpcp</p> <h2>DESCRIPTION</h2>
<p>The Qt-based Performance Metrics Class (<b>QMC</b>) class library is a collection of C++ classes for managing a large set of performance metrics from a variety of sources. This library is built over <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p>Error messages are generated using <b>pmprintf</b>(3) but are not flushed. It is the responsibility of the user to call <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) to output any messages.</p>
<p>Additional diagnostics may be activated by adding the option <b>pmc</b> to the global debugging specification, as described in <b>pmSetDebug</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-qmccontext/">QmcContext</a></b>(3), <b><a href="/docs/linux/man/3-qmcdesc/">QmcDesc</a></b>(3), <b><a href="/docs/linux/man/3-qmcgroup/">QmcGroup</a></b>(3), <b><a href="/docs/linux/man/3-qmcindom/">QmcIndom</a></b>(3), <b><a href="/docs/linux/man/3-qmcmetric/">QmcMetric</a></b>(3), <b><a href="/docs/linux/man/3-qmcsource/">QmcSource</a></b>(3), <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) and <b>pmprintf</b>(3).</p>
