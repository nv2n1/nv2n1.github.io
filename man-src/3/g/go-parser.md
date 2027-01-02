---
title: "GO::Parser(3)"
name: "go-parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-parser/"
description: "GO::Parser – Module for parsing GO flat files; for examples of GO/OBO flatfile formats see:"
---

<pre>  GO::Parser     - parses all GO files formats and types
</pre> <h2>SYNOPSIS</h2>
<p>fetch GO::Model::Graph objects using a parser:</p><pre><code>  # Scenario 1: Getting objects from a file
  use GO::Parser;
  my $parser = new GO::Parser({handler=&gt;'obj',use_cache=&gt;1});
  $parser-&gt;parse("function.ontology");     # ontology
  $parser-&gt;parse("GO.defs");               # definitions
  $parser-&gt;parse("ec2go");                 # external refs
  $parser-&gt;parse("gene-associations.sgd"); # gene assocs
  # get GO::Model::Graph object
  my $graph = $parser-&gt;handler-&gt;graph;
  # Scenario 2: Getting OBO XML from a file
  use GO::Parser;
  my $parser = new GO::Parser({handler=&gt;'xml'});
  $parser-&gt;handler-&gt;file("output.xml");
  $parser-&gt;parse("gene_ontology.obo");
  # Scenario 3: Using an XSL stylesheet to convert the OBO XML
  use GO::Parser;
  my $parser = new GO::Parser({handler=&gt;'xml'});
  # xslt files are kept in in $ENV{GO_ROOT}/xml/xsl
  # (if $GO_ROOT is not set, defaults to install directory)
  $parser-&gt;xslt("oboxml_to_owl"); 
  $parser-&gt;handler-&gt;file("output.owl-xml");
  $parser-&gt;parse("gene_ontology.obo");
  # Scenario 4: via scripts
  my $cmd = "go2xml gene_ontology.obo | xsltproc my-transform.xsl -";
  my $fh = FileHandle-&gt;new("$cmd |") || die("problem initiating $cmd");
  while(&lt;$fh&gt;) { print $_ }
  $fh-&gt;close || die("problem running $cmd");</code></pre><h2>DESCRIPTION</h2>
<p>Module for parsing GO flat files; for examples of GO/OBO flatfile formats see:</p>
<p>&lt;ftp://ftp.geneontology.org/pub/go/ontology&gt;</p>
<p>&lt;ftp://ftp.geneontology.org/pub/go/gene-associations&gt;</p>
<p>For a description of the various file formats, see:</p>
<p>&lt;http://www.geneontology.org/GO.format.html&gt;</p>
<p>&lt;http://www.geneontology.org/GO.annotation.html#file&gt;</p>
<p>This module will generate XML events from a correctly formatted GO/OBO file</p> <h2>SEE ALSO</h2>
<p>This module is a part of go-dev, see:</p>
<p>&lt;http://www.godatabase.org/dev&gt;</p>
<p>for more details</p> <h2>PUBLIC METHODS</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $p = GO::Parser-&gt;new({format=&gt;'obo_xml',handler=&gt;'obj'});
           $p-&gt;parse(&quot;go.obo-xml&quot;);
           my $g = $p-&gt;handler-&gt;graph;
 Synonyms: 
 Function: creates a parser object
 Example : 
 Returns : GO::Parser
 Args    : a hashref of arguments:
            format: a format for which a parser exists
            handler: a format for which a perl handler exists
            use_cache: (boolean) see caching below
</pre> <h3>parse</h3>
<pre> Title   : parse
 Usage   : $p-&gt;parse($file);
 Synonyms: 
 Function: parses a file
 Example : 
 Returns : 
 Args    : str filename
</pre> <h3>handler</h3>
<pre> Title   : handler
 Usage   : my $handler = $p-&gt;handler;
 Synonyms: 
 Function: gets/sets a GO::Handler object
 Example : 
 Returns : L&lt;GO::Handlers::base&gt;
 Args    : L&lt;GO::Handlers::base&gt;
