---
title: "Biber::Utils(3)"
name: "biber-utils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-utils/"
description: "Biber::Utils – Various utility subs used in Biber"
---

<p>Biber::Utils – Various utility subs used in Biber</p> <h2>EXPORT</h2>
<p>All functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>globU1</h3>
<pre>  Like glob, but takes a Unicode string as its argument.
</pre> <h3>globU</h3>
<pre>  Like glob, but: (1) Takes a Unicode string as its argument, and (2) tries
  NFC and NFD variants of the pattern, to give a useful approximation to a
  normalization insensitive glob, which works when filenames are known to
  be pure NFC or pure NFD.
  This covers among others:
</pre>
<ul> <li>Apple's HFS+ file system, where filenames are coerced to NFD, and filenames <br/> \addbibresource[glob] are NFC (which is natural for keyboard entry, with <br/> typical keyboard layouts).</li> <li>   <pre>  Similar situation on APFS where **some** (not all) programs made files with
     NFD names even when user types in NFC.
    </pre> </li> <li>   <pre>  Related issues when transfer between OSs changes NF of filenames but not
     of contents of files, e.g., .tex files.
    </pre> </li>
</ul> <h3>glob_data_file</h3>
<pre>  Expands a data file glob to a list of filenames
</pre> <h3>slurp_switchr</h3>
<pre>  Use different read encoding/slurp interfaces for Windows due to its
  horrible legacy codepage system
</pre> <h3>slurp_switchw</h3>
<pre>  Use different write encoding/slurp interfaces for Windows due to its
  horrible legacy codepage system
</pre> <h3>locate_data_file</h3>
<pre>  Searches for a data file by
  The exact path if the filename is absolute
  In the input_directory, if defined
  In the output_directory, if defined
  Relative to the current directory
  In the same directory as the control file
  Using kpsewhich, if available
</pre> <h3></h3>
<pre>  Check existence of NFC/NFD file variants and return correct one.
  Account for windows file encodings
</pre> <h3>check_empty</h3>
<pre>    Wrapper around empty check to deal with Win32 Unicode filenames
</pre> <h3>check_exists</h3>
<pre>    Wrapper around exists check to deal with Win32 Unicode filenames
</pre> <h3>biber_warn</h3>
<pre>    Wrapper around various warnings bits and pieces.
    Add warning to the list of .bbl warnings and the master list of warnings
</pre> <h3>biber_error</h3>
<pre>    Wrapper around error logging
    Forces an exit.
</pre> <h3>makenamesid</h3>
<p>Given a Biber::Names object, return an underscore normalised concatenation of all of the full name strings.</p> <h3>makenameid</h3>
<p>Given a Biber::Name object, return an underscore normalised concatenation of the full name strings.</p> <h3>latex_recode_output</h3>
<pre>  Tries to convert UTF-8 to TeX macros in passed string
</pre> <h3>strip_noinit</h3>
<pre>  Removes elements which are not to be considered during initials generation
  in names
</pre> <h3>strip_nosort</h3>
<pre>  Removes elements which are not to be used in sorting a name from a string
</pre> <h3>strip_nonamestring</h3>
<pre>  Removes elements which are not to be used in certain name-related operations like:
  * fullhash generation
  * uniquename generation
 from a name
</pre> <h3>normalise_string_label</h3>
<p>Remove some things from a string for label generation. Don't strip \p{Dash} as this is needed to process compound names or label generation.</p> <h3>normalise_string_sort</h3>
<p>Removes LaTeX macros, and all punctuation, symbols, separators as well as leading and trailing whitespace for sorting strings. Control chars don't need to be stripped as they are completely ignorable in DUCET</p> <h3>normalise_string_bblxml</h3>
<p>Some string normalisation for bblxml output</p> <h3>normalise_string</h3>
<p>Removes LaTeX macros, and all punctuation, symbols, separators and control characters, as well as leading and trailing whitespace for sorting strings. Only decodes LaTeX character macros into Unicode if output is UTF-8</p> <h3>normalise_string_common</h3>
<pre>  Common bit for normalisation
</pre> <h3>normalise_string_hash</h3>
<pre>  Normalise strings used for hashes. We collapse LaTeX macros into a vestige
  so that hashes are unique between things like:
  Smith
  {\v S}mith
  we replace macros like this to preserve their vestiges:
  \v S -&gt; v:
  \&quot; -&gt; 34:
