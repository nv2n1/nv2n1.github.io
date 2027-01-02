---
title: "bt_postprocess(3)"
name: "bt_postprocess"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bt_postprocess/"
description: "bt_postprocess – post-processing of BibTeX strings, values, and entries"
---

<p>bt_postprocess – post-processing of BibTeX strings, values, and entries</p> <h2>SYNOPSIS</h2>
<pre><code>   void bt_postprocess_string (char * s,
                               btshort options)
   char * bt_postprocess_value (AST *   value,
                                btshort  options, 
                                boolean replace);
   char * bt_postprocess_field (AST *   field, 
                                btshort  options, 
                                boolean replace);
   void bt_postprocess_entry (AST *  entry,
                              btshort options);</code></pre><h2>DESCRIPTION</h2>
<p>When <b>btparse</b> parses a BibTeX entry, it initially stores the results in an abstract syntax tree (AST), in a form exactly mirroring the parsed data. For example, the entry</p>

<pre>   @Article{Jones:1997a,
     AuThOr = &quot;Bob   Jones&quot; # and # &quot;Jim Smith &quot;,
     TITLE = &quot;Feeding Habits of
              the Common Cockroach&quot;,
     JoUrNaL = j_ent,
     YEAR = 1997
   }
</pre>
<p>would parse to an AST that could be represented as follows:</p>

<pre>   (entry,&quot;Article&quot;)
     (key,&quot;Jones:1997a&quot;)
     (field,&quot;AuThOr&quot;)
       (string,&quot;Bob   Jones&quot;)
       (macro,&quot;and&quot;)
       (string,&quot;Jim Smith &quot;)
     (field,&quot;TITLE&quot;)
       (string,&quot;Feeding Habits of               the Common Cockroach&quot;)
     (field,&quot;JoUrNaL&quot;)
       (macro,&quot;j_ent&quot;)
     (field,&quot;YEAR&quot;)
       (number,&quot;1997&quot;)
