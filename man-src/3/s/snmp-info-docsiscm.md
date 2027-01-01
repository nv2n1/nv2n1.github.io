---
title: "SNMP::Info::DocsisCM(3)"
name: "snmp-info-docsiscm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-docsiscm/"
description: "SNMP::Info::DocsisCM – SNMP Interface for DOCSIS Cable Modems"
---

<p>SNMP::Info::DocsisCM – SNMP Interface for DOCSIS Cable Modems</p> <h2>DESCRIPTION SNMP::Info::DocsisCM is a subclass of SNMP::Info that provides info about a given cable modem. Extracts data from the sysDescr, which is mandated in the DOCSIS specification to match &quot;HW_REV: &lt;value&gt;; VENDOR: &lt;value&gt;; BOOTR: &lt;value&gt;; SW_REV: &lt;value&gt;; MODEL: &lt;value&gt;&quot;</h2> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<p>None.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$cm-&gt;<b>vendor()</b></dt> 
<dd>Returns the vendor of the cable modem.</dd> 
<dt>$cm-&gt;<b>model()</b></dt> 
<dd>Returns the model of the cable modem.</dd> 
<dt>$cm-&gt;<b>os()</b></dt> 
<dd>Returns 'cm', as the actual os is vendor and model dependent.</dd> 
<dt>$cm-&gt;<b>os_ver()</b></dt> 
<dd>Returns the version of the software, extracted from the SW_REV field.</dd>
</dl>
