---
title: "go-filter-subset(1)"
name: "go-filter-subset"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-filter-subset/"
description: "go-filter-subset.pl – extracts a subgraph from an ontology file"
---

<p>go-filter-subset.pl – extracts a subgraph from an ontology file</p> <h2>SYNOPSIS</h2>
<pre><code>  go-filter-subset.pl -id GO:0003767 go.obo
  go-filter-subset.pl -id GO:0003767 -to png go.obo | xv -
  go-filter-subset.pl -filter_code 'sub{shift-&gt;name =~ /transcr/}' go.obo</code></pre><h2>DESCRIPTION</h2>
<p>Exports a subset of an ontology from a file. The subset can be based on a specified set of IDs, a preset &quot;subset&quot; filter in the ontology file (eg a GO &quot;slim&quot; or subset), or a user-defined filter.</p>
<p>The subset can be exported in any format, including a graphical image</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>-id ID</dt> 
<dd>ID to use as leaf node in subgraph. All ancestors of this ID are included in the exported graph (unless -partial is set) <p>Multiple IDs can be passed</p>  <pre>  -id ID1 -id ID2 -id ID3 ....etc
    </pre> </dd> 
<dt>-subset SUBSET_ID</dt> 
<dd>Extracts a named subset from the ontology file. (only works with obo format files). For example, a specific GO slim <p>ONLY terms belonging to the subset are exported - the -partial option is automatically set</p> </dd> 
<dt>-namespace NAMESPACE</dt> 
<dd>only terms in this namespace</dd> 
<dt>-filter_code SUBROUTINE</dt> 
<dd><b>advanced option</b> <p>A subroutine with which the GO::Model::Term object is tested for inclusion in the subgraph (all ancestors are automatically included)</p> <p>You should have an understanding of the go-perl object model before using this option</p> <p>Example:</p>  <pre>  go-filter-subset -filter_code 'sub {shift-&gt;namespace eq 'molecular_function'}' go.obo
    </pre> <p>(the same things can be achieved with the -namespace option)</p> </dd> 
<dt>-partial</dt> 
<dd>If this is set, then only terms that match the user query are included. Parentage is set to the next recursive parent node in the filter <p>For example, with the -subset option: if X and Y belong to the subset, and Z does not, and X is_a Z is_a Y, then the exported graph withh have X is_a Y</p> </dd> 
<dt>-use_cache</dt> 
<dd>If this switch is specified, then caching mode is turned on. <p>With caching mode, the first time you parse a file, then an additional file will be exported in a special format that is fast to parse. This file will have the same filename as the original file, except it will have the &quot;.cache&quot; suffix.</p> <p>The next time you parse the file, this program will automatically check for the existence of the &quot;.cache&quot; file. If it exists, and is more recent than the file you specified, this is parsed instead. If it does not exist, it is rebuilt.</p> </dd>
</dl> <h3>DOCUMENTATION</h3>
<p>&lt;http://www.godatabase.org/dev&gt;</p>
