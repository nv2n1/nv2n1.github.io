---
title: "SWISS::OXs(3)"
name: "swiss-oxs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-oxs/"
description: "SWISS::OXs"
---

<p>SWISS::OXs</p> <h2>Description</h2>
<p><b>SWISS::OXs</b> represents the OX lines within an SWISS-PROT + TrEMBL entry as specified in the user manual <br/> http://www.expasy.org/sprot/userman.html . The OXs object is a container object which holds a list of SWISS::OX objects for each currently permitted taxonomic resource.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;NCBI_TaxID&quot;</dt> 
<dd> <pre>  A ListBase object which holds a list of tax ids.
    </pre> </dd>
</dl> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 

</dl> <h2>Example</h2>
<pre>  $taxid = new SWISS::OX;
  $taxid-&gt;text('1234');
  $entry-&gt;OXs-&gt;NCBI_TaxID()-&gt;add($taxid);
  foreach my $taxid ($entry-&gt;OXs-&gt;NCBI_TaxID()-&gt;elements()) {
    print $taxid-&gt;text, &quot;\n&quot;;
  }
</pre> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 129:</dt> 
<dd>=back doesn't take any parameters, but you said =back =head1 Methods</dd>
</dl>
