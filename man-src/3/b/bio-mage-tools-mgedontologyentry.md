---
title: "Bio::MAGE::Tools::MGEDOntologyEntry(3)"
name: "bio-mage-tools-mgedontologyentry"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-tools-mgedontologyentry/"
description: "Bio::MAGE::Tools::MGEDOntologyEntry"
---

<h2>Bio::MAGE::Tools::MGEDOntologyEntry</h2> <h3>SYNOPSIS</h3>
<pre>  Bio::MAGE::Tools::MGEDOntologyEntry is an abstract class.
  Superclass is:
    Bio::MAGE::Tools::OntologyEntry
  Subclasses are:
    Bio::MAGE::Tools::MGEDOntologyClassEntry
    Bio::MAGE::Tools::MGEDOntologyPropertyEntry
</pre> <h3>DESCRIPTION</h3>
<p>This is an abstract class for MGEDOntologyClassEntry and MGEDOntologyPropertyEntry with very little mind of its own.</p> <h3>ATTRIBUTES</h3>
<p>Attributes are simple data types that belong to a single instance of a class. In the Perl implementation of the MAGE-OM classes, the interface to attributes is implemented using separate setter and getter methods for each attribute.</p>
<dl> 
<dt>isAssignable</dt> 
<dd>Stores whether the represented MGED Ontology concept needs to get a value assigned before use or not. (static feature)</dd> 
<dt>isAssigned</dt> 
<dd>Stores whether an assignable concept has been assigned a value or not (dynamic feature)</dd> 
<dt>errorMessage</dt> 
<dd>Stores a possible error message that arose while trying to set the category or more likely value attributes of this class.</dd> 
<dt>assignableValues</dt> 
<dd>Stores the list of values that can be assigned to this category</dd>
</dl> <h2>BUGS</h2>
<p>Please send bug reports to mged-mage@lists.sf.net</p> <h2>AUTHOR</h2>
<p>Eric W. Deutsch (edeutsch@systemsbiology.org)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 283:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
