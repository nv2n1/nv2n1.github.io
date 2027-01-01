---
title: "Ocsinventory::Agent::XML::Inventory(3)"
name: "ocsinventory-agent-xml-inventory"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocsinventory-agent-xml-inventory/"
description: "Ocsinventory::Agent::XML::Inventory – the XML abstraction layer"
---

<p>Ocsinventory::Agent::XML::Inventory – the XML abstraction layer</p> <h2>DESCRIPTION</h2>
<p>OCS Inventory uses XML for the data transmission. The module is the abstraction layer. It's mostly used in the backend module where it called $inventory in general.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd>The usual constructor.</dd> 
<dt><b>initialise()</b></dt> 
<dd>Runs the backend modules to initialise the data.</dd> 
<dt><b>getContent()</b></dt> 
<dd>Return the inventory as a XML string.</dd> 
<dt><b>printXML()</b></dt> 
<dd>Only for debugging purpose. Print the inventory on STDOUT.</dd> 
<dt><b>writeXML()</b></dt> 
<dd>Save the generated inventory as an XML file. The 'local' key of the config is used to know where the file as to be saved.</dd> 
<dt><b>processChecksum()</b></dt> 
<dd>Compute the &lt;CHECKSUM/&gt; field. This information is used by the server to know which parts of the XML have changed since the last inventory. <p>The is done thank to the last_file file. It has MD5 prints of the previous inventory.</p> </dd> 
<dt><b>saveLastState()</b></dt> 
<dd>At the end of the process IF the inventory was saved correctly, the last_state is saved.</dd> 
<dt><b>addSection()</b></dt> 
<dd>A generic way to save a section in the inventory. Please avoid this solution.</dd> 
<dt><b>feedSection()</b></dt> 
<dd>Add information in inventory.</dd>
</dl>