</pre> <h3>normalise_string_underscore</h3>
<pre>  Like normalise_string, but also substitutes ~ and whitespace with underscore.
</pre> <h3>escape_label</h3>
<pre>  Escapes a few special character which might be used in labels
</pre> <h3>unescape_label</h3>
<pre>  Unscapes a few special character which might be used in label but which need
  sorting without escapes
</pre> <h3>reduce_array</h3>
<p>reduce_array(\@a, \@b) returns all elements in @a that are not in @b</p> <h3>remove_outer</h3>
<pre>    Remove surrounding curly brackets:
        '{string}' -&gt; 'string'
    but not
        '{string} {string}' -&gt; 'string} {string'
    Return (boolean if stripped, string)
</pre> <h3>has_outer</h3>
<pre>    Return (boolean if surrounded in braces
</pre> <h3>add_outer</h3>
<pre>    Add surrounding curly brackets:
        'string' -&gt; '{string}'
</pre> <h3>ucinit</h3>
<pre>    upper case of initial letters in a string
</pre> <h3>is_undef</h3>
<pre>    Checks for undefness of arbitrary things, including
    composite method chain calls which don't reliably work
    with defined() (see perldoc for defined())
    This works because we are just testing the value passed
    to this sub. So, for example, this is randomly unreliable
    even if the resulting value of the arg to defined() is &quot;undef&quot;:
    defined($thing-&gt;method($arg)-&gt;method)
    whereas:
    is_undef($thing-&gt;method($arg)-&gt;method)
    works since we only test the return value of all the methods
    with defined()
</pre> <h3>is_def</h3>
<pre>    Checks for definedness in the same way as is_undef()
</pre> <h3>is_undef_or_null</h3>
<pre>    Checks for undef or nullness (see is_undef() above)
</pre> <h3>is_def_and_notnull</h3>
<pre>    Checks for def and unnullness (see is_undef() above)
</pre> <h3>is_def_and_null</h3>
<pre>    Checks for def and nullness (see is_undef() above)
</pre> <h3>is_null</h3>
<pre>    Checks for nullness
</pre> <h3>is_notnull</h3>
<pre>    Checks for notnullness
</pre> <h3>is_notnull_scalar</h3>
<pre>    Checks for notnullness of a scalar
</pre> <h3>is_notnull_array</h3>
<pre>    Checks for notnullness of an array (passed by ref)
</pre> <h3>is_notnull_hash</h3>
<pre>    Checks for notnullness of an hash (passed by ref)
</pre> <h3>is_notnull_object</h3>
<pre>    Checks for notnullness of an object (passed by ref)
</pre> <h3>stringify_hash</h3>
<pre>    Turns a hash into a string of keys and values
</pre> <h3>normalise_utf8</h3>
<pre>  Normalise any UTF-8 encoding string immediately to exactly what we want
  We want the strict perl utf8 &quot;UTF-8&quot;
</pre> <h3>inits</h3>
<pre>   We turn the initials into an array so we can be flexible with them later
   The tie here is used only so we know what to split on. We don't want to make
   any typesetting decisions in Biber, like what to use to join initials so on
   output to the .bbl, we only use BibLaTeX macros.
</pre> <h3>join_name</h3>
<pre>  Replace all join typsetting elements in a name part (space, ties) with BibLaTeX macros
  so that typesetting decisions are made in BibLaTeX, not hard-coded in Biber
</pre> <h3>filter_entry_options</h3>
<pre>    Process any per_entry option transformations which are necessary on output
</pre> <h3>imatch</h3>
<pre>    Do an interpolating (neg)match using a match RE and a string passed in as variables
    Using /g on matches so that $1,$2 etc. can be populated from repeated matches of
    same capture group as well as different groups
</pre> <h3>ireplace</h3>
<pre>    Do a relatively safe interpolating match/replace using a match RE, replacement RE
    and string passed in as variables
</pre> <h3>validate_biber_xml</h3>
<pre>  Validate a biber/biblatex XML metadata file against an RNG XML schema
</pre> <h3>map_boolean</h3>
<pre>    Convert booleans between strings and numbers. Because standard XML &quot;boolean&quot;
    datatype considers &quot;true&quot; and &quot;1&quot; the same etc.
</pre> <h3>process_entry_options</h3>
<pre>    Set per-entry options
</pre> <h3>merge_entry_options</h3>
<pre>    Merge entry options, dealing with conflicts
</pre> <h3>expand_option_input</h3>
<pre>    Expand options such as meta-options coming from biblatex
</pre> <h3>parse_date_range</h3>
<pre>  Parse of ISO8601 date range
</pre> <h3>parse_date_unspecified</h3>
<pre>  Parse of ISO8601-2:2016 4.3 unspecified format into date range
  Returns range plus specification of granularity of unspecified
</pre> <h3>parse_date_start</h3>
<pre>  Convenience wrapper
</pre> <h3>parse_date_end</h3>
<pre>  Convenience wrapper
</pre> <h3>parse_date</h3>
<pre>  Parse of iso8601-2 dates
</pre> <h3>date_monthday</h3>
<pre>  Force month/day to ISO8601-2:2016 format with leading zero
</pre> <h3>biber_decode_utf8</h3>
<pre>    Perform NFD form conversion as well as UTF-8 conversion. Used to normalize
    bibtex input as the T::B interface doesn't allow a neat whole file slurping.
</pre> <h3>out</h3>
<pre>  Output to target. Outputs NFC UTF-8 if output is UTF-8
</pre> <h3>process_comment</h3>
<pre>  Fix up some problems with comments after being processed by btparse
</pre> <h3>locale2bcp47</h3>
<pre>  Map babel/polyglossia language options to a sensible CLDR (bcp47) locale default
  Return input string if there is no mapping
</pre> <h3>bcp472locale</h3>
<pre>  Map CLDR (bcp47) locale to a babel/polyglossia locale
  Return input string if there is no mapping
</pre> <h3>rangelen</h3>
<pre>  Calculate the length of a range field
  Range fields are an array ref of two-element array refs [range_start, range_end]
  range_end can be be empty for open-ended range or undef
  Deals with Unicode and ASCII roman numerals via the magic of Unicode NFKD form
  m-n -&gt; [m, n]
  m   -&gt; [m, undef]
  m-  -&gt; [m, '']
  -n  -&gt; ['', n]
  -   -&gt; ['', undef]
</pre> <h3>match_indices</h3>
<pre>  Return array ref of array refs of matches and start indices of matches
  for provided array of compiled regexps into string
</pre> <h3>parse_range</h3>
<pre>  Parses a range of values into a two-value array ref.
  Ranges with no starting value default to &quot;1&quot;
  Ranges can be open-ended and it's up to surrounding code to interpret this
  Ranges can be single figures which is shorthand for 1-x
</pre> <h3>strip_annotation</h3>
<pre>  Removes annotation marker from a field name
</pre> <h3>parse_range_alt</h3>
<pre>  Parses a range of values into a two-value array ref.
  Either start or end can be undef and it's up to surrounding code to interpret this
</pre> <h3>maploopreplace</h3>
<pre>  Replace loop markers with values.
</pre> <h3>get_transliterator</h3>
<pre>  Get a ref to a transliterator for the given from/to
  We are abstracting this in this way because it is not clear what the future
  of the transliteration library is. We want to be able to switch.
</pre> <h3>call_transliterator</h3>
<pre>  Run a transliterator on passed text. Hides call semantics of transliterator
  so we can switch engine in the future.
</pre> <h2>AUTHOR</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
