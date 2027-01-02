---
title: "Text::BibTeX::Entry(3)"
name: "text-bibtex-entry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bibtex-entry/"
description: "Text::BibTeX::Entry – read and parse BibTeX files"
---

<p>Text::BibTeX::Entry – read and parse BibTeX files</p> <h2>SYNOPSIS</h2>
<pre><code>   use Text::BibTeX::Entry;
   # ...assuming that $bibfile and $newbib are both objects of class
   # Text::BibTeX::File, opened for reading and writing (respectively):
   # Entry creation/parsing methods:
   $entry = Text::BibTeX::Entry-&gt;new();
   $entry-&gt;read ($bibfile);
   $entry-&gt;parse ($filename, $filehandle);
   $entry-&gt;parse_s ($entry_text);
   # or:
   $entry = Text::BibTeX::Entry-&gt;new( $bibfile );
   $entry = Text::BibTeX::Entry-&gt;new( $filename, $filehandle );
   $entry = Text::BibTeX::Entry-&gt;new( $entry_text );
   
   # Entry query methods
   warn "error in input" unless $entry-&gt;parse_ok;
   $metatype = $entry-&gt;metatype;
   $type = $entry-&gt;type;
   # if metatype is BTE_REGULAR or BTE_MACRODEF:
   $key = $entry-&gt;key;                  # only for BTE_REGULAR metatype
   $num_fields = $entry-&gt;num_fields;
   @fieldlist = $entry-&gt;fieldlist;
   $has_title = $entry-&gt;exists ('title');
   $title = $entry-&gt;get ('title');
   # or:
   ($val1,$val2,...$valn) = $entry-&gt;get ($field1, $field2, ..., $fieldn);
   # if metatype is BTE_COMMENT or BTE_PREAMBLE:
   $value = $entry-&gt;value;
   # Author name methods 
   @authors = $entry-&gt;split ('author');
   ($first_author) = $entry-&gt;names ('author');
   # Entry modification methods
   $entry-&gt;set_type ($new_type);
   $entry-&gt;set_key ($new_key);
   $entry-&gt;set ('title', $new_title);
   # or:
   $entry-&gt;set ($field1, $val1, $field2, $val2, ..., $fieldn, $valn);
   $entry-&gt;delete (@fields);
   $entry-&gt;set_fieldlist (\@fieldlist);
   # Entry output methods
   $entry-&gt;write ($newbib);
   $entry-&gt;print ($filehandle);
   $entry_text = $entry-&gt;print_s;
   # Reset internal parser state:
   $entry = Text::BibTeX::Entry-&gt;new();
   $entry-&gt;parse ($filename, undef);
   $entry-&gt;parse_s (undef);
   # or:
   $entry = Text::BibTeX::Entry-&gt;new( $filename, undef );
   $entry = Text::BibTeX::Entry-&gt;new( undef );
   # Miscellaneous methods
   $entry-&gt;warn ($entry_warning);
   # or:
   $entry-&gt;warn ($field_warning, $field);
   $entry-&gt;clone;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Text::BibTeX::Entry&quot; does all the real work of reading and parsing BibTeX files. (Well, actually it just provides an object-oriented Perl front-end to a C library that does all that. But that's not important right now.)</p>
<p>BibTeX entries can be read either from &quot;Text::BibTeX::File&quot; objects (using the &quot;read&quot; method), or directly from a filehandle (using the &quot;parse&quot; method), or from a string (using &quot;parse_s&quot;). The first is preferable, since you don't have to worry about supplying the filename, and because of the extra functionality provided by the &quot;Text::BibTeX::File&quot; class. Currently, this means that you may specify the <i>database structure</i> to which entries are expected to conform via the &quot;File&quot; class. This lets you ensure that entries follow the rules for required fields and mutually constrained fields for a particular type of database, and also gives you access to all the methods of the <i>structured entry class</i> for this database structure. See Text::BibTeX::Structure for details on database structures.</p>
<p>Once you have the entry, you can query it or change it in a variety of ways. The query methods are &quot;parse_ok&quot;, &quot;type&quot;, &quot;key&quot;, &quot;num_fields&quot;, &quot;fieldlist&quot;, &quot;exists&quot;, and &quot;get&quot;. Methods for changing the entry are &quot;set_type&quot;, &quot;set_key&quot;, &quot;set_fieldlist&quot;, &quot;delete&quot;, and &quot;set&quot;.</p>
<p>Finally, you can output BibTeX entries, again either to an open &quot;Text::BibTeX::File&quot; object, a filehandle or a string. (A filehandle or &quot;File&quot; object must, of course, have been opened in write mode.) Output to a &quot;File&quot; object is done with the &quot;write&quot; method, to a filehandle via &quot;print&quot;, and to a string with &quot;print_s&quot;. Using the &quot;File&quot; class is recommended for future extensibility, although it currently doesn't offer anything extra.</p> <h2>METHODS</h2> <h3>Entry creation/parsing methods</h3>
<dl> 
<dt>new ([OPTS ,] [SOURCE])</dt> 
<dd>Creates a new &quot;Text::BibTeX::Entry&quot; object. If the SOURCE parameter is supplied, it must be one of the following: a &quot;Text::BibTeX::File&quot; (or descendant class) object, a filename/filehandle pair, or a string. Calls &quot;read&quot; to read from a &quot;Text::BibTeX::File&quot; object, &quot;parse&quot; to read from a filehandle, and &quot;parse_s&quot; to read from a string. <p>A filehandle can be specified as a GLOB reference, or as an &quot;IO::Handle&quot; (or descendants) object, or as a &quot;FileHandle&quot; (or descendants) object. (But there's really no point in using &quot;FileHandle&quot; objects, since &quot;Text::BibTeX&quot; requires Perl 5.004, which always includes the &quot;IO&quot; modules.) You can <i>not</i> pass in the name of a filehandle as a string, though, because &quot;Text::BibTeX::Entry&quot; conforms to the &quot;use strict&quot; pragma (which disallows such symbolic references).</p> <p>The corresponding filename should be supplied in order to allow for accurate error messages; if you simply don't have the filename, you can pass &quot;undef&quot; and you'll get error messages without a filename. (It's probably better to rearrange your code so that the filename is available, though.)</p> <p>Thus, the following are equivalent to read from a file named by $filename (error handling ignored):</p>  <pre>   # good ol' fashioned filehandle and GLOB ref
   open (BIBFILE, $filename);
   $entry = Text::BibTeX::Entry-&gt;new($filename, \*BIBFILE);
   # newfangled IO::File thingy
   $file = IO::File-&gt;new($filename);
   $entry = Text::BibTeX::Entry-&gt;new($filename, $file);
    </pre> <p>But using a &quot;Text::BibTeX::File&quot; object is simpler and preferred:</p>  <pre>   $file  = Text::BibTeX::File-&gt;new($filename);
   $entry = Text::BibTeX::Entry-&gt;new($file);
    </pre> <p>Returns the new object, unless SOURCE is supplied and reading/parsing the entry fails (e.g., due to end of file) -- then it returns false.</p> <p>You may supply a reference to an option hash as first argument. Supported options are:</p> </dd>
</dl> <dl> 
<dt>BINMODE</dt> 
<dd>Set the way Text::BibTeX deals with strings. By default it manages strings as bytes. You can set BINMODE to 'utf-8' to get NFC normalized <p>Text::BibTeX::Entry-&gt;new( <br/> { binmode =&gt; 'utf-8', normalization =&gt; 'NFD' }, <br/> $file });</p> </dd> 
<dt>NORMALIZATION</dt> 
<dd>UTF-8 strings and you can customise the normalization with the NORMALIZATION option.</dd>
</dl> 
<dl> 
<dt>clone</dt> 
<dd>Clone a Text::BibTeX::Entry object, returning the clone. This re-uses the reference to any Text::BibTeX::Structure or Text::BibTeX::File but copies everything else, so that the clone can be modified apart from the original.</dd> 
<dt>read (BIBFILE)</dt> 
<dd>Reads and parses an entry from BIBFILE, which must be a &quot;Text::BibTeX::File&quot; object (or descendant). The next entry will be read from the file associated with that object. <p>Returns the same as &quot;parse&quot; (or &quot;parse_s&quot;): false if no entry found (e.g., at end-of-file), true otherwise. To see if the parse itself failed (due to errors in the input), call the &quot;parse_ok&quot; method.</p> </dd> 
<dt>parse (FILENAME, FILEHANDLE)</dt> 
<dd>Reads and parses the next entry from FILEHANDLE. (That is, it scans the input until an '@' sign is seen, and then slurps up to the next '@' sign. Everything between the two '@' signs [including the first one, but not the second one -- it's pushed back onto the input stream for the next entry] is parsed as a BibTeX entry, with the simultaneous construction of an abstract syntax tree [AST]. The AST is traversed to ferret out the most interesting information, and this is stuffed into a Perl hash, which coincidentally is the &quot;Text::BibTeX::Entry&quot; object you've been tossing around. But you don't need to know any of that -- I just figured if you've read this far, you might want to know something about the inner workings of this module.) <p>The success of the parse is stored internally so that you can later query it with the &quot;parse_ok&quot; method. Even in the presence of syntax errors, you'll usually get something resembling your input, but it's usually not wise to try to do anything with it. Just call &quot;parse_ok&quot;, and if it returns false then silently skip to the next entry. (The error messages printed out by the parser should be quite adequate for the user to figure out what's wrong. And no, there's currently no way for you to capture or redirect those error messages -- they're always printed to &quot;stderr&quot; by the underlying C code. That should change in future releases.)</p> <p>If no '@' signs are seen on the input before reaching end-of-file, then we've exhausted all the entries in the file, and &quot;parse&quot; returns a false value. Otherwise, it returns a true value -- even if there were syntax errors. Hence, it's important to check &quot;parse_ok&quot;.</p> <p>The FILENAME parameter is only used for generating error messages, but anybody using your program will certainly appreciate your setting it correctly!</p> <p>Passing &quot;undef&quot; to FILEHANDLE will reset the state of the underlying C parser, which is required in order to parse multiple files.</p> </dd> 
<dt>parse_s (TEXT)</dt> 
<dd>Parses a BibTeX entry (using the above rules) from the string TEXT. The string is not modified; repeatedly calling &quot;parse_s&quot; with the same string will give you the same results each time. Thus, there's no point in putting multiple entries in one string. <p>Passing &quot;undef&quot; to TEXT will reset the state of the underlying C parser, which may be required in order to parse multiple strings.</p> </dd>
</dl> <h3>Entry query methods</h3>
<dl> 
<dt>parse_ok ()</dt> 
<dd>Returns false if there were any serious errors encountered while parsing the entry. (A &quot;serious&quot; error is a lexical or syntax error; currently, warnings such as &quot;undefined macro&quot; result in an error message being printed to &quot;stderr&quot; for the user's edification, but no notice is available to the calling code.)</dd> 
<dt>type ()</dt> 
<dd>Returns the type of the entry. (The `type' is the word that follows the '@' sign; e.g. `article', `book', `inproceedings', etc. for the standard BibTeX styles.)</dd> 
<dt>metatype ()</dt> 
<dd>Returns the metatype of the entry. (The `metatype' is a numeric value used to classify entry types into four groups: comment, preamble, macro definition (@string entries), and regular (all other entry types). &quot;Text::BibTeX&quot; exports four constants for these metatypes: &quot;BTE_COMMENT&quot;, &quot;BTE_PREAMBLE&quot;, &quot;BTE_MACRODEF&quot;, and &quot;BTE_REGULAR&quot;.)</dd> 
<dt>key ()</dt> 
<dd>Returns the key of the entry. (The key is the token immediately following the opening `{' or `(' in &quot;regular&quot; entries. Returns &quot;undef&quot; for entries that don't have a key, such as macro definition (@string) entries.)</dd> 
<dt>num_fields ()</dt> 
<dd>Returns the number of fields in the entry. (Note that, currently, this is <i>not</i> equivalent to putting &quot;scalar&quot; in front of a call to &quot;fieldlist&quot;. See below for the consequences of calling &quot;fieldlist&quot; in a scalar context.)</dd> 
<dt>fieldlist ()</dt> 
<dd>Returns the list of fields in the entry. <p><b>WARNING</b> In scalar context, it no longer returns a reference to the object's own list of fields.</p> </dd> 
<dt>exists (FIELD)</dt> 
<dd>Returns true if a field named FIELD is present in the entry, false otherwise.</dd> 
<dt>get (FIELD, ...)</dt> 
<dd>Returns the value of one or more FIELDs, as a list of values. For example:  <pre>   $author = $entry-&gt;get ('author');
   ($author, $editor) = $entry-&gt;get ('author', 'editor');
    </pre> <p>If a FIELD is not present in the entry, &quot;undef&quot; will be returned at its place in the return list. However, you can't completely trust this as a test for presence or absence of a field; it is possible for a field to be present but undefined. Currently this can only happen due to certain syntax errors in the input, or if you pass an undefined value to &quot;set&quot;, or if you create a new field with &quot;set_fieldlist&quot; (the new field's value is implicitly set to &quot;undef&quot;).</p> <p>Normally, the field value is what the input looks like after &quot;maximal processing&quot;--quote characters are removed, whitespace is collapsed (the same way that BibTeX itself does it), macros are expanded, and multiple tokens are pasted together. (See bt_postprocess for details on the post-processing performed by <b>btparse</b>.)</p> <p>For example, if your input file has the following:</p>  <pre>   @string{of = &quot;of&quot;}
   @string{foobars = &quot;Foobars&quot;}
   @article{foobar,
     title = {   The Mating Habits      } # of # &quot; Adult   &quot; # foobars
   }
    </pre> <p>then using &quot;get&quot; to query the value of the &quot;title&quot; field from the &quot;foobar&quot; entry would give the string &quot;The Mating Habits of Adult Foobars&quot;.</p> <p>However, in certain circumstances you may wish to preserve the values as they appear in the input. This is done by setting a &quot;preserve_values&quot; flag at some point; then, &quot;get&quot; will return not strings but &quot;Text::BibTeX::Value&quot; objects. Each &quot;Value&quot; object is a list of &quot;Text::BibTeX::SimpleValue&quot; objects, which in turn consists of a simple value type (string, macro, or number) and the text of the simple value. Various ways to set the &quot;preserve_values&quot; flag and the interface to both &quot;Value&quot; and &quot;SimpleValue&quot; objects are described in Text::BibTeX::Value.</p> </dd> 
<dt>value ()</dt> 
<dd>Returns the single string associated with @comment and @preamble entries. For instance, the entry  <pre>   @preamble{&quot; This is   a preamble&quot; # 
             {---the concatenation of several strings}}
    </pre> <p>would return a value of &quot;This is a preamble---the concatenation of several strings&quot;.</p> <p>If this entry was parsed in &quot;value preservation&quot; mode, then &quot;value&quot; acts like &quot;get&quot;, and returns a &quot;Value&quot; object rather than a simple string.</p> </dd>
</dl> <h3>Author name methods</h3>
<p>This is the only part of the module that makes any assumption about the nature of the data, namely that certain fields are lists delimited by a simple word such as &quot;and&quot;, and that the delimited sub-strings are human names of the &quot;First von Last&quot; or &quot;von Last, Jr., First&quot; style used by BibTeX. If you are using this module for anything other than bibliographic data, you can most likely forget about these two methods. However, if you are in fact hacking on BibTeX-style bibliographic data, these could come in very handy -- the name-parsing done by BibTeX is not trivial, and the list-splitting would also be a pain to implement in Perl because you have to pay attention to brace-depth. (Not that it wasn't a pain to implement in C -- it's just a lot more efficient than a Perl implementation would be.)</p>
<p>Incidentally, both of these methods assume that the strings being split have already been &quot;collapsed&quot; in the BibTeX way, i.e. all leading and trailing whitespace removed and internal whitespace reduced to single spaces. This should always be the case when using these two methods on a &quot;Text::BibTeX::Entry&quot; object, but these are actually just front ends to more general functions in &quot;Text::BibTeX&quot;. (More general in that you supply the string to be parsed, rather than supplying the name of an entry field.) Should you ever use those more general functions directly, you might have to worry about collapsing whitespace; see Text::BibTeX (the &quot;split_list&quot; and &quot;split_name&quot; functions in particular) for more information.</p>
<p>Please note that the interface to author name parsing is experimental, subject to change, and open to discussion. Please let me know if you have problems with it, think it's just perfect, or whatever.</p>
<dl> 
<dt>split (FIELD [, DELIM [, DESC]])</dt> 
<dd>Splits the value of FIELD on DELIM (default: `and'). Don't assume that this works the same as Perl's builtin &quot;split&quot; just because the names are the same: in particular, DELIM must be a simple string (no regexps), and delimiters that are at the beginning or end of the string, or at non-zero brace depth, or not surrounded by whitespace, are ignored. Some examples might illuminate matters:  <pre>   if field F is...                then split (F) returns...
   'Name1 and Name2'               ('Name1', 'Name2')
   'Name1 and and Name2'           ('Name1', undef, 'Name2')
   'Name1 and'                     ('Name1 and')
   'and Name2'                     ('and Name2')
   'Name1 {and} Name2 and Name3'   ('Name1 {and} Name2', 'Name3')
   '{Name1 and Name2} and Name3'   ('{Name1 and Name2}', 'Name3')
    </pre> <p>Note that a warning will be issued for empty names (as in the second example above). A warning ought to be issued for delimiters at the beginning or end of a string, but currently this isn't done. (Hmmm.)</p> <p>DESC is a one-word description of the substrings; it defaults to 'name'. It is only used for generating warning messages.</p> </dd> 
<dt>names (FIELD)</dt> 
<dd>Splits FIELD as described above, and further splits each name into four components: first, von, last, and jr. <p>Returns a list of &quot;Text::BibTeX::Name&quot; objects, each of which represents one name. Use the &quot;part&quot; method to query these objects; see Text::BibTeX::Name for details on the interface to name objects (and on name-parsing as well).</p> <p>For example if this entry:</p>  <pre>   @article{foo,
            author = {John Smith and 
                      Hacker, J. Random and
                      Ludwig van Beethoven and
                      {Foo, Bar and Company}}}
    </pre> <p>has been parsed into a &quot;Text::BibTeX::Entry&quot; object $entry, then</p>  <pre>   @names = $entry-&gt;names ('author');
    </pre> <p>will put a list of &quot;Text::BibTeX::Name&quot; objects in @names. These can be queried individually as described in Text::BibTeX::Name; for instance,</p>  <pre>   @last = $names[0]-&gt;part ('last');
    </pre> <p>would put the list of tokens comprising the last name of the first author into the @last array: &quot;('Smith')&quot;.</p> </dd>
</dl> <h3>Entry modification methods</h3>
<dl> 
<dt>set_type (TYPE)</dt> 
<dd>Sets the entry's type.</dd> 
<dt>set_metatype (METATYPE)</dt> 
<dd>Sets the entry's metatype (must be one of the four constants &quot;BTE_COMMENT&quot;, &quot;BTE_PREAMBLE&quot;, &quot;BTE_MACRODEF&quot;, and &quot;BTE_REGULAR&quot;, which are all optionally exported from &quot;Text::BibTeX&quot;).</dd> 
<dt>set_key (KEY)</dt> 
<dd>Sets the entry's key.</dd> 
<dt>set (FIELD, VALUE, ...)</dt> 
<dd>Sets the value of field FIELD. (VALUE might be &quot;undef&quot; or unsupplied, in which case FIELD will simply be set to &quot;undef&quot; -- this is where the difference between the &quot;exists&quot; method and testing the definedness of field values becomes clear.) <p>Multiple (FIELD, VALUE) pairs may be supplied; they will be processed in order (i.e. the input is treated like a list, not a hash). For example:</p>  <pre>   $entry-&gt;set ('author', $author);
   $entry-&gt;set ('author', $author, 'editor', $editor);
    </pre> <p>VALUE can be either a simple string or a &quot;Text::BibTeX::Value&quot; object; it doesn't matter if the entry was parsed in &quot;full post-processing&quot; or &quot;preserve input values&quot; mode.</p> </dd> 
<dt>delete (FIELD)</dt> 
<dd>Deletes field FIELD from an entry.</dd> 
<dt>set_fieldlist (FIELDLIST)</dt> 
<dd>Sets the entry's list of fields to FIELDLIST, which must be a list reference. If any of the field names supplied in FIELDLIST are not currently present in the entry, they are created with the value &quot;undef&quot; and a warning is printed. Conversely, if any of the fields currently present in the entry are not named in the list of fields supplied to &quot;set_fields&quot;, they are deleted from the entry and another warning is printed.</dd>
</dl> <h3>Entry output methods</h3>
<dl> 
<dt>write (BIBFILE)</dt> 
<dd>Prints a BibTeX entry on the filehandle associated with BIBFILE (which should be a &quot;Text::BibTeX::File&quot; object, opened for output). Currently the printout is not particularly human-friendly; a highly configurable pretty-printer will be developed eventually.</dd> 
<dt>print (FILEHANDLE)</dt> 
<dd>Prints a BibTeX entry on FILEHANDLE.</dd> 
<dt>print_s ()</dt> 
<dd>Prints a BibTeX entry to a string, which is the return value.</dd>
</dl> <h3>Miscellaneous methods</h3>
<dl> 
<dt>warn (WARNING [, FIELD])</dt> 
<dd>Prepends a bit of location information (filename and line number(s)) to WARNING, appends a newline, and passes it to Perl's &quot;warn&quot;. If FIELD is supplied, the line number given is just that of the field; otherwise, the range of lines for the whole entry is given. (Well, almost -- currently, the line number of the last field is used as the last line of the whole entry. This is a bug.) <p>For example, if lines 10-15 of file <i>foo.bib</i> look like this:</p>  <pre>   @article{homer97,
     author = {Homer Simpson and Ned Flanders},
     title = {Territorial Imperatives in Modern Suburbia},
     journal = {Journal of Suburban Studies},
     year = 1997
   }
    </pre> <p>then, after parsing this entry to $entry, the calls</p>  <pre>   $entry-&gt;warn ('what a silly entry');
   $entry-&gt;warn ('what a silly journal', 'journal');
    </pre> <p>would result in the following warnings being issued:</p>  <pre>   foo.bib, lines 10-14: what a silly entry
   foo.bib, line 13: what a silly journal
    </pre> </dd> 
<dt>line ([FIELD])</dt> 
<dd>Returns the line number of FIELD. If the entry was parsed from a string, this still works--it's just the line number relative to the start of the string. If the entry was parsed from a file, this works just as you'd expect it to: it returns the absolute line number with respect to the whole file. Line numbers are one-based. <p>If FIELD is not supplied, returns a two-element list containing the line numbers of the beginning and end of the whole entry. (Actually, the &quot;end&quot; line number is currently inaccurate: it's really the the line number of the last field in the entry. But it's better than nothing.)</p> </dd> 
<dt>filename ()</dt> 
<dd>Returns the name of the file from which the entry was parsed. Only works if the file is represented by a &quot;Text::BibTeX::File&quot; object---if you just passed a filename/filehandle pair to &quot;parse&quot;, you can't get the filename back. (Sorry.)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Text::BibTeX, Text::BibTeX::File, Text::BibTeX::Structure</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 by Gregory P. Ward. All rights reserved. This file is part of the Text::BibTeX library. This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
