---
title: "go-perl(3)"
name: "go-perl"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-perl/"
description: "go-perl – perl modules for GO and other OBO ontologies"
---

<p>go-perl – perl modules for GO and other OBO ontologies</p> <h2>SYNOPSIS</h2>
<pre><code>  # ** FETCHING GRAPH OBJECTS FROM AN ONTOLOGY FILE **
  use GO::Parser;
  my $parser = new GO::Parser({handler=&gt;'obj'}); # create parser object
  $parser-&gt;parse("gene_ontology.obo"); # parse file -&gt; objects
  my $graph = $parser-&gt;handler-&gt;graph;  # get L&lt;GO::Model::Graph&gt; object
  my $term = $graph-&gt;get_term("GO:0001303");   # fetch a term by ID
  printf "Got term: %s %s\n", $term-&gt;acc, $term-&gt;name;
  my $ancestor_terms =
    $graph-&gt;get_recursive_parent_terms($term-&gt;acc);
  foreach my $anc_term (@$ancestor_terms) {
    printf "  Ancestor term: %s %s\n", $anc_term-&gt;acc, $anc_term-&gt;name;
  }
  # ** FROM THE COMMAND LINE ** (requires go-dev/xml)
  go2xml gene_ontology.obo | xsltproc $GO_ROOT/xml/xsl/my-transform.xsl -</code></pre><h2>DESCRIPTION</h2>
<p>go-perl is part of the go-dev code distribution. It is also available as a separate library in its own right.</p>
<p>go-perl is a collection of perl modules for working with ontologies and data, in particular the Gene Ontology and other Open Bio-Ontologies. For background on these projects, see</p>
<p>http://www.geneontology.org</p>
<p>http://obo.sourceforge.net</p>
<p>go-perl provides the following functionality:</p>
<dl> 
<dt>parsers</dt> 
<dd>Biological ontologies and associated data come in assorted formats. See: <p>GO::Parser</p> </dd> 
<dt>handlers/writers</dt> 
<dd>All parsers are XML event based - they emit Obo-XML, which can be caught by different handlers. Some of these handlers effectively transform the parsed file into a different format or summary. <p>If you are not interested in generating XML, you can use an object handler, which will give you objects for traversing an ontology; see below</p> </dd> 
<dt>a graph-based object model</dt> 
<dd>Biological ontologies typically have graph-based structures (DAGs). go-perl provides a perl object model representing ontologies and associations to ontologies. Classes include: <p>GO::Model::Term -- a node/term within an ontology</p> <p>GO::Model::Graph -- collection of terms and the relationships between them</p> <p>GO::Model::Relationship -- a typed relationship between two terms</p> <p>GO::Model::Xref -- a database xref, for a term or any other object</p> <p>GO::Model::Association -- an association between a term and a gene product</p> <p>GO::Model::GeneProduct -- a gene or product of a gene or similar annotated entity</p> <p>GO::Model::Evidence -- supporting evidence for an association</p> <p>GO::Model::Seq -- a biological sequence of residues for a gene product</p> </dd>
</dl> <h3>SIMPLE PROGRAMMERS INTERFACE</h3>
<p>GO::Basic</p>
<p>simple procedural access to GO files</p> <h2>SCRIPTS</h2>
<p>These scripts come as part of the go-perl distribution</p>
<dl> 
<dt>map2slim</dt> 
<dd>Given a GO slim file, and a current ontology (in one or more files), this script will map a gene association file (containing annotations to the full GO) to the terms in the GO slim. The script can be used to either create a new gene association file, containing the most pertinent GO slim accessions, or in count-mode, in which case it will give distinct gene product counts for each slim term. <p>for full instructions, see map2slim</p> </dd> 
<dt>go-dag-summary.pl</dt> 
<dd>Generates a summary of the DAG structure of an ontology file <p>A row will be generated for every ontology in the file, with the following data columns:</p>  <pre>  input filename
  total no of terms
  total no of relationships
  total no of paths
  avg no of paths per term (p/t)
  maximum no of paths for any term
  ID of term with maximum no of paths
    </pre> <p>for full instructions, see go-dag-summary.pl</p> </dd> 
