---
title: "Bio::Species(3)"
name: "bio-species"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-species/"
description: "Bio::Species – Generic species object."
---

<p>Bio::Species – Generic species object.</p> <h2>SYNOPSIS</h2>
<pre><code>    $species = Bio::Species-&gt;new(-classification =&gt; [@classification]);
                                    # Can also pass classification
                                    # array to new as below
    $species-&gt;classification(qw( sapiens Homo Hominidae
                                 Catarrhini Primates Eutheria
                                 Mammalia Vertebrata Chordata
                                 Metazoa Eukaryota ));
    $genus = $species-&gt;genus();
    $bi = $species-&gt;binomial();     # $bi is now "Homo sapiens"
    # For storing common name
    $species-&gt;common_name("human");
    # For storing subspecies
    $species-&gt;sub_species("accountant");</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE: This class is planned for deprecation in favor of the simpler Bio::Taxon.</b> <b>Please use that class instead.</b></p>
<p>Provides a very simple object for storing phylogenetic information. The classification is stored in an array, which is a list of nodes in a phylogenetic tree. Access to getting and setting species and genus is provided, but not to any of the other node types (eg: &quot;phylum&quot;, &quot;class&quot;, &quot;order&quot;, &quot;family&quot;). There's plenty of scope for making the model more sophisticated, if this is ever needed.</p>
<p>A methods are also provided for storing common names, and subspecies.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>James Gilbert email <b>jgrg@sanger.ac.uk</b></p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala, bix@sendu.me.uk Chris Fields, cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Species-&gt;new(-classification =&gt; \@class)
 Function: Build a new Species object
 Returns : Bio::Species object
 Args    : -ncbi_taxid     =&gt; NCBI taxonomic ID (optional)
           -classification =&gt; arrayref of classification
</pre> <h3>classification</h3>
<pre> Title   : classification
 Usage   : $self-&gt;classification(@class_array);
           @classification = $self-&gt;classification();
 Function: Get/set the lineage of this species. The array provided must be in
           the order ... ---&gt; SPECIES, GENUS ---&gt; KINGDOM ---&gt; etc.
 Example : $obj-&gt;classification(qw( 'Homo sapiens' Homo Hominidae
           Catarrhini Primates Eutheria Mammalia Vertebrata
           Chordata Metazoa Eukaryota));
 Returns : Classification array
 Args    : Classification array 
                 OR
           A reference to the classification array. In the latter case
           if there is a second argument and it evaluates to true,
           names will not be validated. NB: in any case, names are never
           validated anyway.
</pre> <h3>ncbi_taxid</h3>
<pre> Title   : ncbi_taxid
 Usage   : $obj-&gt;ncbi_taxid($newval)
 Function: Get/set the NCBI Taxon ID
 Returns : the NCBI Taxon ID as a string
 Args    : newvalue to set or undef to unset (optional)
</pre> <h3>common_name</h3>
<pre> Title   : common_name
 Usage   : $self-&gt;common_name( $common_name );
           $common_name = $self-&gt;common_name();
 Function: Get or set the common name of the species
 Example : $self-&gt;common_name('human')
 Returns : The common name in a string
 Args    : String, which is the common name (optional)
</pre> <h3>division</h3>
<pre> Title   : division
 Usage   : $obj-&gt;division($newval)
 Function: Genbank Division for a species
 Returns : value of division (a scalar)
 Args    : value of division (a scalar)
</pre> <h3>species</h3>
<pre> Title   : species
 Usage   : $self-&gt;species( $species );
           $species = $self-&gt;species();
 Function: Get or set the species name.
           Note that this is  NOT genus and species
           -- use $self-&gt;binomial() for that.
 Example : $self-&gt;species('sapiens');
 Returns : species name as string (NOT genus and species)
 Args    : species name as string (NOT genus and species)
</pre> <h3>genus</h3>
<pre> Title   : genus
 Usage   : $self-&gt;genus( $genus );
           $genus = $self-&gt;genus();
 Function: Get or set the scientific genus name.
 Example : $self-&gt;genus('Homo');
 Returns : Scientific genus name as string
 Args    : Scientific genus name as string
</pre> <h3>sub_species</h3>
<pre> Title   : sub_species
 Usage   : $obj-&gt;sub_species($newval)
 Function: Get or set the scientific subspecies name.
 Returns : value of sub_species
 Args    : newvalue (optional)
</pre> <h3>variant</h3>
<pre> Title   : variant
 Usage   : $obj-&gt;variant($newval)
 Function: Get/set variant information for this species object (strain,
           isolate, etc).
 Example : 
 Returns : value of variant (a scalar)
 Args    : new value (a scalar or undef, optional)
</pre> <h3>binomial</h3>
<pre> Title   : binomial
 Usage   : $binomial = $self-&gt;binomial();
           $binomial = $self-&gt;binomial('FULL');
 Function: Returns a string &quot;Genus species&quot;, or &quot;Genus species subspecies&quot;,
           if the first argument is 'FULL' (and the species has a subspecies).
 Args    : Optionally the string 'FULL' to get the full name including
           the subspecies.
 Note    : This is just munged from the taxon() name
</pre> <h3>validate_species_name</h3>
<pre> Title   : validate_species_name
 Usage   : $result = $self-&gt;validate_species_name($string);
 Function: Validate the species portion of the binomial
 Args    : string
 Notes   : The string following the &quot;genus name&quot; in the NCBI binomial is so
           variable that it's not clear that this is a useful function. Consider
           the binomials &quot;Simian 11 rotavirus (serotype 3 / strain
           SA11-Patton)&quot;, or &quot;St. Thomas 3 rotavirus&quot;, straight from GenBank.
           This is particularly problematic in microbes and viruses. As such,
           this isn't actually used automatically by any Bio::Species method.
</pre> <h3>organelle</h3>
<pre> Title   : organelle
 Usage   : $self-&gt;organelle( $organelle );
           $organelle = $self-&gt;organelle();
 Function: Get or set the organelle name
 Example : $self-&gt;organelle('Chloroplast')
 Returns : The organelle name in a string
 Args    : String, which is the organelle name
 Note    : TODO: We currently do not know where the organelle definition will
           eventually go.  This is stored in the source seqfeature, though,
           so the information isn't lost.
</pre> <h3>Delegation</h3>
<p>The following methods delegate to the internal Bio::Taxon instance. This is mainly to allow code continue using older methods, with the mind to migrate to using Bio::Taxon and related methods when this class is deprecated.</p> <h3>taxon</h3>
<pre> Title    : taxon
 Usage    : $obj-&gt;taxon
 Function : retrieve the internal Bio::Taxon instance
 Returns  : A Bio::Taxon. If one is not previously set,
            an instance is created lazily
 Args     : Bio::Taxon (optional)
</pre> <h3>tree</h3>
<pre> Title    : tree
 Usage    : $obj-&gt;tree
 Function : Returns a Bio::Tree::Tree object
 Returns  : A Bio::Tree::Tree. If one is not previously set,
            an instance is created lazily
 Args     : Bio::Tree::Tree (optional)
</pre>
