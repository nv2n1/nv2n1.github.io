---
title: "Text::BibTeX::Value(3)"
name: "text-bibtex-value"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bibtex-value/"
description: "Text::BibTeX::Value – interfaces to BibTeX values and simple values"
---

<p>Text::BibTeX::Value – interfaces to BibTeX values and simple values</p> <h2>SYNOPSIS</h2>
<pre><code>   use Text::BibTeX;
   $entry = Text::BibTeX::Entry-&gt;new;
   # set the 'preserve_values' flag to 1 for this parse
   $entry-&gt;parse ($filename, $filehandle, 1);
   # 'get' method now returns a Text::BibTeX::Value object 
   # rather than a string
   $value = $entry-&gt;get ($field);
   # query the `Value' object (list of SimpleValue objects)
   @all_values = $value-&gt;values;
   $first_value = $value-&gt;value (0);
   $last_value = $value-&gt;value (-1);
   # query the simple value objects -- type will be one of BTAST_STRING,
   # BTAST_MACRO, or BTAST_NUMBER
   use Text::BibTex (':nodetypes');   # import "node type" constants
   $is_macro = ($first_value-&gt;type == BTAST_MACRO);
   $text = $first_value-&gt;text;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Text::BibTeX::Value&quot; module provides two classes, &quot;Text::BibTeX::Value&quot; and &quot;Text::BibTeX::SimpleValue&quot;, which respectively give you access to BibTeX &quot;compound values&quot; and &quot;simple values&quot;. Recall that every field value in a BibTeX entry is the concatenation of one or more simple values, and that each of those simple values may be a literal string, a macro (abbreviation), or a number. Normally with &quot;Text::BibTeX&quot;, field values are &quot;fully processed,&quot; so that you only have access to the string that results from expanding macros, converting numbers to strings, concatenating all sub-strings, and collapsing whitespace in the resulting string.</p>
<p>For example, in the following entry:</p>

<pre>   @article{homer97,
     author = &quot;Homer Simpson&quot; # and # &quot;Ned Flanders&quot;,
     title = {Territorial Imperatives in Modern Suburbia},
     journal = jss,
     year = 1997
   }
</pre>
<p>we see the full range of options. The &quot;author&quot; field consists of three simple values: a string, a macro (&quot;and&quot;), and another string. The &quot;title&quot; field is a single string, and the &quot;journal&quot; and &quot;year&quot; fields are, respectively, a single macro and a single number. If you parse this entry in the usual way:</p>

<pre>   $entry = Text::BibTeX::Entry-&gt;new($entry_text);
</pre>
<p>then the &quot;get&quot; method on $entry would return simple strings. Assuming that the &quot;and&quot; macro is defined as &quot; and &quot;, then</p>

<pre>   $entry-&gt;get ('author')
</pre>
<p>would return the Perl string &quot;Homer Simpson and Ned Flanders&quot;.</p>
<p>However, you can also request that the library preserve the input values in your entries, i.e. not lose the information about which values use macros, which values are composed of multiple simple values, and so on. There are two ways to make this request: per-file and per-entry. For a per-file request, use the &quot;preserve_values&quot; method on your &quot;File&quot; object:</p>

<pre>   $bibfile = Text::BibTeX::File-&gt;new($filename);
   $bibfile-&gt;preserve_values (1);
   $entry = Text::BibTeX::Entry-&gt;new($bibfile);
   $entry-&gt;get ($field);        # returns a Value object
   $bibfile-&gt;preserve_values (0);
   $entry = Text::BibTeX::Entry-&gt;new($bibfile);
   $entry-&gt;get ($field);        # returns a string
</pre>
<p>If you're not using a &quot;File&quot; object, or want to control things at a finer scale, then you have to pass in the &quot;preserve_values&quot; flag when invoking &quot;read&quot;, &quot;parse&quot;, or &quot;parse_s&quot; on your &quot;Entry&quot; objects:</p>

<pre>   # no File object, parsing from a string
   $entry = Text::BibTeX::Entry-&gt;new;
   $entry-&gt;parse_s ($entry_text, 0);  # preserve_values=0 (default)
   $entry-&gt;get ($field);        # returns a string
   $entry-&gt;parse_s ($entry_text, 1);
   $entry-&gt;get ($field);        # returns a Value object
   # using a File object, but want finer control
   $entry-&gt;read ($bibfile, 0);  # now get will return strings (default)
   $entry-&gt;read ($bibfile, 1);  # now get will return Value objects
</pre>
<p>A compound value, usually just called a value, is simply a list of simple values. The &quot;Text::BibTeX::Value&quot; class (hereinafter abbreviated as &quot;Value&quot;) provides a simple interface to this list; you can request the whole list, or an individual member of the list. The &quot;SimpleValue&quot; class gives you access to the innards of each simple value, which consist of the <i>type</i> and the <i>text</i>. The type just tells you if this simple value is a string, macro, or number; it is represented using the Perl translation of the &quot;node type&quot; enumeration from C. The possible types are &quot;BTAST_STRING&quot;, &quot;BTAST_NUMBER&quot;, and &quot;BTAST_MACRO&quot;. The text is just what appears in the original entry text, be it a string, number, or macro.</p>
<p>For example, we could parse the above entry in &quot;preserve values&quot; mode as follows:</p>

