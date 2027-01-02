---
title: "map2slim(1)"
name: "map2slim"
section: "1"
letter: "m"
url: "/docs/linux/man/1-map2slim/"
description: "map2slim – maps gene associations to a 'slim' ontology"
---

<p>map2slim – maps gene associations to a 'slim' ontology</p> <h2>SYNOPSIS</h2>
<pre><code>  cd go
  map2slim GO_slims/goslim_generic.obo ontology/gene_ontology.obo gene-associations/gene_association.fb</code></pre><h2>DESCRIPTION</h2>
<p>Given a GO slim file, and a current ontology (in one or more files), this script will map a gene association file (containing annotations to the full GO) to the terms in the GO slim.</p>
<p>The script can be used to either create a new gene association file, containing the most pertinent GO slim accessions, or in count-mode, in which case it will give distinct gene product counts for each slim term</p>
<p>The association file format is described here:</p>
<p>&lt;http://www.geneontology.org/GO.annotation.shtml#file&gt;</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>-b <b>bucket slim file</b></dt> 
<dd>This argument adds <b>bucket terms</b> to the slim ontology; see the documentation below for an explanation. The new slim ontology file, including bucket terms will be written to <b>bucket slim file</b></dd> 
<dt>-outmap <b>slim mapping file</b></dt> 
<dd>This will generate a mapping file for every term in the full ontology showing both the most pertinent slim term and all slim terms that are ancestors. If you use this option, do NOT supply a gene-associations file</dd> 
<dt>shownames</dt> 
<dd>(Only works with -outmap) <p>Show the names of the term in the slim mapping file</p> </dd> 
<dt>-c</dt> 
<dd>This will force map2slim to give counts of the assoc file, rather than map it</dd> 
<dt>-t</dt> 
<dd>When used in conjunction with <b>-c</b> will tab the output so that the indentation reflects the tree hierarchy in the slim file</dd> 
<dt>-o <b>out file</b></dt> 
<dd>This will write the mapped assocs (or counts) to the specified file, rather than to the screen</dd>
</dl> <h2>DOWNLOAD</h2>
<p>This script is part of the <b>go-perl</b> package, available from CPAN</p>
<p>&lt;http://search.cpan.org/~cmungall/go-perl/&gt;</p>
<p>This script will not work without installing go-perl</p> <h3>MAPPING ALGORITHM</h3>
<p>GO is a DAG, not a tree. This means that there is often more than one path from a GO term up to the root Gene_Ontology node; the path may intersect multiple terms in the slim ontology - which means that one annotation can map to multiple slim terms!</p>
<p>(<b>note</b> you need to view this online to see the image below - if you are not viewing this on the http://www.geneontology.org site, you can look at the following URL: &lt;http://geneontology.cvs.sourceforge.net/*checkout*/geneontology/go-dev/go-perl/doc/map2slim.gif&gt; )</p>
<p>A hypothetical example blue circles show terms in the GO slim, and yellow circles show terms in the full ontology. The full ontology subsumes the slim, so the blue terms are also in the ontology.</p>

<pre>  GO ID  MAPS TO SLIM ID        ALL SLIM ANCESTORS
  =====  ===============        ==================
  5      2+3                    2,3,1
  6      3 only                 3,1
  7      4 only                 4,3,1
  8      3 only                 3,1
  9      4 only                 4,3,1
  10     2+3                    2,3,1
</pre>
<p>The 2nd column shows the most pertinent ID(s) in the slim the direct mapping. The 3rd column shows all ancestors in the slim.</p>
<p>Note in particular the mapping of ID 9 although this has two paths to the root through the slim via 3 and 4, 3 is discarded because it is subsumed by 4.</p>
<p>On the other hand, 10 maps to both 2 and 3 because these are both the first slim ID in the two valid paths to the root, and neither subsumes the other.</p>
<p>The algorithm used is:</p>
<p>to map any one term in the full ontology: find all valid paths through to the root node in the full ontology</p>
<p>for each path, take the first slim term encountered in the path</p>
<p>discard any redundant slim terms in this set ie slim terms subsumed by other slim terms in the set</p> <h3>BUCKET TERMS</h3>
<p>If you run the script with the -b option, bucket terms will be added. For any term P in the slim, if P has at least one child C, a bucket term P' will be created under P. This is a catch-all term for mapping any term in the full ontology that is a descendant of P, but NOT a descendant of any child of P in the slim ontology.</p>
<p>For example, the slim generic.0208 has the following terms and structure:</p>

<pre>    %DNA binding ; GO:0003677
     %chromatin binding ; GO:0003682 
     %transcription factor activity ; GO:0003700, GO:0000130
</pre>
<p>After adding bucket terms, it will look like this:</p>

<pre>   %DNA binding ; GO:0003677
    %chromatin binding ; GO:0003682
    %transcription factor activity ; GO:0003700 ; synonym:GO:0000130
    @bucket:Z-OTHER-DNA binding ; slim_temp_id:12
</pre>
<p>Terms from the full ontology that are other children of DNA binding, such as single-stranded DNA binding and its descendents will map to the bucket term.</p>
<p>The bucket term has a slim ID which is transient and is there only to facilitate the mapping. It should not be used externally.</p>
<p>The bucket term has the prefix Z-OTHER; the Z is a hack to make sure that the term is always listed last in the alphabetic ordering.</p>
<p>The algorithm is slightly modified if bucket terms are used. The bucket term has an implicit relationship to all OTHER siblings not in the slim.</p>
<p><i>Do I need bucket terms?</i></p>
<p>Nowadays most slim files are entirely or nearly 'complete', that is there are no gaps. This means the the -b option will not produce noticeable different results. For example, you may see a bucket term OTHER-binding created, with nothing annotated to it: because all the children of binding in the GO are represented in the slim file.</p>
<p>The bucket option is really only necessary for some of the older archived slim files, which are static and were generated in a fairly ad-hoc way; they tend to accumulate 'gaps' over time (eg GO will add a new child of binding, but the static slim file won't be up to date, so any gene products annotated to this new term will map to OTHER-binding in the slim)</p> <h3>GRAPH MISMATCHES</h3>
<p>Note that the slim ontology file(s) may be out of date with respect to the current ontology.</p>
<p>Currently map2slim does not flag graph mismatches between the slim graph and the graph in the full ontology file; it takes the full ontology as being the real graph. However, the slim ontology will be used to format the results if you select <b>-t -c</b> as options.</p> <h3>OUTPUT</h3>
<p>In normal mode, a standard format gene-association file will be written. The GO ID column (5) will contain GO slim IDs. The mapping corresponds to the 2nd column in the table above. Note that the output file may contain more lines that the input file. This is because some full GO IDs have more than one pertinent slim ID.</p>
<p><i>COUNT MODE</i></p>
<p>map2slim can be run with the -c option, which will gives the counts of distinct gene products mapped to each slim term. The columns are as follows</p>
<dl> 
<dt>GO Term</dt> 
<dd>The first column is the GO ID followed by the term name (the term name is provided as it is found in both the full GO and slim ontologies - these will usually be the same but occasionally the slim file will lage behind changes in the GO file)</dd> 
<dt>Count of gene products for which this is the most relevant slim term</dt> 
<dd>the number of distinct gene products for which this is the most pertinent/direct slim ID. By most direct we mean that either the association is made directly to this term, OR the association is made to a child of this slim term AND there is no child slim term which the association maps to. <p>For most slims, this count will be equivalent to the number of associations directly mapped to this slim term. However, some older slim files are &quot;spotty&quot; in that they admit &quot;gaps&quot;. For example, if the slim has all children of &quot;biological process&quot; with the exception of &quot;behavior&quot; then all annotations to &quot;behavior&quot; or its children will be counted here</p> <p>see example below</p> </dd> 
<dt>Count of gene products inferred to be associated with slim term</dt> 
<dd>and the number of distinct gene products which are annotated to any descendant of this slim ID (or annotated directly to the slim ID).</dd> 
<dt>obsoletion flag</dt> 
 
<dt>GO ontology</dt> 

</dl>
<p>To take an example; if we use -t and -c like this:</p>

<pre>  map2slim -t -c GO_slims/goslim_generic.obo ontology/gene_ontology.obo gene-associations/gene_association.fb
</pre>
<p>Then part of the results may look like this:</p>

<pre> GO:0008150 biological_process (biological_process)     34      10025           biological_process
  GO:0007610 behavior (behavior)        632     632             biological_process
  GO:0000004 biological process unknown (biological process unknown)    832     832             biological_process
  GO:0007154 cell communication (cell communication)    333     1701            biological_process
   GO:0008037 cell recognition (cell recognition)       19      19              biological_process                                                              
19 products were mapped to GO:0008037 or one of its children. (GO:0008037 is a leaf node in the slim, so the two counts are identical).
</pre>
<p>On the other hand, GO:0008150 only gets 34 products for which this is the most relevant term. This is because most annotations would map to some child of GO:0008150 in the slim, such as GO:0007610 (behavior). These 34 gene products are either annotated directly to GO:0008150, or to some child of this term which is not in the slim. This can point to 'gaps' in the slim. Note that running map2slim with the -b option will 'plug' these gaps with artificial filler terms.</p> <h2>AUTHOR</h2>
<p>Chris Mungall BDGP</p> <h2>SEE ALSO</h2>
<p>http://www.godatabase.org/dev</p>
<p>GO::Parser</p>
<p>GO::Model::Graph</p>
