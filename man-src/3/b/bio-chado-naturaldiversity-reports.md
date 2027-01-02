---
title: "Bio::Chado::NaturalDiversity::Reports(3)"
name: "bio-chado-naturaldiversity-reports"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-chado-naturaldiversity-reports/"
description: "Bio::Chado::NaturalDiversity::Reports – Collection of functions for formatting Chado stock related data"
---

<p>Bio::Chado::NaturalDiversity::Reports – Collection of functions for formatting Chado stock related data</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Chado::NaturalDiversity::Reports
  my $sreport = Bio::Chado::NaturalDiversity::Reports-&gt;new;
  my $data = $sreport-&gt;phenotypes_by_trait($phenotypes);</code></pre><h2>DESCRIPTION</h2>
<p>A collection of functions for formatting Chado stock related data in different data structures which can be useful for passing to different programs and software. Because the Chado stock table is the key for storing samples subjected to genotyping and phenotyping experiments, it interacts with several other Chado modules, such as NaturalDiversity for storing the experiment data, Project for storing the metadata about the experiments, Phenotype for the phenotyping values Genotype for the genotyping values.</p>
<p>This module generates several reports for easier access to such data.</p>
<p>Note that all data reports heavily rely on the Natural Diversity schema. The results in each report may differ based on how the experiment data is stored in the databse.</p>
<p>There is no one correct way of loading phenotyping and genotyping data in this module, however there are some examples for 'best practice' in the GMOD Wiki (http://gmod.org/wiki/Chado_Natural_Diversity_Module)</p> <h2>METHODS</h2> <h3>new</h3>
<p>Make a new Reports object.</p> <h3>phenotypes_by_trait</h3>
<pre>  Usage: $self-&gt;phenotypes_by_trait($phenotype_rs , { %args } )
  Desc:  generate a report of phenotype values by trait name/accession
  Args:  an arrayref of L&lt;Bio::Chado::Schema::Result::Phenotype::Phenotype&gt; ResultSets
         [optional] list of args to filter the report. Currently supported args are
  Ret:   arrayref of tab delimited data
</pre>
