---
title: "Text::Diff(3)"
name: "text-diff"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-diff/"
description: "Text::Diff – Perform diffs on files and record sets"
---

<p>Text::Diff – Perform diffs on files and record sets</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Diff;
    ## Mix and match filenames, strings, file handles, producer subs,
    ## or arrays of records; returns diff in a string.
    ## WARNING: can return B&lt;large&gt; diffs for large files.
    my $diff = diff "file1.txt", "file2.txt", { STYLE =&gt; "Context" };
    my $diff = diff \$string1,   \$string2,   \%options;
    my $diff = diff \*FH1,       \*FH2;
    my $diff = diff \&amp;reader1,   \&amp;reader2;
    my $diff = diff \@records1,  \@records2;
    ## May also mix input types:
    my $diff = diff \@records1,  "file_B.txt";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;diff()&quot; provides a basic set of services akin to the GNU &quot;diff&quot; utility. It is not anywhere near as feature complete as GNU &quot;diff&quot;, but it is better integrated with Perl and available on all platforms. It is often faster than shelling out to a system's &quot;diff&quot; executable for small files, and generally slower on larger files.</p>
<p>Relies on Algorithm::Diff for, well, the algorithm. This may not produce the same exact diff as a system's local &quot;diff&quot; executable, but it will be a valid diff and comprehensible by &quot;patch&quot;. We haven't seen any differences between Algorithm::Diff's logic and GNU &quot;diff&quot;'s, but we have not examined them to make sure they are indeed identical.</p>
<p><b>Note</b>: If you don't want to import the &quot;diff&quot; function, do one of the following:</p>

<pre>   use Text::Diff ();
   require Text::Diff;
