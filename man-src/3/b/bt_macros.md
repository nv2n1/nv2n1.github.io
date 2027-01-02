---
title: "bt_macros(3)"
name: "bt_macros"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bt_macros/"
description: "bt_macros – accessing and manipulating the btparse macro table"
---

<p>bt_macros – accessing and manipulating the btparse macro table</p> <h2>SYNOPSIS</h2>
<pre><code>   void bt_add_macro_value (AST *  assignment,
                            btshort options);
   void bt_add_macro_text (char * macro,
                           char * text,
                           char * filename,
                           int    line);
   void bt_delete_macro (char * macro);
   void bt_delete_all_macros (void);
   int bt_macro_length (char *macro);
   char * bt_macro_text (char * macro,
                         char * filename,
                         int line);</code></pre><h2>DESCRIPTION</h2>
<p><b>btparse</b> maintains a single table of all macros (abbreviations) encountered while parsing BibTeX entries. It updates this table whenever it encounters a &quot;macro definition&quot; (@string) entry, and refers to it whenever a macro is used in an entry and needs to be expanded. (Macros are not necessarily expanded on input, although this is the default. See bt_postprocess.) Macro definitions are only cleared when <b>btparse</b>'s global cleanup function, bt_cleanup(), is called. Thus, unless you explicitly call bt_delete_macro() or bt_delete_all_macros(), macro definitions persist for as long as you use the library---usually, the lifetime of your process.</p> <h2>FUNCTIONS</h2>
<p>You can use the following functions to add macros, delete them, and query their values---thus interfering with <b>btparse</b>'s normal operation on the fly.</p>
<dl> 
<dt>bt_add_macro_text ()</dt> 
<dd> <pre>   void bt_add_macro_text (char * macro,
                           char * text,
                           char * filename,
                           int    line);
    </pre> <p>Defines a new macro, or redefines an old one. &quot;macro&quot; is the name of the macro, and &quot;text&quot; is the text it should expand to. &quot;filename&quot; and &quot;line&quot; are just used to generate any warnings about the macro definition; if they don't apply, specify &quot;NULL&quot; for &quot;filename&quot; and 0 for &quot;line&quot;. The only such warning occurs when you redefine an old macro: its value is overridden, and bt_add_macro_text() issues a warning saying so.</p> <p>For instance, when parsing this macro definition entry:</p>  <pre>   @string{fubar = &quot;Fouled Up Beyond All Recognition&quot;}
    </pre> <p>the library (in particular, the post-processing code called after an entry is successfully parsed) will ultimately do this:</p>  <pre>   bt_add_macro_text (&quot;fubar&quot;, &quot;Fouled Up Beyond All Recognition&quot;,
                      filename, line);
    </pre> <p>This in turn will cause the macro &quot;fubar&quot; to be expanded appropriately whenever the post-processing code sees it in any future entries.</p> </dd> 
<dt>bt_add_macro_value ()</dt> 
<dd> <pre>   void bt_add_macro_value (AST *  assignment,
                            btshort options);
    </pre> <p>This function is mainly for internal use by the library, but it's available to you if you ever find yourself with a little bit of AST representing a macro definition, and you want to set the macro yourself (rather than letting the library's post-processing code take care of it for you). &quot;assignment&quot; must be an AST node as returned by bt_next_field(). Unlike most other <b>btparse</b> functions that take an &quot;options&quot; argument, &quot;options&quot; here tells how the value in &quot;assignment&quot; was post-processed. This is needed because macro values have to be processed in a special way to be valid in future expansions; if this one wasn't processed like that, bt_add_macro_value() will do it for you. If you don't know how the value was post-processed, just supply 0 for &quot;options&quot;---that's guaranteed to describe something different from &quot;the right way&quot; for macros, so the post-processing will be done correctly.</p> <p>The processing done to macro values is mainly to ensure that we can get away with storing just a string in the macro table: macros invoked by the macro are themselves expanded, and all sub-strings are concatenated. For instance, if <b>btparse</b> parses these entries:</p>  <pre>   @string{and = &quot; and &quot;}
   @string{jim_n_bob = &quot;James Smith&quot; # and # &quot;Bob Jones&quot;}
    </pre> <p>then the value stored for &quot;jim_n_bob&quot; should obviously be the string &quot;James Smith and Bob Jones&quot;. To ensure this, <b>btparse</b> has to process the value of &quot;and&quot; differently from most BibTeX strings: in particular, whitespace is <i>not</i> collapsed before the string is stored. That way, the correct value, &quot; and &quot;, is interpolated into the value of &quot;jim_n_bob&quot;. Thus, all macro values have sub-macros expanded and strings concatenated before they are stored, but whitespace is not collapsed until the macro is used in a regular entry.</p> <p>This function calls bt_add_macro_text(), so the same proviso about redefining old macros applies---a warning will be issued, and the old value lost.</p> </dd> 
<dt>bt_delete_macro ()</dt> 
<dd> <pre>   void bt_delete_macro (char * macro);
    </pre> <p>Deletes a macro from the macro table. If &quot;macro&quot; isn't defined, takes no action.</p> </dd> 
<dt>bt_delete_all_macros ()</dt> 
<dd> <pre>   void bt_delete_all_macros (void);
    </pre> <p>Deletes all macros from the macro table.</p> </dd> 
<dt>bt_macro_length ()</dt> 
<dd> <pre>   int bt_macro_length (char *macro);
    </pre> <p>Returns the length of a macro's expansion text. If the macro is undefined, returns 0; no warning is issued.</p> </dd> 
<dt>bt_macro_text ()</dt> 
<dd> <pre>   char * bt_macro_text (char * macro,
                         char * filename,
                         int line);
    </pre> <p>Returns the expansion text of a macro. If the macro is not defined, issues a warning and returns &quot;NULL&quot;. &quot;filename&quot; and &quot;line&quot; are used for generating this warning; if they don't apply (i.e. you're not expanding the macro as a result of finding it in some file), supply &quot;NULL&quot; for &quot;filename&quot; and 0 for &quot;line&quot;.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>btparse</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p>
