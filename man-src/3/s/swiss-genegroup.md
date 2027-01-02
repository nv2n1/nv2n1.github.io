---
title: "SWISS::GeneGroup(3)"
name: "swiss-genegroup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-genegroup/"
description: "SWISS::GeneGroup.pm"
---

<p>SWISS::GeneGroup.pm</p> <h2>Description</h2>
<p>A <b>SWISS::GeneGroup</b> object contain all synonyms for a given gene name. See <b>SWISS::GNs</b> for a description of the gene name format.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p>
<p>(also implements many methods from SWISS::ListBase.pm)</p> <h2>Attributes</h2>
<dl> 
<dt>&quot;Names&quot;</dt> 
<dd> <pre>  Each list element is a SWISS::GN object, describing a primary name
  or synonym. Concatenation of Name and Synonyms lists.
    </pre> </dd> 
<dt>&quot;OLN&quot;</dt> 
<dd> <pre>  Each list element is a SWISS::GN object, describing an
  OrderedLocusName.
    </pre> </dd> 
<dt>&quot;ORFNames&quot;</dt> 
<dd> <pre>  Each list element is a SWISS::GN object, describing an ORFName.
    </pre> </dd>
</dl> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 

</dl> <h3>Specific methods</h3>
<dl> 
<dt>Name</dt> 
<dd>Returns the Name (primary name).</dd> 
<dt>Synonyms</dt> 
<dd>Returns the Synonyms.</dd> 
<dt>elements</dt> 
<dd> <pre>  Concatenates all elements from Names, OLN and ORFNames in
  a single array.
    </pre> </dd>
</dl> <h3>List manipulation methods</h3>
<p>Since GeneGroup was a previous implementation of SWISS::ListBase, the list manipulation methods below are provided to facilitate compatibility.</p>
<dl> 
<dt>size</dt> 
 
<dt>isEmpty</dt> 
 
<dt>elements</dt> 
 
<dt>filter</dt> 
 
<dt>get <i>(deprecated)</i></dt> 
 
<dt>head <i>(deprecated)</i></dt> 
 
<dt>tail <i>(deprecated)</i></dt> 
 
<dt>item <i>(deprecated)</i></dt> 
 
<dt>push <i>(deprecated)</i></dt> 
 
<dt>pop <i>(deprecated)</i></dt> 
 
<dt>shift <i>(deprecated)</i></dt> 
 
<dt>splice <i>(deprecated)</i></dt> 
 
<dt>unshift <i>(deprecated)</i></dt> 
 
<dt>set <i>(deprecated)</i></dt> 
 
<dt>add <i>(deprecated)</i></dt> 

</dl>
