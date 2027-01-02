---
title: "bt_input(3)"
name: "bt_input"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bt_input/"
description: "bt_input – input/parsing functions in btparse library"
---

<p>bt_input – input/parsing functions in btparse library</p> <h2>SYNOPSIS</h2>
<pre><code>   void  bt_set_stringopts (bt_metatype_t metatype, btshort options);
   AST * bt_parse_entry_s (char *    entry_text,
                           char *    filename,
                           int       line,
                           btshort    options,
                           boolean * status);
   AST * bt_parse_entry   (FILE *    infile,
                           char *    filename,
                           btshort    options,
                           boolean * status);
   AST * bt_parse_file    (char *    filename, 
                           btshort    options, 
                           boolean * overall_status);</code></pre><h2>DESCRIPTION</h2>
<p>The functions described here are used to read and parse BibTeX data, converting it from raw text to abstract-syntax trees (ASTs).</p>
<dl> 
<dt>bt_set_stringopts ()</dt> 
<dd> <pre>   void bt_set_stringopts (bt_metatype_t metatype, btshort options);
    </pre> <p>Set the string-processing options for a particular entry metatype. This affects the entry post-processing done by bt_parse_entry_s(), bt_parse_entry(), and bt_parse_file(). If bt_set_stringopts() is never called, the four metatypes default to the following sets of string options:</p>  <pre>   BTE_REGULAR    BTO_CONVERT | BTO_EXPAND | BTO_PASTE | BTO_COLLAPSE
   BTE_COMMENT    0
   BTE_PREAMBLE   0
   BTE_MACRODEF   BTO_CONVERT | BTO_EXPAND | BTO_PASTE
    </pre> <p>For example,</p>  <pre>   bt_set_stringopts (BTE_COMMENT, BTO_COLLAPSE);
    </pre> <p>will cause the library to collapse whitespace in the value from all comment entries; the AST returned by one of the &quot;bt_parse_*&quot; functions will reflect this change.</p> </dd> 
<dt>bt_parse_entry ()</dt> 
<dd> <pre>   AST * bt_parse_entry (FILE *    infile,
                         char *    filename,
                         btshort    options,
                         boolean * status);
    </pre> <p>Scans and parses the next BibTeX entry in &quot;infile&quot;. You should supply &quot;filename&quot; to help <b>btparse</b> generate accurate error messages; the library keeps track of &quot;infile&quot;'s current line number internally, so you don't need to pass that in. &quot;options&quot; should be a bitmap of non-string-processing options (currently, &quot;BTO_NOSTORE&quot; to disable storing macro expansions is the only such option). *status will be set to &quot;TRUE&quot; if the entry parsed successfully or with only minor warnings, and &quot;FALSE&quot; if there were any serious lexical or syntactic errors. If &quot;status&quot; is &quot;NULL&quot;, then the parse status will be unavailable to you. Both minor warnings and serious errors are reported on &quot;stderr&quot;.</p> <p>Returns a pointer to the abstract-syntax tree (AST) describing the entry just parsed, or &quot;NULL&quot; if no more entries were found in &quot;infile&quot; (this will leave &quot;infile&quot; at end-of-file). Do not attempt to second guess bt_parse_entry() by detecting end-of-file yourself; it must be allowed to determine this on its own so it can clean up some static data that is preserved between calls on the same file.</p> <p>bt_parse_entry() has two important restrictions that you should know about. First, you should let <b>btparse</b> manage all the input on the file; this is for reasons both superficial (so the library knows the current line number in order to generate accurate error messages) and fundamental (the library must be allowed to detect end-of-file in order to cleanup certain static variables and allow you to parse another file). Second, you cannot interleave the parsing of two different files; attempting to do so will result in a fatal error that will crash your program. This is a direct result of the static state maintained between calls of bt_parse_entry().</p> <p>Because of two distinct &quot;failures&quot; possible for bt_parse_entry() (end-of-file, which is expected but means to stop processing the current file; and error-in-input, which is not expected but allows you to continue processing the same file), you should usually call it like this:</p>  <pre>   while (entry = bt_parse_entry (file, filename, options, &amp;ok))
   {
      if (ok)
      {
         /* ... process entry ... */
      }
   }
    </pre> <p>At the end of this loop, &quot;feof (file)&quot; will be true.</p> </dd> 
<dt>bt_parse_entry_s ()</dt> 
<dd> <pre>   AST * bt_parse_entry_s (char *    entry_text,
                           char *    filename,
                           int       line,
                           btshort    options,
                           boolean * status)
    </pre> <p>Scans and parses a single complete BibTeX entry contained in a string, &quot;entry_text&quot;. If you read this string from a file, you should help <b>btparse</b> generate accurate error messages by supplying the name of the file as &quot;filename&quot; and the line number of the beginning of the entry as &quot;line&quot;; otherwise, set &quot;filename&quot; to &quot;NULL&quot; and &quot;line&quot; to 1. &quot;options&quot; and &quot;status&quot; are the same as for bt_parse_entry().</p> <p>Returns a pointer to the abstract-syntax tree (AST) describing the entry just parsed, and &quot;NULL&quot; if no entries were found in &quot;entry_text&quot; or if &quot;entry_text&quot; was &quot;NULL&quot;.</p> <p>You should call bt_parse_entry_s() once more than the total number of entries you wish to parse; on the final call, set &quot;entry_text&quot; to &quot;NULL&quot; so the function knows there's no more text to parse. This final call allows it to clean up some structures allocated on the first call. Thus, bt_parse_entry_s() is usually used like this:</p>  <pre>   char *  entry_text;
   btshort  options = 0;
   boolean ok;
   AST *   entry_ast;
   while (entry_text = get_more_text ())
   {
      entry_ast = bt_parse_entry_s (entry_text, NULL, 1, options, &amp;ok);
      if (ok)
      {
         /* ... process entry ... */
      }
   }
   bt_parse_entry_s (NULL, NULL, 1, options, NULL);    /* cleanup */
    </pre> <p>assuming that get_more_text() returns a pointer to the text of an entry to parse, or &quot;NULL&quot; if there's no more text available.</p> </dd> 
<dt>bt_parse_file ()</dt> 
<dd> <pre>   AST * bt_parse_file (char *    filename, 
                        btshort    options, 
                        boolean * status)
    </pre> <p>Scans and parses an entire BibTeX file. If &quot;filename&quot; is &quot;NULL&quot; or &quot;-&quot;, then &quot;stdin&quot; will be read; otherwise, attempts to open the named file. If this attempt fails, prints an error message to &quot;stderr&quot; and returns &quot;NULL&quot;. &quot;options&quot; and &quot;status&quot; are the same as for bt_parse_entry()---note that *status will be &quot;FALSE&quot; if there were <i>any</i> errors in the entire file; for finer granularity of error-checking, you should use bt_parse_entry().</p> <p>Returns a pointer to a linked list of ASTs representing the entries in the file, or &quot;NULL&quot; if no entries were found in the file. This list can be traversed with bt_next_entry(), and the individual entries then traversed as usual (see bt_traversal).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>btparse, bt_postprocess, bt_traversal</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p>
