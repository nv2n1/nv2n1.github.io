---
title: "qmcdesc(3)"
name: "qmcdesc"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qmcdesc/"
description: "QmcDesc – container for a metric description"
---

<p><b>QmcDesc</b> - container for a metric description</p> <h2>C++ SYNOPSIS</h2>
<p><b>#include &lt;QmcDesc.h&gt;</b></p>
<p>c++ ... -lpcp_qmc -lpcp</p> <h2>DESCRIPTION</h2>
<p>A <b>QmcDesc</b> object is a container for a metric descriptor (<b>pmDesc</b>, see <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3)) and units.</p> <h2>CONSTRUCTORS &amp; DESTRUCTOR</h2>
<dl> 
<dt><b>~QmcDesc();</b></dt> 
<dd>Destructor.</dd> 
<dt><b>QmcDesc(pmID pmid);</b></dt> 
<dd>Construct a container for the descriptor for <i>pmid</i>. The descriptor is obtained from the current <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) context using <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</dd>
</dl> <h2>DESCRIPTION</h2>
<dl> 
<dt><b>int status() const;</b></dt> 
<dd>A status less than zero indicates that the descriptor could not be obtained, the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) error is encoded in the result.</dd> 
<dt><b>pmID id() const;</b></dt> 
<dd>Return the <b>pmID</b> for this descriptor.</dd> 
<dt><b>pmDesc desc() const;</b></dt> 
<dd>Return a copy of the actual metric descriptor.</dd> 
<dt><b>const pmDesc *descPtr() const;</b></dt> 
<dd>Return a pointer to the actual descriptor to avoid using a pointer to a temporary.</dd>
</dl> <h2>UNITS</h2>
<dl> 
<dt><b>const QString &amp;units() const;</b></dt> 
<dd>The complete unit string for this descriptor.</dd> 
<dt><b>const QString &amp;shortUnits() const;</b></dt> 
<dd>The unit string using abbreviations.</dd> 
<dt><b>bool useScaleUnits() const;</b></dt> 
<dd>Returns <b>true</b> if the units have been set by a call to <b>QmcDesc::setScaleUnits</b>.</dd> 
<dt><b>const pmUnits &amp;scaleUnits() const;</b></dt> 
<dd>Return the scaling units for this descriptor.</dd> 
<dt><b>void setScaleUnits(const pmUnits &amp;units);</b></dt> 
<dd>Set the scaling units for this descriptor.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Error messages are generated using <b>pmprintf</b>(3) but are not flushed. It is the responsibility of the user to call <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3) to output any messages.</p>
<p>Additional diagnostics may be activated by adding the option <b>pmc</b> to the global debugging specification, as described in <b>pmSetDebug</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-qmc/">QMC</a></b>(3), <b><a href="/docs/linux/man/3-pmflush/">pmflush</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) and <b>pmprintf</b>(3).</p>