</pre>
<p>The advantage of this form is that all the important information in the entry is readily available by traversing the tree using the functions described in bt_traversal. This obvious problem is that the data is a little too raw to be immediately useful: entry types and field names are inconsistently capitalized, strings are full of unwanted whitespace, field values not reduced to single strings, and so forth.</p>
<p>All of these problems are addressed by <b>btparse</b>'s post-processing functions, described here. Normally, you won't have to call these functions---the library does the Right Thing for you after parsing each entry, and you can customize what exactly the Right Thing is for your application. (For instance, you can tell it to expand macros, but not to concatenate substrings together.) However, it's conceivable that you might wish to move the post-processing into your own code and out of the library's control. More likely, you could have strings that come from something other than BibTeX files that you would like to have treated as BibTeX strings; for that situation, the post-processing functions are essential. Finally, you might just be curious about what exactly happens to your data after it's parsed. If so, you've come to the right place for excruciatingly detailed explanations.</p> <h2>FUNCTIONS</h2>
<p><b>btparse</b> offers four points of entry to its post-processing code. Of these, probably only the first and last---for processing individual strings and whole entries---will be commonly used.</p> <h3>Post-processing entry points</h3>
<p>To understand why four entry points are offered, an explanation of the sample AST shown above will help. First of all, the whole entry is represented by the &quot;(entry,&quot;Article&quot;)&quot; node; this node has the entry key and all its field/value pairs as children. Entry nodes are returned by bt_parse_entry() and bt_parse_entry_s() (see bt_input) as well as bt_next_entry() (which traverses a list of entries returned from bt_parse_file()---see bt_traversal). Whole entries may be post-processed with bt_postprocess_entry().</p>
<p>You may also need to post-process a single field, or just the value associated with it. (The difference is that processing the field can change the field name---e.g. to lowercase---in addition to the field value.) The &quot;(field,&quot;AuThOr&quot;)&quot; node above is an example of a field sub-AST, and &quot;(string,&quot;Bob Jones&quot;)&quot; is the first node in the list of simple values representing that field's value. (Recall that a field value is, in general, a list of simple values.) Field nodes are returned by bt_next_field(), value nodes by bt_next_value(). The former may be passed to bt_postprocess_field() for post-processing, the latter to bt_postprocess_value().</p>
<p>Finally, individual strings may wander into your program from many places other than a <b>btparse</b> AST. For that reason, bt_postprocess_string() is available for post-processing arbitrary strings.</p> <h3>Post-processing options</h3>
<p>All of the post-processing routines have an &quot;options&quot; parameter, which you can use to fine-tune the post-processing. (This is just like the per-metatype string-processing options that you can set before parsing entries; see bt_set_stringopts() in bt_input.) Like elsewhere in the library, &quot;options&quot; is a bitmap constructed by or'ing together various predefined constants. These constants and their effects are documented in &quot;String processing option macros&quot; in btparse.</p>
<dl> 
<dt>bt_postprocess_string ()</dt> 
<dd> <pre>   void bt_postprocess_string (char * s,
                               btshort options)
    </pre> <p>Post-processes an individual string, &quot;s&quot;, which is modified in place. The only post-processing option that makes sense on individual strings is whether to collapse whitespace according to the BibTeX rules; thus, if &quot;options &amp; BTO_COLLAPSE&quot; is false, this function has no effect. (Although it makes a complete pass over the string anyways. This is for future expansion.)</p> <p>The exact rules for collapsing whitespace are simple: non-space whitespace characters (tabs and newlines mainly) are converted to space, any strings of more than one space within are collapsed to a single space, and any leading or trailing spaces are deleted. (Ensuring that all whitespace is spaces is actually done by <b>btparse</b>'s lexical scanner, so strings in <b>btparse</b> ASTs will never have whitespace apart from space. Likewise, any strings passed to <b>bt_postprocess_string()</b> should not contain non-space whitespace characters.)</p> </dd> 
<dt>bt_postprocess_value ()</dt> 
<dd> <pre>   char * bt_postprocess_value (AST *   value,
                                btshort  options, 
                                boolean replace);
    </pre> <p>Post-processes a single field value, which is the head of a list of simple values as returned by bt_next_value(). All of the relevant string-processing options come into play here: conversion of numbers to strings (&quot;BTO_CONVERT&quot;), macro expansion (&quot;BTO_EXPAND&quot;), collapsing of whitespace (&quot;BTO_COLLAPSE&quot;), and string pasting (&quot;BTO_PASTE&quot;). Since pasting substrings together without first expanding macros and converting numbers would be nonsensical, attempting to do so is a fatal error.</p> <p>If &quot;replace&quot; is true, then the list headed by &quot;value&quot; will be replaced by a list representing the processed value. That is, if string pasting is turned on (&quot;options &amp; BTO_PASTE&quot; is true), then this list will be collapsed to a single node containing the single string that results from pasting together all the substrings. If string pasting is not on, then each node in the list will be left intact, but will have its text replaced by processed text.</p> <p>If &quot;replace&quot; is false, then a new string will be built on the fly and returned by the function. Note that if pasting is not on in this case, you will only get the last string in the list. (It doesn't really make a lot of sense to post-process a value without pasting unless you're replacing it with the new value, though.)</p> <p>Returns the string that resulted from processing the whole value, which only makes sense if pasting was on or there was only one value in the list. If a multiple-value list was processed without pasting, the last string in the list is returned (after processing).</p> <p>Consider what might be done to the value of the &quot;author&quot; field in the above example, which is the concatenation of a string, a macro, and another string. Assume that the macro &quot;and&quot; expands to &quot; and &quot;, and that the variable &quot;value&quot; points to the sub-AST for this value. The original sub-AST corresponding to this value is</p>  <pre>   (string,&quot;Bob   Jones&quot;)
   (macro,&quot;and&quot;)
   (string,&quot;Jim Smith &quot;)
    </pre> <p>To fully process this value in-place, you would call</p>  <pre>   bt_postprocess_value (value, BTO_FULL, TRUE);
    </pre> <p>This would convert the value to a single-element list,</p>  <pre>   (string,&quot;Bob Jones and Jim Smith&quot;)
    </pre> <p>and return the fully-processed string &quot;Bob Jones and Jim Smith&quot;. Note that the &quot;and&quot; macro has been expanded, interpolated between the two literal strings, everything pasted together, and finally whitespace collapsed. (Collapsing whitespace before concatenating the strings would be a bad idea.)</p> <p>(Incidentally, &quot;BTO_FULL&quot; is just a macro for the combination of all possible string-processing options, currently:</p>  <pre>   BTO_CONVERT | BTO_EXPAND | BTO_PASTE | BTO_COLLAPSE
    </pre> <p>There are two other similar shortcut macros: &quot;BTO_MACRO&quot; to express the special string-processing done on macro values, which is the same as &quot;BTO_FULL&quot; except for the absence of &quot;BTO_COLLAPSE&quot;; and &quot;BTO_MINIMAL&quot;, which means no string-processing is to be done.)</p> <p>Let's say you'd rather preserve the list nature of the value, while expanding macros and converting any numbers to strings. (This conversion is trivial: it just changes the type of the node from &quot;BTAST_NUMBER&quot; to &quot;BTAST_STRING&quot;. &quot;Number&quot; values are always stored as a string of digits, just as they appear in the file.) This would be done with the call</p>  <pre>   bt_postprocess_value
      (value, BTO_CONVERT|BTO_EXPAND|BTO_COLLAPSE,TRUE);
    </pre> <p>which would change the list to</p>  <pre>   (string,&quot;Bob Jones&quot;)
   (string,&quot;and&quot;)
   (string,&quot;Jim Smith&quot;)
    </pre> <p>Note that whitespace is collapsed here <i>before</i> any concatenation can be done; this is probably a bad idea. But you can do it if you wish. (If you get any ideas about cooking up your own value post-processing scheme by doing it in little steps like this, take a look at the source to bt_postprocess_value(); it should dissuade you from such a venture.)</p> </dd> 
<dt>bt_postprocess_field ()</dt> 
<dd> <pre>   char * bt_postprocess_field (AST *   field, 
                                btshort  options, 
                                boolean replace);
    </pre> <p>This is little more than a front-end to bt_postprocess_value(); the only difference is that you pass it a &quot;field&quot; AST node (eg. the &quot;(field,&quot;AuThOr&quot;)&quot; in the above example), and that it transforms the field name in addition to its value. In particular, the field name is forced to lowercase; this behaviour is (currently) not optional.</p> <p>Returns the string returned by bt_postprocess_value().</p> </dd> 
<dt>bt_postprocess_entry ()</dt> 
<dd> <pre>   void bt_postprocess_entry (AST *  entry,
                              btshort options);
    </pre> <p>Post-processes all values in an entry. If &quot;entry&quot; points to the AST for a &quot;regular&quot; or &quot;macro definition&quot; entry, then the values are just what you'd expect: everything on the right-hand side of a field or macro &quot;assignment.&quot; You can also post-process comment and preamble entries, though. Comment entries are essentially one big string, so only whitespace collapsing makes sense on them. Preambles may have multiple strings pasted together, so all the string-processing options apply to them. (And there's nothing to prevent you from using macros in a preamble.)</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>btparse, bt_input, bt_traversal</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p>
