---
title: "LaTeXML::Util::Pack(3)"
name: "latexml-util-pack"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-util-pack/"
description: "\"LaTeXML::Util::Pack\" – smart packing and unpacking of TeX archives"
---

<p>&quot;LaTeXML::Util::Pack&quot; – smart packing and unpacking of TeX archives</p> <h2>DESCRIPTION</h2>
<p>This module provides an API and convenience methods for: <br/> 1. Unpacking Zip archives which contain a TeX manuscript. <br/> 2. Packing the files of a LaTeXML manuscript into a single archive <br/> 3. Extracting embeddable fragments, as well as single formulas from LaTeXML documents</p>
<p>All user-level methods are unconditionally exported by default.</p> <h3>METHODS</h3>
<dl> 
<dt>&quot;$main_tex_source = unpack_source($archive,$extraction_directory);&quot;</dt> 
<dd>Unpacks a given $archive into the $extraction_directory. Next, perform a <br/> heuristic analysis to determine, and return, the main file of the TeX manuscript. <br/> If the main file cannot be determined, the $extraction_directory is removed and undef is returned. <p>In this regard, we implement a simplified form of the logic in <br/> TeX::AutoTeX and particularly arXiv::FileGuess</p> </dd> 
<dt>&quot;@packed_documents = pack_collection(collection=&gt;\@documents, whatsout=&gt;'math|fragment|archive', siteDirectory=&gt;$path);&quot;</dt> 
<dd>Packs a collection of documents using the packing method specified via the 'whatsout' option. <br/> If 'fragment' or 'math' are chosen, each input document is transformed into <br/> an embeddable fragment or a single formula, respectively. <br/> If 'archive' is chose, all input documents are written into an archive in the specified 'siteDirectory'. <br/> The name of the archive is provided by the 'destination' property of the first provided $document object. <br/> Each document is expected to be a LaTeXML::Post::Document object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;, Deyan Ginev &lt;deyan.ginev@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
