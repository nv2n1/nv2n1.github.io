---
title: "SWISS::GN(3)"
name: "swiss-gn"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-gn/"
description: "SWISS::GN.pm"
---

<p>SWISS::GN.pm</p> <h2>Description</h2>
<p><b>SWISS::GN</b> represents one gene name from the GN line. The container object for several synonym gene names is SWISS::GeneGroup.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;text&quot;</dt> 
<dd>One gene name.</dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 

</dl> <h3>Reading/Writing methods</h3>
<dl> 
<dt>toMixedCase(@regexps)</dt> 
<dd>Convert gene names to mixed case, according to one or more regular expressions. This is typically useful for converting uppercase ORF numbers to mixed case. E.g. the E.coli gene &quot;B1563&quot; converted with the regexp '(b(\d{4}(\.\d)?))' will yield the gene name &quot;b1563&quot;. The method also supports fused gene names, e.g. &quot;B0690/B0691&quot; is converted to &quot;b0690/b0691&quot;. The method changes the text of the SWISS::GN object and also returns the new text value.</dd>
</dl>