</pre> <h2>FORMATS</h2>
<p>This module is a front end wrapper for a number of different GO/OBO formats - see the relevant module documentation below for details.</p>
<p>The full list of parsers can be found in the go-perl/GO/Parsers/ directory</p>
<dl> 
<dt>obo_text</dt> 
<dd>Files with suffix &quot;.obo&quot; <p>This is a new file format replacement for the existing GO flat file formats. It handles ontologies, definitions and xrefs (but not associations)</p> </dd> 
<dt>go_ont</dt> 
<dd>Files with suffix &quot;.ontology&quot; <p>These store the ontology DAGs</p> </dd> 
<dt>go_def</dt> 
<dd>Files with suffix &quot;.defs&quot;</dd> 
<dt>go_xref</dt> 
<dd>External database references for GO terms <p>Files with suffix &quot;2go&quot; (eg ec2go, metacyc2go)</p> </dd> 
<dt>go_assoc</dt> 
<dd>Annotations of genes or gene products using GO <p>Files with prefix &quot;gene-association.&quot;</p> </dd> 
<dt>obo_xml</dt> 
<dd>Files with suffix &quot;.obo.xml&quot; or &quot;.obo-xml&quot; <p>This is the XML version of the OBO flat file format above</p> <p>See &lt;http://www.godatabase.org/dev/xml/doc/xml-doc.html&gt;</p> </dd> 
<dt>obj_yaml</dt> 
<dd>A YAML dump of the perl GO::Model::Graph object. You need YAML from CPAN for this to work</dd> 
<dt>obj_storable</dt> 
<dd>A dump of the perl GO::Model::Graph object. You need Storable from CPAN for this to work. This is intended to cache objects on the filesystem, for fast access. The obj_storable representation may not be portable</dd>
</dl> <h3>PARSING ARCHITECTURE</h3>
<p>Each parser fires XML <b>events</b>. The XML events are known as <b>Obo-XML</b>.</p>
<p>These XML events can be <b>caught</b> by a handler written in perl, or they can be caught by an XML parser written in some other language, or by using XSL stylesheets.</p>
<p>go-dev comes with a number of stylesheets in the <br/> go-dev/xml/xsl directory</p>
<p>Anything that catches these XML events is known as a <b>handler</b></p>
<p>go-perl comes with some standard perl XML handlers, in addition to some standard XSL stylesheets. These can be found in the <b>go-dev/go-perl/GO/Handlers</b> directory</p>
<p>If you are interested in getting perl <b>objects</b> from files then you will want the <b>obj</b> handler, which gives back GO::Model::Graph objects</p>
<p>The parsing architecture gives you the option of using the go-perl object model, or just parsing the XML events directly</p>
<p>If you are using the go-db-perl library, the load-go-into-db.pl script will perform the following processes when loading files into the database</p>
<dl> 
<dt>Obo-XML events fired using GO::Parser::* classes</dt> 
 
<dt>Obo-XML transformed into godb xml using oboxml_to_godb_prestore.xsl</dt> 
 
<dt>godb_prestore.xml stored in database using generic loader</dt> 

</dl> <h3>Obo-XML</h3>
<p>The Obo-XML format DTD is stored in the go-dev/xml/dtd directory</p> <h3>HOW IT WORKS</h3>
<p>Currently the various parsers and perl event handlers use the <b>stag</b> module for this - see Data::Stag for more details, or http://stag.sourceforge.net</p> <h3>NESTED EVENTS</h3>
<p>nested events can be thought of as xml, without attributes; nested events can easily be turned into xml</p>
<p>events have a start, a body and an end</p>
<p>event handlers can *catch* these events and do something with them.</p>
<p>an object handler can turn the events into objects, centred around the GO::Model::Graph object; see GO::Handlers::obj</p>
<p>other handlers can catch the events and convert them into other formats, eg OWL or OBO</p>
<p>Or you can bypass the handler and get output as an XML stream - to do this, just run the go2xml script</p>
<p>a database loading event handler can catch the events and turn them into SQL statements, loading a MySQL or postgres database (see the go-db-perl library)</p>
<p>the advantage of an event based parsing architecture is that it is easy to build lightweight parsers, and heavy weight object models can be bypassed if preferred.</p> <h3>EXAMPLES</h3>
<p>To see examples of the events generated by the GO::Parser class, run the script go2xml; for example</p>

<pre>  go2xml function.ontology
</pre>
<p>on any GO-formatted flatfile</p>
<p>This also works on OBO-formatted files:</p>

<pre>  go2xml gene_ontology.obo
</pre>
<p>You can also use the script &quot;stag-parse.pl&quot; which comes with the Data::Stag distribution. for example</p>

