---
title: "Docstrings.WithMenhir(3)"
name: "docstrings-withmenhir"
section: "3"
letter: "d"
url: "/docs/linux/man/3-docstrings-withmenhir/"
description: "Docstrings.WithMenhir – no description"
---

<p>Docstrings.WithMenhir – no description</p> <h2>Module</h2>
<p>Module Docstrings.WithMenhir</p> <h2>Documentation</h2>
<p>Module <b>WithMenhir</b> <br/> : <b>sig end</b></p>

<p><i>val symbol_docs</i> : <b>Lexing.position * Lexing.position -&gt; Docstrings.docs</b></p>
<p>Fetch the item documentation for the current symbol. This also marks this documentation (for ambiguity warnings).</p>

<p><i>val symbol_docs_lazy</i> : <b>Lexing.position * Lexing.position -&gt;</b> <b>Docstrings.docs Lazy.t</b></p>

<p><i>val rhs_docs</i> : <b>Lexing.position -&gt; Lexing.position -&gt; Docstrings.docs</b></p>
<p>Fetch the item documentation for the symbols between two positions. This also marks this documentation (for ambiguity warnings).</p>

<p><i>val rhs_docs_lazy</i> : <b>Lexing.position -&gt;</b> <b>Lexing.position -&gt; Docstrings.docs Lazy.t</b></p>

<p><i>val mark_symbol_docs</i> : <b>Lexing.position * Lexing.position -&gt; unit</b></p>
<p>Mark the item documentation for the current symbol (for ambiguity warnings).</p>

<p><i>val mark_rhs_docs</i> : <b>Lexing.position -&gt; Lexing.position -&gt; unit</b></p>
<p>Mark as associated the item documentation for the symbols between two positions (for ambiguity warnings)</p>

<p><i>val symbol_info</i> : <b>Lexing.position -&gt; Docstrings.info</b></p>
<p>Fetch the field info for the current symbol.</p>

<p><i>val rhs_info</i> : <b>Lexing.position -&gt; Docstrings.info</b></p>
<p>Fetch the field info following the symbol at a given position.</p>

<p><i>val symbol_text</i> : <b>Lexing.position -&gt; Docstrings.text</b></p>
<p>Fetch the text preceding the current symbol.</p>

<p><i>val symbol_text_lazy</i> : <b>Lexing.position -&gt; Docstrings.text Lazy.t</b></p>

<p><i>val rhs_text</i> : <b>Lexing.position -&gt; Docstrings.text</b></p>
<p>Fetch the text preceding the symbol at the given position.</p>

<p><i>val rhs_text_lazy</i> : <b>Lexing.position -&gt; Docstrings.text Lazy.t</b></p>

 <h3>Extra text</h3>
<p>There may be additional text attached to the delimiters of a block (e.g. <b>struct</b> and <b>end</b> ). This is fetched by the following functions, which are applied to the contents of the block rather than the delimiters.</p>
<p><i>val symbol_pre_extra_text</i> : <b>Lexing.position -&gt; Docstrings.text</b></p>
<p>Fetch additional text preceding the current symbol</p>

<p><i>val symbol_post_extra_text</i> : <b>Lexing.position -&gt; Docstrings.text</b></p>
<p>Fetch additional text following the current symbol</p>

<p><i>val rhs_pre_extra_text</i> : <b>Lexing.position -&gt; Docstrings.text</b></p>
<p>Fetch additional text preceding the symbol at the given position</p>

<p><i>val rhs_post_extra_text</i> : <b>Lexing.position -&gt; Docstrings.text</b></p>
<p>Fetch additional text following the symbol at the given position</p>

<p><i>val rhs_post_text</i> : <b>Lexing.position -&gt; Docstrings.text</b></p>
<p>Fetch text following the symbol at the given position</p>
