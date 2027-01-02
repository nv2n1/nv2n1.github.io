---
title: "Bio::MAGE::Tools::MGEDOntologyPropertyEntry(3)"
name: "bio-mage-tools-mgedontologypropertyentry"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-tools-mgedontologypropertyentry/"
description: "Bio::MAGE::Tools::MGEDOntologyPropertyEntry"
---

<h2>Bio::MAGE::Tools::MGEDOntologyPropertyEntry</h2> <h3>SYNOPSIS</h3>
<p>Bio::MAGE::Tools::MGEDOntologyPropertyEntry is a concrete class.</p>

<pre>  Superclass is:
    Bio::MAGE::Tools::MGEDOntologyEntry
  Subclasses are:
    none
</pre> <h3>DESCRIPTION</h3>
<p>This provides functionaliy for an ontology-aware OntologyEntry class for entries of type Property.</p> <h3>ATTRIBUTES</h3>
<p>Attributes are simple data types that belong to a single instance of a class. In the Perl implementation of the MAGE-OM classes, the interface to attributes is implemented using separate setter and getter methods for each attribute.</p>
<dl> 
<dt>propertyType</dt> 
<dd>Store the type of the property</dd> 
<dt>mgedOntologyProperty</dt> 
<dd>Stores the name of the equivalent class or property in the MGED Ontology for this OntologyEntry</dd>
</dl> <h2>BUGS</h2>
<p>Please send bug reports to mged-mage@lists.sf.net</p> <h2>AUTHOR</h2>
<p>Eric W. Deutsch (edeutsch@systemsbiology.org)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 317:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
