---
title: "Bio::Chado::Schema::Util(3)"
name: "bio-chado-schema-util"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-chado-schema-util/"
description: "Bio::Chado::Schema::Util – utility functions shared by Bio::Chado::Schema objects"
---

<p>Bio::Chado::Schema::Util – utility functions shared by Bio::Chado::Schema objects</p> <h2>SYNOPSIS</h2>
<pre><code>  sub create_organismprops {
      my ($self, $props, $opts) = @_;
      # process opts
      $opts ||= {};
      $opts-&gt;{cv_name} = 'organism_property'
          unless defined $opts-&gt;{cv_name};
      return Bio::Chado::Schema::Util-&gt;create_props
          ( properties =&gt; $props,
            options    =&gt; $opts,
            row        =&gt; $self,
            prop_relation_name =&gt; 'organismprops',
          );
  }</code></pre><h2>DESCRIPTION</h2>
<p>Helper functions used by several schema classes.</p>
<p>Important Note: This package is located in the Schema.pm file as secondary package and it haven't a file for itself. Nevertheless, the use will be the same.</p> <h2>PACKAGE METHODS</h2> <h3>create_properties</h3>
<pre>  Usage: *::Util-&gt;create_properties( row =&gt; $self,
                                     properties =&gt; { baz =&gt; 2, foo =&gt; 'bar' },
                                     options =&gt; { cv_name =&gt; autocreate =&gt; 0, ...},
                                     prop_relation_name =&gt; 'organismprops',
                                   );
  Desc : Chado has a number of &lt;thing&gt;prop tables with a similar
         structure.  This utility function is used by a number of
         modules to create properties in these kinds of tables.
  Args : row =&gt; the DBIC row object to create properties for,
         prop_relation_name =&gt; the DBIC relation name for the
                               properties table to operate on,
                               e.g. 'featureprops',
         properties =&gt; hashref of { propname =&gt; value, ...},
         options =&gt; options hashref as:
             {
               autocreate =&gt; 0,
                  (optional) boolean, if passed, automatically create cv,
                  cvterm, and dbxref rows if one cannot be found for the
                  given featureprop name.  Default false.
               cv_name =&gt; cv.name to use for the given featureprops.
                          Defaults to 'feature_property',
               db_name =&gt; db.name to use for autocreated dbxrefs,
                          default 'null',
               allow_duplicate_values =&gt; default false.
                   If true, allow duplicate instances of the same cvterm
                   and value in the properties of the feature.  Duplicate
                   values will have different ranks.
               dbxref_accession_prefix =&gt; optional, default
                                          'autocreated:',
               definitions =&gt; optional hashref of:
                   { cvterm_name =&gt; definition,
                   }
                to load into the cvterm table when autocreating cvterms
             }
  Ret  : hashref of { propname =&gt; new row object in property table }
</pre> <h2>AUTHOR</h2>
<p>Robert Buels, &lt;rmb32@cornell.edu&gt;</p>
<p>Naama Menda, &lt;naama.menda@gmail.com&gt;</p>
