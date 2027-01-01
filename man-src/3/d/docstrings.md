---
title: "Docstrings(3)"
name: "docstrings"
section: "3"
letter: "d"
url: "/docs/linux/man/3-docstrings/"
description: "Docstrings – Documentation comments"
---

<p>Docstrings – Documentation comments</p> <h2>Module</h2>
<p>Module Docstrings</p> <h2>Documentation</h2>
<p>Module <b>Docstrings</b> <br/> : <b>sig end</b></p>

<p>Documentation comments</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>val init</i> : <b>unit -&gt; unit</b></p>
<p>(Re)Initialise all docstring state</p>

<p><i>val warn_bad_docstrings</i> : <b>unit -&gt; unit</b></p>
<p>Emit warnings for unattached and ambiguous docstrings</p>

 <h3>Docstrings</h3>
<p><i>type docstring</i></p>

<p>Documentation comments</p>

<p><i>val docstring</i> : <b>string -&gt; Location.t -&gt; docstring</b></p>
<p>Create a docstring</p>

<p><i>val register</i> : <b>docstring -&gt; unit</b></p>
<p>Register a docstring</p>

<p><i>val docstring_body</i> : <b>docstring -&gt; string</b></p>
<p>Get the text of a docstring</p>

<p><i>val docstring_loc</i> : <b>docstring -&gt; Location.t</b></p>
<p>Get the location of a docstring</p>

 <h3>Set functions</h3>
<p>These functions are used by the lexer to associate docstrings to the locations of tokens.</p>
<p><i>val set_pre_docstrings</i> : <b>Lexing.position -&gt; docstring list -&gt; unit</b></p>
<p>Docstrings immediately preceding a token</p>

<p><i>val set_post_docstrings</i> : <b>Lexing.position -&gt; docstring list -&gt; unit</b></p>
<p>Docstrings immediately following a token</p>

<p><i>val set_floating_docstrings</i> : <b>Lexing.position -&gt; docstring list -&gt; unit</b></p>
<p>Docstrings not immediately adjacent to a token</p>

<p><i>val set_pre_extra_docstrings</i> : <b>Lexing.position -&gt; docstring list -&gt; unit</b></p>
<p>Docstrings immediately following the token which precedes this one</p>

<p><i>val set_post_extra_docstrings</i> : <b>Lexing.position -&gt; docstring list -&gt; unit</b></p>
<p>Docstrings immediately preceding the token which follows this one</p>

 <h3>Items</h3>
<p>The <b>Docstrings.docs</b> type represents documentation attached to an item.</p>
<p><i>type docs</i> = { <br/> docs_pre : <b>docstring option</b> ; <br/> docs_post : <b>docstring option</b> ; <br/> }</p>

<p><i>val empty_docs</i> : <b>docs</b></p>

<p><i>val docs_attr</i> : <b>docstring -&gt; Parsetree.attribute</b></p>

<p><i>val add_docs_attrs</i> : <b>docs -&gt; Parsetree.attributes -&gt; Parsetree.attributes</b></p>
<p>Convert item documentation to attributes and add them to an attribute list</p>

<p><i>val symbol_docs</i> : <b>unit -&gt; docs</b></p>
<p>Fetch the item documentation for the current symbol. This also marks this documentation (for ambiguity warnings).</p>

<p><i>val symbol_docs_lazy</i> : <b>unit -&gt; docs Lazy.t</b></p>

<p><i>val rhs_docs</i> : <b>int -&gt; int -&gt; docs</b></p>
<p>Fetch the item documentation for the symbols between two positions. This also marks this documentation (for ambiguity warnings).</p>

<p><i>val rhs_docs_lazy</i> : <b>int -&gt; int -&gt; docs Lazy.t</b></p>

<p><i>val mark_symbol_docs</i> : <b>unit -&gt; unit</b></p>
<p>Mark the item documentation for the current symbol (for ambiguity warnings).</p>

<p><i>val mark_rhs_docs</i> : <b>int -&gt; int -&gt; unit</b></p>
<p>Mark as associated the item documentation for the symbols between two positions (for ambiguity warnings)</p>

 <h3>Fields and constructors</h3>
<p>The <b>Docstrings.info</b> type represents documentation attached to a field or constructor.</p>
<p><i>type info</i> = <b>docstring option</b></p>

<p><i>val empty_info</i> : <b>info</b></p>

<p><i>val info_attr</i> : <b>docstring -&gt; Parsetree.attribute</b></p>

<p><i>val add_info_attrs</i> : <b>info -&gt; Parsetree.attributes -&gt; Parsetree.attributes</b></p>
<p>Convert field info to attributes and add them to an attribute list</p>

<p><i>val symbol_info</i> : <b>unit -&gt; info</b></p>
<p>Fetch the field info for the current symbol.</p>

<p><i>val rhs_info</i> : <b>int -&gt; info</b></p>
<p>Fetch the field info following the symbol at a given position.</p>

 <h3>Unattached comments</h3>
<p>The <b>Docstrings.text</b> type represents documentation which is not attached to anything.</p>
<p><i>type text</i> = <b>docstring list</b></p>

<p><i>val empty_text</i> : <b>text</b></p>

<p><i>val empty_text_lazy</i> : <b>text Lazy.t</b></p>

<p><i>val text_attr</i> : <b>docstring -&gt; Parsetree.attribute</b></p>

<p><i>val add_text_attrs</i> : <b>text -&gt; Parsetree.attributes -&gt; Parsetree.attributes</b></p>
<p>Convert text to attributes and add them to an attribute list</p>

<p><i>val symbol_text</i> : <b>unit -&gt; text</b></p>
<p>Fetch the text preceding the current symbol.</p>

<p><i>val symbol_text_lazy</i> : <b>unit -&gt; text Lazy.t</b></p>

<p><i>val rhs_text</i> : <b>int -&gt; text</b></p>
<p>Fetch the text preceding the symbol at the given position.</p>

<p><i>val rhs_text_lazy</i> : <b>int -&gt; text Lazy.t</b></p>

 <h3>Extra text</h3>
<p>There may be additional text attached to the delimiters of a block (e.g. <b>struct</b> and <b>end</b> ). This is fetched by the following functions, which are applied to the contents of the block rather than the delimiters.</p>
<p><i>val symbol_pre_extra_text</i> : <b>unit -&gt; text</b></p>
<p>Fetch additional text preceding the current symbol</p>

<p><i>val symbol_post_extra_text</i> : <b>unit -&gt; text</b></p>
<p>Fetch additional text following the current symbol</p>

<p><i>val rhs_pre_extra_text</i> : <b>int -&gt; text</b></p>
<p>Fetch additional text preceding the symbol at the given position</p>

<p><i>val rhs_post_extra_text</i> : <b>int -&gt; text</b></p>
<p>Fetch additional text following the symbol at the given position</p>

<p><i>val rhs_post_text</i> : <b>int -&gt; text</b></p>
<p>Fetch text following the symbol at the given position</p>

<p><i>module WithMenhir :</i> <b>sig end</b></p>
