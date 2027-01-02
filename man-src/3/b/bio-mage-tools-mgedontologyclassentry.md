---
title: "Bio::MAGE::Tools::MGEDOntologyClassEntry(3)"
name: "bio-mage-tools-mgedontologyclassentry"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-mage-tools-mgedontologyclassentry/"
description: "Bio::MAGE::Tools::MGEDOntologyClassEntry"
---

<h2>Bio::MAGE::Tools::MGEDOntologyClassEntry</h2> <h3>SYNOPSIS</h3>
<pre>  use Bio::MAGE::Tools::MGEDOntologyClassEntry;
  use Bio::MAGE::Tools::MGEDOntologyHelper;
  use Bio::MAGE::QuantitationType::MeasuredSignal;
  my $mo_helper = Bio::MAGE::Tools::MGEDOntologyHelper-&gt;new(
                        sourceFile =&gt; 'MGEDOntology.owl',
                  );
  my $qt = Bio::MAGE::QuantitationType::MeasuredSignal-&gt;new(
             identifier =&gt; 'QT1',
             isBackground =&gt; 'false',
           );
  my $ont_entry = Bio::MAGE::Tools::MGEDOntologyClassEntry-&gt;new(
                    parentObject =&gt; $qt,
                    className =&gt; 'QuantitationType',
                    association =&gt; 'DataType',
                    values =&gt; {
                            DataType =&gt; 'float',
                            },
                    ontology =&gt; $mo_helper,
                  );
</pre> <h3>DESCRIPTION</h3>
<p>This provides functionaliy for an ontology-aware OntologyEntry class for entries of type Class.</p>
<p>Bio::MAGE::Tools::MGEDOntologyClassEntry is a concrete class.</p>
<p>Superclass is: Bio::MAGE::Tools::MGEDOntologyEntry</p>
<p>Subclasses are: none</p> <h3>ATTRIBUTES</h3>
<p>Attributes are simple data types that belong to a single instance of a class. In the Perl implementation of the MAGE-OM classes, the interface to attributes is implemented using separate setter and getter methods for each attribute.</p>
<dl> 
<dt>mgedOntologyClass</dt> 
<dd>Stores the name of the equivalent class or property in the MGED Ontology for this OntologyEntry</dd> 
<dt>isInstantiable</dt> 
<dd>Stores true if the class is an instantiable one.</dd> 
<dt>isInstantiable</dt> 
<dd>Contains a hash reference to a list of OM clases that are circular references which should only be followed one level.</dd>
</dl> <h2>BUGS</h2>
<p>Please send bug reports to the project mailing list: (mged-mage 'at' lists 'dot' sf 'dot' net)</p> <h2>AUTHOR</h2>
<p>Eric W. Deutsch (edeutsch 'at' systemsbiology 'dot' org) followup work by Jason E. Stewart (jasons 'at' cpan 'dot' org)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 655:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
