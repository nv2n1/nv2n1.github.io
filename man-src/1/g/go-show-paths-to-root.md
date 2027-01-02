---
title: "go-show-paths-to-root(1)"
name: "go-show-paths-to-root"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-show-paths-to-root/"
description: "go-show-paths-to-root.pl – shows all possible paths from a term to the top"
---

<p>go-show-paths-to-root.pl – shows all possible paths from a term to the top</p> <h2>SYNOPSIS</h2>
<pre><code>  go-show-paths-to-root.pl -id GO:0008021 ontology/gene_ontology.obo
  go-show-paths-to-root.pl -names -id GO:0008021 ontology/gene_ontology.obo</code></pre><h2>DESCRIPTION</h2>
<p>traverses DAG showing all paths (terms and intervening relationships) to the root</p>
<p>This script is purely file based; it needs to parse the ontology each time</p>
<p>Subsequent parses can be speeded up using the use_cache option</p>
<p>If you wish to use the GO MySQL db, see the script go-db-show-paths-to-root.pl in the go-db-perl distribution</p> <h2>ARGUMENTS</h2>
<p><i>-e ERRFILE</i></p>
<p>writes parse errors in XML - defaults to STDERR (there should be no parse errors in well formed files)</p>
<p><i>-p FORMAT</i></p>
<p>determines which parser to use; if left unspecified, will make a guess based on file suffix. See below for formats</p> <h3>-use_cache</h3>
<p>If this switch is specified, then caching mode is turned on.</p>
<p>With caching mode, the first time you parse a file, then an additional file will be exported in a special format that is fast to parse. This file will have the same filename as the original file, except it will have the &quot;.cache&quot; suffix.</p>
<p>The next time you parse the file, this program will automatically check for the existence of the &quot;.cache&quot; file. If it exists, and is more recent than the file you specified, this is parsed instead. If it does not exist, it is rebuilt.</p> <h3>DOCUMENTATION</h3>
<p>&lt;http://www.godatabase.org/dev&gt;</p>
