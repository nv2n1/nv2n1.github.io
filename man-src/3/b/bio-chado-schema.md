---
title: "Bio::Chado::Schema(3)"
name: "bio-chado-schema"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-chado-schema/"
description: "Bio::Chado::Schema – A standard DBIx::Class layer for the Chado database schema."
---

<p>Bio::Chado::Schema – A standard DBIx::Class layer for the Chado database schema.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Chado::Schema;
  my $chado = Bio::Chado::Schema-&gt;connect( $dsn, $user, $password );
  print "number of rows in feature table: ",
        $chado-&gt;resultset('Sequence::Feature')-&gt;count,
        "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This is a standard object-relational mapping layer for use with the GMOD Chado database schema. This layer is implemented with DBIx::Class, generated with the help of the very fine DBIx::Class::Schema::Loader module.</p>
<p>Chado is an open-source modular database schema for biological data. It is divided into several notional &quot;modules&quot;, which are reflected in the namespace organization of this package. Note that modules in the Chado context refers to sets of tables, they are not modules in the Perl sense.</p> <h2>GETTING STARTED</h2>
<p>To learn how to use this DBIx::Class ORM layer, a good starting point is the DBIx::Class::Manual.</p> <h2>CHADO MODULES COVERED BY THIS PACKAGE</h2>
<p>Bio::Chado::Schema::CellLine</p>
<p>Bio::Chado::Schema::Companalysis</p>
<p>Bio::Chado::Schema::Composite</p>
<p>Bio::Chado::Schema::Contact</p>
<p>Bio::Chado::Schema::Cv</p>
<p>Bio::Chado::Schema::Expression</p>
<p>Bio::Chado::Schema::General</p>
<p>Bio::Chado::Schema::Genetic</p>
<p>Bio::Chado::Schema::Library</p>
<p>Bio::Chado::Schema::Mage</p>
<p>Bio::Chado::Schema::Map</p>
<p>Bio::Chado::Schema::NaturalDiversity</p>
<p>Bio::Chado::Schema::Organism</p>
<p>Bio::Chado::Schema::Phenotype</p>
<p>Bio::Chado::Schema::Phylogeny</p>
<p>Bio::Chado::Schema::Project</p>
<p>Bio::Chado::Schema::Pub</p>
<p>Bio::Chado::Schema::Sequence</p>
<p>Bio::Chado::Schema::Stock</p> <h2>CHADO VERSIONS</h2>
<p>Basically, BCS has always followed the SVN HEAD of Chado, since it's on a much faster release cycle than Chado itself.</p>
<p>Most users will not experience incompatibilities using the most recent versions of Bio::Chado::Schema with older Chado installations. However, if you encounter problems using Bio::Chado::Schema with an older Chado schema, you may want to try downgrading to an earlier version of Bio::Chado::Schema. The following rough equivalencies hold between BCS and Chado versions:</p>

<pre>  Chado 1.2   --  BCS 0.09000
  Chado 1.11  --  BCS 0.05801
  Chado 1.1   --  BCS 0.05801
  older       --  BCS 0.03100
</pre> <h2>SCHEMA OBJECT METHODS</h2> <h3>get_cvterm( &quot;$cv_name:$cvterm_name&quot; ) OR get_cvterm( $cv_name, $cvterm_name )</h3>
<p>Convenience method to for finding single cvterms based on the text name of the CV and the term. The cvterm objects found with this method are cached in the schema object itself. Thus, you only use this function in the (relatively common) scenario in which you just need convenient access to a handful of different cvterms.</p> <h3>get_cvterm_or_die</h3>
<p>Same as get_cvterm above, but dies with a &quot;not found&quot; message if the cvterm is not found. This is convenient when you don't want to be bothered with checking the return value of &quot;get_cvterm&quot;, which for me is most of the time.</p> <h2>CLASS METHODS</h2> <h3>plugin_add_relationship( 'ChadoModule::SourceName', 'reltype', @args )</h3>
<p>Sometimes application-specific plugins need to add relationships to the core BCS classes. It can't just be done normally from inside the classes of the plugins, you need to use this method.</p>
<p>Example: Bio::Chado::Schema::Result::MyApp::SpecialThing belongs_to the core BCS Organism::Organism, and you would like to be able to call &quot;$organism-&gt;myapp_specialthings&quot; on organisms to get their associated SpecialThings.</p>

<pre>    package Bio::Chado::Schema::MyApp::Result::SpecialThing;
    # ( do table and column definitions and so forth here )
    Bio::Chado::Schema-&gt;plugin_add_relationship(
        'Organism::Organism', 'has_many', (
            &quot;myapp_specialthings&quot;,
            &quot;Bio::Chado::Schema::MyApp::Result::Foo&quot;,
            { &quot;foreign.organism_id&quot; =&gt; &quot;self.organism_id&quot; },
            { cascade_copy =&gt; 0, cascade_delete =&gt; 0 },
        );
    );
</pre> <h2>AUTHOR</h2>
<p>Robert Buels, &lt;rmb32@cornell.edu&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Naama Menda, &lt;nm249@cornell.edu&gt;</p>
<p>Aureliano Bombarely, &lt;ab782@cornell.edu&gt;</p>
<p>Jonathan &quot;Duke&quot; Leto, &lt;jonathan@leto.net&gt;</p>
