---
title: "go2godb_prestore(1)"
name: "go2godb_prestore"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go2godb_prestore/"
description: "go2fmt, go2obo_xml, go2owl, go2rdf_xml, go2obo_text – conversion tool and its wrappers"
---

<p>go2fmt, go2obo_xml, go2owl, go2rdf_xml, go2obo_text – conversion tool and its wrappers</p> <h2>SYNOPSIS</h2>
<pre><code>  go2fmt.pl -w obo_xml -e errlog.xml ontology/*.ontology
  go2fmt.pl -w obo_xml -e errlog.xml ontology/gene_ontology.obo</code></pre><h2>DESCRIPTION</h2>
<p>parses any GO/OBO style ontology file and writes out as a different format</p> <h3>ARGUMENTS</h3>
<p><i>-e ERRFILE</i></p>
<p>writes parse errors in XML - defaults to STDERR (there should be no parse errors in well formed files)</p>
<p><i>-p FORMAT</i></p>
<p>determines which parser to use; if left unspecified, will make a guess based on file suffix. See below for formats</p>
<p><i>-w|writer FORMAT</i></p>
<p>format for output - see below for list</p>
<p><i>-|xslt XSLT</i></p>
<p>The name or filename of an XSLT transform</p>
<p>This can either be an absolute path to a file anywhere on the filesystem, or it can just be the name of the xslt; eg</p>

<pre>  go2fmt.pl -xslt oboxml_to_owl go.obo
</pre>
<p>If the name is specified, then first of all $GO_ROOT/xml/xsl/*.xsl will be searched; if GO_ROOT is not set, then the perl modules dir where GO is installed will be searched (the xslts will be installed here automatically if you follow the normal install process)</p> <h3>-use_cache</h3>
<p>If this switch is specified, then caching mode is turned on.</p>
<p>With caching mode, the first time you parse a file, then an additional file will be exported in a special format that is fast to parse. This file will have the same filename as the original file, except it will have the &quot;.cache&quot; suffix.</p>
<p>The next time you parse the file, this program will automatically check for the existence of the &quot;.cache&quot; file. If it exists, and is more recent than the file you specified, this is parsed instead. If it does not exist, it is rebuilt.</p>
<p>This will bring a speed improvement for b&lt;some&gt; of the output formats below (such as pathlist). Most output formats work with event-based parsing, so caching the object brings no benefit and will in fact be slower than bypassing the cache</p> <h3>FORMATS</h3>
<p>writable formats are</p>
<dl> 
<dt>go_ont</dt> 
<dd>Files with suffix &quot;.ontology&quot; <p>These store the ontology DAGs</p> </dd> 
<dt>go_def</dt> 
<dd>Files with suffix &quot;.defs&quot;</dd> 
<dt>go_xref</dt> 
<dd>External database references for GO terms <p>Files with suffix &quot;2go&quot; (eg ec2go, metacyc2go)</p> </dd> 
<dt>go_assoc</dt> 
<dd>Annotations of genes or gene products using GO <p>Files with prefix &quot;gene-association.&quot;</p> </dd> 
<dt>obo_text</dt> 
<dd>Files with suffix &quot;.obo&quot; <p>This is a new file format replacement for the existing GO flat file formats. It handles ontologies, definitions and xrefs (but not associations)</p> </dd> 
<dt>obo_xml</dt> 
<dd>Files with suffix &quot;.obo.xml&quot; or &quot;.obo-xml&quot; <p>This is the XML version of the OBO flat file format above</p> </dd> 
<dt>prolog</dt> 
<dd>prolog facts - you will need a prolog compiler/interpreter to use these. You can reason over these facts using Obol or the forthcoming Bio-LP project</dd> 
<dt>tbl</dt> 
<dd>simple (lossy) tabular representation</dd> 
<dt>summary</dt> 
<dd>can be used on both ontology files and association files</dd> 
<dt>pathlist</dt> 
<dd>shows all paths to the root</dd> 
<dt>owl</dt> 
<dd>OWL format (default: OWL-DL) <p>OWL is a W3C standard format for ontologies</p> <p>You will need the XSL files from the full go-dev distribution to run this; see the XML section in &lt;http://www.godatabase.org/dev&gt;</p> </dd> 
<dt>obj_yaml</dt> 
<dd>a YAML representation of a GO::Model::Graph object</dd> 
<dt>obj_storable</dt> 
<dd>A dump of the perl GO::Model::Graph object. You need Storable from CPAN for this to work. This is intended to cache objects on the filesystem, for fast access. The obj_storable representation may not be portable</dd> 
<dt>text_html</dt> 
<dd>A html-ified OBO output format</dd> 
<dt>godb_prestore</dt> 
<dd>XML that maps directly to the GODB relational schema (can then be loaded using stag-storenode.pl)</dd> 
<dt>chadodb_prestore</dt> 
<dd>XML that maps directly to the Chado relational schema (can then be loaded using stag-storenode.pl)</dd>
</dl> <h3>DOCUMENTATION</h3>
<p>&lt;http://www.godatabase.org/dev&gt;</p>