<pre>  stag-parse.pl -p GO::Parsers::go_assoc_parser gene-association.fb
</pre> <h3>XSLT HANDLERS</h3>
<p>The full list can be found in the go-dev/xml/xsl directory</p> <h3>PERL HANDLERS</h3>
<p>see GO::Handlers::* for all the different handlers possible; more can be added dynamically.</p>
<p>you can either create the handler object yourself, and pass it as an argument, e.g.</p>

<pre>  my $apph    = new GO::AppHandle(-db=&gt;&quot;go&quot;);
  my $handler = new GO::Handlers::godb({apph=&gt;$apph});
  my $parser  = new GO::Parser({handler=&gt;$handler});
  $parser-&gt;parse(@files);
</pre>
<p>or you can use one of the registered handlers:</p>

<pre>  my $parser = new GO::Parser({handler=&gt;'db',
                               handler_args=&gt;{apph=&gt;$apph}});
</pre>
<p>or you can just do things from the command line</p>

<pre>  go2fmt.pl -w oboxml function.ontology
</pre>
<p>the registered perl handlers are as follows:</p>
<dl> 
<dt>obo_xml</dt> 
<dd>writes out OBO-XML (which is basically a straightforward conversion of the event stream into XML)</dd> 
<dt>obo_text</dt> 
 
<dt>go_ont</dt> 
<dd>legacy GO-ontology file format</dd> 
<dt>go_xref</dt> 
<dd>GO xref file, for linking GO terms to terms and dbxrefs in other ontologies</dd> 
<dt>go_defs</dt> 
<dd>legacy GO-definitions file format</dd> 
<dt>go_assoc</dt> 
<dd>GO association file format</dd> 
<dt>rdf</dt> 
<dd>GO XML-RDF file format</dd> 
<dt>owl</dt> 
<dd>OWL format (default: OWL-DL) <p>OWL is a W3C standard format for ontologies</p> <p>You will need the XSL files from the full go-dev distribution to run this; see the XML section in &lt;http://www.godatabase.org/dev&gt;</p> </dd> 
<dt>prolog</dt> 
<dd>prolog facts - you will need a prolog compiler/interpreter to use these. You can reason over these facts using Obol or the forthcoming Bio-LP project</dd> 
<dt>sxpr</dt> 
<dd>lisp style S-Expressions, conforming to the OBO-XML schema; you will need lisp to make full use of these. you can also do some nice stuff just within emacs (use lisp-mode and load an sxpr file into your buffer)</dd> 
<dt>godb</dt> 
<dd>this is actually part of the go-db-perl library, not the go-perl library <p>catches events and loads them into a database conforming to the GO database schema; see the directory go-dev/sql, as part of the whole go-dev distribution; or www.godatabase.org/dev/database</p> </dd> 
<dt>obj_yaml</dt> 
<dd>A YAML dump of the perl GO::Model::Graph object. You need YAML from CPAN for this to work</dd> 
<dt>obj_storable</dt> 
<dd>A dump of the perl GO::Model::Graph object. You need Storable from CPAN for this to work. This is intended to cache objects on the filesystem, for fast access. The obj_storable representation may not be portable</dd>
</dl> <h2>EXAMPLES OF DATATYPE TEXT FORMATS</h2> <h3>go_ont format</h3>
<p>eg format: go_ont for storing graphs and metadata; for example:</p>

<pre>  !version: $Revision: 1.15 $
  !date: $Date: 2006/04/20 22:48:23 $
  !editors: Michael Ashburner (FlyBase), Midori Harris (SGD), Judy Blake (MGD)
  $Gene_Ontology ; GO:0003673
   $cellular_component ; GO:0005575
    %extracellular ; GO:0005576
     &lt;fibrinogen ; GO:0005577
      &lt;fibrinogen alpha chain ; GO:0005972
      &lt;fibrinogen beta chain ; GO:0005973
