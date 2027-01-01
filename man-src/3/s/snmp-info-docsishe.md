---
title: "SNMP::Info::DocsisHE(3)"
name: "snmp-info-docsishe"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-docsishe/"
description: "SNMP::Info::DocsisHE – SNMP Interface for DOCS-IF-MIB and DOCS-IF3-MIB"
---

<p>SNMP::Info::DocsisHE – SNMP Interface for DOCS-IF-MIB and DOCS-IF3-MIB</p> <h2>AUTHOR</h2>
<p>Ryan Gasik</p> <h2>SYNOPSIS</h2>
<pre><code> my $cmts = new SNMP::Info(
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'cmts',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                          );
 # Get a list of modems off the DOCSIS CMTS
 my $modems = $cmts-&gt;docs_if_cmts_cm_status_inet_address()</code></pre><h2>DESCRIPTION SNMP::Info::DocsisHE is a subclass of SNMP::Info that provides information about the cable modems of a DOCSIS CMTS.</h2> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>DOCS-IF-MIB</i> Standard IETF MIBs for DOCSIS 1.1</dt> 
 
<dt><i>DOCS-IF3-MIB</i> CableLabs MIBs for DOCSIS 3</dt> 

</dl> <h2>GLOBALS</h2>
<p>None.</p> <h2>TABLE METHODS</h2>
<dl> 
<dt>$info-&gt;<b>docs_if3_cmts_cm_status_md_if_index()</b></dt> 
<dd>Returns reference to hash of the IfIndex associated with each cable modem. <p>(&quot;docsIf3CmtsCmRegStatusMdIfIndex&quot;)</p> </dd> 
<dt>$info-&gt;<b>docs_if_cmts_cm_status_inet_address_type()</b></dt> 
<dd>Returns reference to hash of the type of IP address (ie, IPv4, IPv6) associated with each cable modem <p>(&quot;docsIfCmtsCmStatusInetAddressType&quot;)</p> </dd> 
<dt>$info-&gt;<b>docs_if_cmts_cm_status_inet_address()</b></dt> 
<dd>Returns reference to hash of the IP address associated with each cable modem. <p>(&quot;docsIfCmtsCmStatusInetAddress&quot;)</p> </dd> 
<dt>$info-&gt;<b>docs_cmts_cm_down_channel_if_index()</b></dt> 
<dd>Returns reference to hash of the IfIndex of the down channel (for DOCSIS 1.1) or a down channel (DOCSIS 3+) associated with each cable modem. <p>(&quot;docsIfCmtsCmStatusDownChannelIfIndex&quot;)</p> </dd> 
<dt>$info-&gt;<b>docs_cmts_cm_up_channel_if_index()</b></dt> 
<dd>Returns reference to hash of the IfIndex of the up channel (for DOCSIS 1.1) or a up channel (DOCSIS 3+) associated with each cable modem. <p>(&quot;docsIfCmtsCmStatusUpChannelIfIndex&quot;)</p> </dd>
</dl>
