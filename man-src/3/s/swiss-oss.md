---
title: "SWISS::OSs(3)"
name: "swiss-oss"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-oss/"
description: "SWISS::OSs"
---

<p>SWISS::OSs</p> <h2>Description</h2>
<p><b>SWISS::OSs</b> represents the OS lines within an SWISS-PROT + TrEMBL entry as specified in the user manual <br/> http://www.expasy.org/sprot/userman.html . The OSs object is a container object which holds a list of SWISS::OS objects.</p>
<p>n.b. entries from distinct species are not merged anymore, OSs will therefore only contain one OS (OS is still divided into a list of OS elements to keep compatibility with old code)!</p> <h2>Inherits from</h2>
<p>SWISS::ListBase.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;list&quot;</dt> 
<dd> <pre>  Each list element is a SWISS::OS object.
    </pre> </dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 

</dl>