<dt>go-show-paths-to-root.pl</dt> 
<dd>Will show all possible paths from a term to the root/top in the ontology <p>for full instructions, see go-show-paths-to-root.pl</p> </dd> 
<dt>go-apply-xslt</dt> 
<dd>Will apply a GO XSL transform (by name) on an OBO-XML file <p>For a full list of XSLs available, see &lt;http://www.godatabase.org/xml/xsl&gt;</p> </dd> 
<dt>go-export-graph.pl</dt> 
<dd>Writes an obo file out as an ascii-tree, a graphviz PNG or other format <p>for full instructions, see go-export-graph.pl</p> </dd> 
<dt>go-show-assocs-by-node.pl</dt> 
<dd>given a GO ontology file and an association file and a term ID, will list all products associated to that ID <p>for full instructions, see go-show-assocs-by-node.pl</p> </dd> 
<dt>go-filter-subset.pl</dt> 
<dd>Exports a subset of an ontology from a file. The subset can be based on a specified set of IDs, a preset &quot;subset&quot; filter in the ontology file (eg a GO &quot;slim&quot; or subset), or a user-defined filter. <p>The subset can be exported in any format, including a graphical image</p> <p>for full instructions, see go-filter-subset.pl</p> </dd> 
<dt>go2fmt.pl</dt> 
<dd>generic file converter. This will convert any go/obo formatted file such as ontology files and association files and write output in some other format or report. See the full list of convenience scripts below. <p>for full instructions, see go2fmt.pl</p> </dd> 
<dt>go2chadoxml</dt> 
<dd>converts a file in any valid go/obo format to chadoxml. See also go2fmt.pl</dd> 
<dt>go2godb_prestore</dt> 
<dd>converts a file in any valid go/obo format to an xml format that is isomorphic to the GO MySQL Db schema, and can be loaded with DBIx::DBStag. See also go2fmt.pl</dd> 
<dt>go2error_report</dt> 
<dd>converts a file in any valid go/obo format to error_report. See also go2fmt.pl</dd> 
<dt>go2obo_test (alias: go2obo)</dt> 
<dd>converts a file in any valid go/obo format to obo. See also go2fmt.pl</dd> 
<dt>go2obo_html</dt> 
<dd>converts a file in any valid go/obo format to obo_html. See also go2fmt.pl</dd> 
<dt>go2obo_xml (alias: go2xml)</dt> 
<dd>converts a file in any valid go/obo format to obo_xml. See also go2fmt.pl</dd> 
<dt>go2owl</dt> 
<dd>converts a file in any valid go/obo format to owl. See also go2fmt.pl</dd> 
<dt>go2pathlist</dt> 
<dd>converts a file in any valid go/obo format to pathlist. See also go2fmt.pl</dd> 
<dt>go2prolog</dt> 
<dd>converts a file in any valid go/obo format to prolog. See also go2fmt.pl</dd> 
<dt>go2rdfxml</dt> 
<dd>converts a file in any valid go/obo format to rdfxml. See also go2fmt.pl</dd> 
<dt>go2summary</dt> 
<dd>converts a file in any valid go/obo format to summary. See also go2fmt.pl</dd> 
<dt>go2sxpr</dt> 
<dd>converts a file in any valid go/obo format to sxpr. See also go2fmt.pl</dd> 
<dt>go2tbl</dt> 
<dd>converts a file in any valid go/obo format to tbl. See also go2fmt.pl</dd> 
<dt>go2text_html</dt> 
<dd>converts a file in any valid go/obo format to text_html. See also go2fmt.pl</dd>
</dl> <h2>RELATED PACKAGES</h2>
<p>Download the full go-dev distribution for access to more functionality. go-perl is a subset of go-dev</p>
<p>go-dev includes the following:</p>
<dl> 
<dt>go-perl</dt> 
<dd>This package <p>http://www.godatabase.org/dev/go-perl/doc/go-perl-doc.html</p> </dd> 
<dt>go-db-perl</dt> 
<dd>Database API for use in conjunction with go-perl <p>Allows for loading of GO databases and fetching graph objects from the database</p> <p>http://www.godatabase.org/dev/go-db-perl/doc/go-db-perl-doc.html</p> <p>GO::AppHandle</p> </dd> 
<dt>amigo</dt> 
<dd>Ontology browser, written in perl <p>Requires installation of both go-perl and go-db-perl</p> </dd> 
<dt>java</dt> 
<dd>The DAG-Edit curation tool <p>http://www.godatabase.org/dev</p> </dd> 
<dt>xml</dt> 
<dd>DTDs for the Obo-XML format, and XSL stylesheets for converting to and from Obo-XML format <p>http://www.godatabase.org/dev/xml/doc/xml-doc.html</p> </dd> 
<dt>sql</dt> 
<dd>Schema and SQL code for the GO database <p>http://www.godatabase.org/dev/sql/doc/godb-sql-doc.html</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>(C) Chris Mungall 2000-2006</p>
<p>This module is free software. You may distribute under the same terms as perl itself.</p>