<pre>   $entry-&gt;parse_s ($entry_text, 1);   # preserve_values is 1
</pre>
<p>Then, using the &quot;get&quot; method on $entry would return not a string, but a &quot;Value&quot; object. We can get the list of all simple values using the &quot;values&quot; method, or a single value using &quot;value&quot;:</p>

<pre>   $author = $entry-&gt;get ('author');   # now a Text::BibTeX::Value object
   @all_values = $author-&gt;values;      # array of Text::BibTeX::SimpleValue
   $second = $author-&gt;value (1);       # same as $all_values[1]
</pre>
<p>The simple values may be queried using the &quot;Text::BibTeX::SimpleValue&quot; methods, &quot;type&quot; and &quot;text&quot;:</p>

<pre>   $all_values[0]-&gt;type;               # returns BTAST_STRING
   $second-&gt;type;                      # returns BTAST_MACRO
   $all_values[0]-&gt;text;               # &quot;Homer Simpson&quot;
   $second-&gt;text;                      # &quot;and&quot; (NOT the macro expansion!)
   $entry-&gt;get ('year')-&gt;value (0)-&gt;text;   # &quot;1997&quot;
</pre> <h2>METHODS</h2>
<p>Normally, you won't need to create &quot;Value&quot; or &quot;SimpleValue&quot; objects---they'll be created for you when an entry is parsed, and returned to you by the &quot;get&quot; method in the &quot;Entry&quot; class. Thus, the query methods (&quot;values&quot; and &quot;value&quot; for the &quot;Value&quot; class, &quot;type&quot; and &quot;text&quot; for &quot;SimpleValue&quot;) are probably all you need to worry about. If you wish, though, you can create new values and simple values using the two classes' respective constructors. You can also put newly-created &quot;Value&quot; objects back into an existing &quot;Entry&quot; object using the &quot;set&quot; entry method; it doesn't matter how the entry was parsed, this is acceptable anytime.</p> <h3>Text::BibTeX::Value methods</h3>
<dl> 
<dt>new (SVAL, ...)</dt> 
<dd>Creates a new &quot;Value&quot; object from a list of simple values. Each simple value, SVAL, may be either a &quot;SimpleValue&quot; object or a reference to a two-element list containing the type and text of the simple value. For example, one way to recreate the &quot;author&quot; field of the example entry in &quot;DESCRIPTION&quot; would be:  <pre>   $and_macro = Text::BibTeX::SimpleValue-&gt;new (BTAST_MACRO, 'and');
   $value = Text::BibTeX::Value-&gt;new 
      ([BTAST_STRING, 'Homer Simpson'],
       $and_macro,
       [BTAST_STRING, 'Ned Flanders']);
    </pre> <p>The resulting &quot;Value&quot; object could then be installed into an entry using the &quot;set&quot; method of the &quot;Entry&quot; class.</p> </dd> 
<dt>values ()</dt> 
<dd>Returns the list of &quot;SimpleValue&quot; objects that make up a &quot;Value&quot; object.</dd> 
<dt>value (NUM)</dt> 
<dd>Returns the NUM'th &quot;SimpleValue&quot; object from the list of &quot;SimpleValue&quot; objects that make up a &quot;Value&quot; object. This is just like a Perl array reference: NUM is zero-based, and negative numbers count from the end of the array.</dd>
</dl> <h3>Text::BibTeX::SimpleValue methods</h3>
<dl> 
<dt>new (TYPE, TEXT)</dt> 
<dd>Creates a new &quot;SimpleValue&quot; object with the specified TYPE and TEXT. TYPE must be one of the allowed types for BibTeX simple values, i.e. &quot;BTAST_STRING&quot;, &quot;BTAST_NUMBER&quot;, or &quot;BTAST_MACRO&quot;. You'll probably want to import these constants from &quot;Text::BibTeX&quot; using the &quot;nodetypes&quot; export tag:  <pre>   use Text::BibTeX qw(:nodetypes);
    </pre> <p>TEXT may be any string. Note that if TYPE is &quot;BTAST_NUMBER&quot; and TEXT is not a string of digits, the &quot;SimpleValue&quot; object will be created anyways, but a warning will be issued. No warning is issued about non-existent macros.</p> </dd> 
<dt>type ()</dt> 
<dd>Returns the type of a simple value. This will be one of the allowed &quot;node types&quot; as described under &quot;new&quot; above.</dd> 
<dt>text ()</dt> 
<dd>Returns the text of a simple value. This is just the text that appears in the original entry---unexpanded macro name, or unconverted number. (Of course, converting numbers doesn't make any difference from Perl; in fact, it's all the same in C too, since the C code just keeps numbers as strings of digits. It's simply a matter of whether the string of digits is represented as a string or a number, which you might be interested in knowing if you want to preserve the structure of the input as much possible.)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Text::BibTeX, Text::BibTeX::File, Text::BibTeX::Entry</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 by Gregory P. Ward. All rights reserved. This file is part of the Text::BibTeX library. This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