</pre>
<p>That's a pretty rare occurrence, so &quot;diff()&quot; is exported by default.</p>
<p>If you pass a filename, but the file can't be read, then &quot;diff()&quot; will &quot;croak&quot;.</p> <h2>OPTIONS</h2>
<p>&quot;diff()&quot; takes two parameters from which to draw input and a set of options to control its output. The options are:</p>
<dl> 
<dt>FILENAME_A, MTIME_A, FILENAME_B, MTIME_B</dt> 
<dd>The name of the file and the modification time &quot;files&quot;. <p>These are filled in automatically for each file when &quot;diff()&quot; is passed a filename, unless a defined value is passed in.</p> <p>If a filename is not passed in and FILENAME_A and FILENAME_B are not provided or are &quot;undef&quot;, the header will not be printed.</p> <p>Unused on &quot;OldStyle&quot; diffs.</p> </dd> 
<dt>OFFSET_A, OFFSET_B</dt> 
<dd>The index of the first line / element. These default to 1 for all parameter types except ARRAY references, for which the default is 0. This is because ARRAY references are presumed to be data structures, while the others are line-oriented text.</dd> 
<dt>STYLE</dt> 
<dd>&quot;Unified&quot;, &quot;Context&quot;, &quot;OldStyle&quot;, or an object or class reference for a class providing &quot;file_header()&quot;, &quot;hunk_header()&quot;, &quot;hunk()&quot;, &quot;hunk_footer()&quot; and &quot;file_footer()&quot; methods. The two <b>footer()</b> methods are provided for overloading only; none of the formats provide them. <p>Defaults to &quot;Unified&quot; (unlike standard &quot;diff&quot;, but Unified is what's most often used in submitting patches and is the most human readable of the three.</p> <p>If the package indicated by the STYLE has no &quot;hunk()&quot; method, &quot;diff()&quot; will load it automatically (lazy loading). Since all such packages should inherit from &quot;Text::Diff::Base&quot;, this should be marvy.</p> <p>Styles may be specified as class names (&quot;STYLE =&gt; 'Foo'&quot;), in which case they will be &quot;new()&quot;ed with no parameters, or as objects (&quot;STYLE =&gt; Foo-&gt;new&quot;).</p> </dd> 
<dt>CONTEXT</dt> 
<dd>How many lines before and after each diff to display. Ignored on old-style diffs. Defaults to 3.</dd> 
<dt>OUTPUT</dt> 
<dd>Examples and their equivalent subroutines:  <pre>    OUTPUT   =&gt; \*FOOHANDLE,   # like: sub { print FOOHANDLE shift() }
    OUTPUT   =&gt; \$output,      # like: sub { $output .= shift }
    OUTPUT   =&gt; \@output,      # like: sub { push @output, shift }
    OUTPUT   =&gt; sub { $output .= shift },
    </pre> <p>If no &quot;OUTPUT&quot; is supplied, returns the diffs in a string. If &quot;OUTPUT&quot; is a &quot;CODE&quot; ref, it will be called once with the (optional) file header, and once for each hunk body with the text to emit. If &quot;OUTPUT&quot; is an IO::Handle, output will be emitted to that handle.</p> </dd> 
<dt>FILENAME_PREFIX_A, FILENAME_PREFIX_B</dt> 
<dd>The string to print before the filename in the header. Unused on &quot;OldStyle&quot; diffs. Defaults are &quot;---&quot;, &quot;+++&quot; for Unified and &quot;***&quot;, &quot;+++&quot; for Context.</dd> 
<dt>KEYGEN, KEYGEN_ARGS</dt> 
<dd>These are passed to &quot;traverse_sequences&quot; in Algorithm::Diff.</dd>
</dl>
<p><b>Note</b>: if neither &quot;FILENAME_&quot; option is defined, the header will not be printed. If at least one is present, the other and both &quot;MTIME_&quot; options must be present or &quot;Use of undefined variable&quot; warnings will be generated (except on &quot;OldStyle&quot; diffs, which ignores these options).</p> <h2>Formatting Classes</h2>
<p>These functions implement the output formats. They are grouped in to classes so &quot;diff()&quot; can use class names to call the correct set of output routines and so that you may inherit from them easily. There are no constructors or instance methods for these classes, though subclasses may provide them if need be.</p>
<p>Each class has &quot;file_header()&quot;, &quot;hunk_header()&quot;, &quot;hunk()&quot;, and &quot;footer()&quot; methods identical to those documented in the &quot;Text::Diff::Unified&quot; section. &quot;header()&quot; is called before the &quot;hunk()&quot; is first called, &quot;footer()&quot; afterwards. The default footer function is an empty method provided for overloading:</p>

<pre>    sub footer { return &quot;End of patch\n&quot; }
</pre>
<p>Some output formats are provided by external modules (which are loaded automatically), such as Text::Diff::Table. These are are documented here to keep the documentation simple.</p> <h3>Text::Diff::Base</h3>
<p>Returns &quot;&quot; for all methods (other than &quot;new()&quot;).</p> <h3>Text::Diff::Unified</h3>
<pre>  --- A   Mon Nov 12 23:49:30 2001
  +++ B   Mon Nov 12 23:49:30 2001
  @@ -2,13 +2,13 @@
   2
   3
   4
  -5d
  +5a
   6
   7
   8
   9
  +9a
   10
   11
  -11d
   12
   13
</pre>
<dl> 
<dt>Text::Diff::Unified::file_header</dt> 
<dd> <pre>  $s = Text::Diff::Unified-&gt;file_header( $options );
    </pre> <p>Returns a string containing a unified header. The sole parameter is the &quot;options&quot; hash passed in to &quot;diff()&quot;, containing at least:</p>  <pre>  FILENAME_A  =&gt; $fn1,
  MTIME_A     =&gt; $mtime1,
  FILENAME_B  =&gt; $fn2,
  MTIME_B     =&gt; $mtime2
    </pre> <p>May also contain</p>  <pre>  FILENAME_PREFIX_A    =&gt; &quot;---&quot;,
  FILENAME_PREFIX_B    =&gt; &quot;+++&quot;,
    </pre> <p>to override the default prefixes (default values shown).</p> </dd> 
<dt>Text::Diff::Unified::hunk_header</dt> 
<dd> <pre>  Text::Diff::Unified-&gt;hunk_header( \@ops, $options );
    </pre> <p>Returns a string containing the heading of one hunk of unified diff.</p> </dd> 
<dt>Text::Diff::Unified::hunk</dt> 
<dd> <pre>  Text::Diff::Unified-&gt;hunk( \@seq_a, \@seq_b, \@ops, $options );
    </pre> <p>Returns a string containing the output of one hunk of unified diff.</p> </dd>
</dl> <h3>Text::Diff::Table</h3>
<pre>  +--+----------------------------------+--+------------------------------+
  |  |../Test-Differences-0.2/MANIFEST  |  |../Test-Differences/MANIFEST  |
  |  |Thu Dec 13 15:38:49 2001          |  |Sat Dec 15 02:09:44 2001      |
  +--+----------------------------------+--+------------------------------+
  |  |                                  * 1|Changes                       *
  | 1|Differences.pm                    | 2|Differences.pm                |
  | 2|MANIFEST                          | 3|MANIFEST                      |
  |  |                                  * 4|MANIFEST.SKIP                 *
  | 3|Makefile.PL                       | 5|Makefile.PL                   |
  |  |                                  * 6|t/00escape.t                  *
  | 4|t/00flatten.t                     | 7|t/00flatten.t                 |
  | 5|t/01text_vs_data.t                | 8|t/01text_vs_data.t            |
  | 6|t/10test.t                        | 9|t/10test.t                    |
  +--+----------------------------------+--+------------------------------+
</pre>
<p>This format also goes to some pains to highlight &quot;invisible&quot; characters on differing elements by selectively escaping whitespace:</p>

<pre>  +--+--------------------------+--------------------------+
  |  |demo_ws_A.txt             |demo_ws_B.txt             |
  |  |Fri Dec 21 08:36:32 2001  |Fri Dec 21 08:36:50 2001  |
  +--+--------------------------+--------------------------+
  | 1|identical                 |identical                 |
  * 2|        spaced in         |        also spaced in    *
  * 3|embedded space            |embedded        tab       *
  | 4|identical                 |identical                 |
  * 5|        spaced in         |\ttabbed in               *
  * 6|trailing spaces\s\s\n     |trailing tabs\t\t\n       *
  | 7|identical                 |identical                 |
  * 8|lf line\n                 |crlf line\r\n             *
  * 9|embedded ws               |embedded\tws              *
  +--+--------------------------+--------------------------+
</pre>
<p>See Text::Diff::Table for more details, including how the whitespace escaping works.</p> <h3>Text::Diff::Context</h3>
<pre>    *** A   Mon Nov 12 23:49:30 2001
    --- B   Mon Nov 12 23:49:30 2001
    ***************
    *** 2,14 ****
      2
      3
      4
    ! 5d
      6
      7
      8
      9
      10
      11
    - 11d
      12
      13
    --- 2,14 ----
      2
      3
      4
    ! 5a
      6
      7
      8
      9
    + 9a
      10
      11
      12
      13
</pre>
<p>Note: &quot;hunk_header()&quot; returns only &quot;***************\n&quot;.</p> <h3>Text::Diff::OldStyle</h3>
<pre>    5c5
    &lt; 5d
    ---
    &gt; 5a
    9a10
    &gt; 9a
    12d12
    &lt; 11d
</pre>
<p>Note: no &quot;file_header()&quot;.</p> <h2>LIMITATIONS</h2>
<p>Must suck both input files entirely in to memory and store them with a normal amount of Perlish overhead (one array location) per record. This is implied by the implementation of Algorithm::Diff, which takes two arrays. If Algorithm::Diff ever offers an incremental mode, this can be changed (contact the maintainers of Algorithm::Diff and &quot;Text::Diff&quot; if you need this; it shouldn't be too terribly hard to tie arrays in this fashion).</p>
<p>Does not provide most of the more refined GNU &quot;diff&quot; options: recursive directory tree scanning, ignoring blank lines / whitespace, etc., etc. These can all be added as time permits and need arises, many are rather easy; patches quite welcome.</p>
<p>Uses closures internally, this may lead to leaks on Perl versions 5.6.1 and prior if used many times over a process' life time.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Diff - the underlying implementation of the diff algorithm used by &quot;Text::Diff&quot;.</p>
<p>YAML::Diff - find difference between two YAML documents.</p>
<p>HTML::Differences - find difference between two HTML documents. This uses a more sane approach than HTML::Diff.</p>
<p>XML::Diff - find difference between two XML documents.</p>
<p>Array::Diff - find the differences between two Perl arrays.</p>
<p>Hash::Diff - find the differences between two Perl hashes.</p>
<p>Data::Diff - find difference between two arbitrary data structures.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/Text-Diff&gt;</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Some parts copyright 2009 Adam Kennedy.</p>
<p>Copyright 2001 Barrie Slaymaker. All Rights Reserved.</p>
<p>You may use this under the terms of either the Artistic License or GNU Public License v 2.0 or greater.</p>