</pre>
<p>See GO::Parsers::go_ont_parser for more details</p>
<p>this is the following file parsed with events turned directly into OBO-XML:</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
  &lt;obo&gt;
    &lt;source&gt;
      &lt;source_type&gt;file&lt;/source_type&gt;
      &lt;source_path&gt;z.ontology&lt;/source_path&gt;
      &lt;source_mtime&gt;1075164285&lt;/source_mtime&gt;
    &lt;/source&gt;
    &lt;term&gt;
      &lt;id&gt;GO:0003673&lt;/id&gt;
      &lt;name&gt;Gene_Ontology&lt;/name&gt;
      &lt;ontology&gt;root&lt;/ontology&gt;
    &lt;/term&gt;
    &lt;term&gt;
      &lt;id&gt;GO:0005575&lt;/id&gt;
      &lt;name&gt;cellular_component&lt;/name&gt;
      &lt;ontology&gt;root&lt;/ontology&gt;
      &lt;is_a&gt;GO:0003673&lt;/is_a&gt;
    &lt;/term&gt;
    &lt;term&gt;
      &lt;id&gt;GO:0005576&lt;/id&gt;
      &lt;name&gt;extracellular&lt;/name&gt;
      &lt;ontology&gt;root&lt;/ontology&gt;
      &lt;is_a&gt;GO:0005575&lt;/is_a&gt;
    &lt;/term&gt;
    &lt;term&gt;
      &lt;id&gt;GO:0005577&lt;/id&gt;
      &lt;name&gt;fibrinogen&lt;/name&gt;
      &lt;ontology&gt;root&lt;/ontology&gt;
      &lt;relationship&gt;
        &lt;type&gt;part_of&lt;/type&gt;
        &lt;to&gt;GO:0005576&lt;/to&gt;
      &lt;/relationship&gt;
    &lt;/term&gt;
    &lt;term&gt;
      &lt;id&gt;GO:0005972&lt;/id&gt;
      &lt;name&gt;fibrinogen alpha chain&lt;/name&gt;
      &lt;ontology&gt;root&lt;/ontology&gt;
      &lt;relationship&gt;
        &lt;type&gt;part_of&lt;/type&gt;
        &lt;to&gt;GO:0005577&lt;/to&gt;
      &lt;/relationship&gt;
    &lt;/term&gt;
    &lt;term&gt;
      &lt;id&gt;GO:0005973&lt;/id&gt;
      &lt;name&gt;fibrinogen beta chain&lt;/name&gt;
      &lt;ontology&gt;root&lt;/ontology&gt;
      &lt;relationship&gt;
        &lt;type&gt;part_of&lt;/type&gt;
        &lt;to&gt;GO:0005577&lt;/to&gt;
      &lt;/relationship&gt;
    &lt;/term&gt;
  &lt;/obo&gt;
</pre> <h3>go_def format</h3>
<p>eg format: go_defs for storing definitions:</p>

<pre>  !Gene Ontology definitions
  !
  term: 'de novo' protein folding
  goid: GO:0006458
  definition: Processes that assist the folding of a nascent peptide chain into its correct tertiary structure.
  definition_reference: Sanger:mb
</pre>
<p>See GO::Parsers::go_def_parser for more details</p> <h3>go_xref format</h3>
<p>eg format: go_xrefs for storing links between GO IDs and IDs for terms in other DBs:</p>

<pre>  EC:1.-.-.- &gt; GO:oxidoreductase ; GO:0016491
  EC:1.1.-.- &gt; GO:1-phenylethanol dehydrogenase ; GO:0018449
</pre>
<p>See GO::Parsers::go_xref_parser for more details</p> <h3>go_assoc format</h3>
<p>eg format: go-assocs for storing gene-associations:</p>

<pre>  SGD     S0004660        AAC1            GO:0005743      SGD:12031|PMID:2167309 TAS             C       ADP/ATP translocator    YMR056C gene    taxon:4932 20010118
  SGD     S0004660        AAC1            GO:0006854      SGD:12031|PMID:2167309 IDA             P       ADP/ATP translocator    YMR056C gene    taxon:4932 20010118
</pre>
<p>See GO::Parsers::go_assoc_parser for more details</p> <h3>obo_text format</h3>
<p>&lt;http://www.geneontology.org/GO.format.html&gt;</p> <h3>new</h3>
<pre>  Usage   - my $parser = GO::Parser-&gt;new()
  Returns - GO::Parser
</pre>
<p>creates a new parser</p> <h3>create_handler</h3>
<pre>  Usage   - my $handler = GO::Parser-&gt;create_handler('obj');
  Returns - L&lt;GO::Handlers::base&gt;
  Args    - handler type [str]
</pre>
