---
title: "Biber::Input::file::bibtex(3)"
name: "biber-input-file-bibtex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-input-file-bibtex/"
description: "Biber::Input::file::bibtex – look in a BibTeX file for an entry and create it if found"
---

<h3>init_cache</h3>
<pre>    Invalidate the T::B object cache. Used only in tests when e.g. we change the encoding
    settings and therefore must force a re-read of the data
</pre> <h3>TBSIG</h3>
<pre>     Signal handler to catch fatal Text::BibTex SEGFAULTS. It has bugs
     and we want to say at least something if it coredumps
</pre> <h3>extract_entries</h3>
<pre>   Main data extraction routine.
   Accepts a data source identifier, preprocesses the file and then
   looks for the passed keys, creating entries when it finds them and
   passes out an array of keys it didn't find.
</pre> <h3>create_entry</h3>
<pre>   Create a Biber::Entry object from a Text::BibTeX object
   Be careful in here, all T::B set methods are UTF-8/NFC boundaries
   so be careful to encode(NFC()) on calls. Windows won't handle UTF-8
   in T::B btparse gracefully and will die.
</pre> <h3>cache_data</h3>
<pre>   Caches file data into T::B objects indexed by the original
   datasource key, decoded into UTF8
</pre> <h3>preprocess_file</h3>
<pre>   Convert file to UTF-8 and potentially decode LaTeX macros to UTF-8
</pre> <h3>parse_decode</h3>
<pre>  Partially parse the .bib datasource and latex_decode the data contents.
  We do this because latex_decoding the entire buffer is difficult since
  such decoding is regexp based and since braces are used to protect data in
  .bib files, it makes it hard to do some parsing.
</pre> <h3>parsename</h3>
<pre>    Given a name string, this function returns a Biber::Entry::Name object
    with all parts of the name resolved according to the BibTeX conventions.
    parsename('John Doe', 'author', 'key')
    returns an object which internally looks a bit like this:
    { given          =&gt; {string =&gt; 'John', initial =&gt; ['J']},
      family         =&gt; {string =&gt; 'Doe', initial =&gt; ['D']},
      prefix         =&gt; {string =&gt; undef, initial =&gt; undef},
      suffix         =&gt; {string =&gt; undef, initial =&gt; undef},
      id             =&gt; 32RS0Wuj0P,
      strip          =&gt; {'given'  =&gt; 0,
                         'family' =&gt; 0,
                         'prefix' =&gt; 0,
                         'suffix' =&gt; 0}
      }
</pre> <h3>parsename_x</h3>
<pre>    Given a name string in extended format, this function returns a Biber::Entry::Name object
    with all parts of the name resolved according to the BibTeX conventions.
    parsename_x('given=John, family=Doe')
    returns an object which internally looks a bit like this:
    { given          =&gt; {string =&gt; 'John', initial =&gt; ['J']},
      family         =&gt; {string =&gt; 'Doe', initial =&gt; ['D']},
      prefix         =&gt; {string =&gt; undef, initial =&gt; undef},
      suffix         =&gt; {string =&gt; undef, initial =&gt; undef},
      id             =&gt; 32RS0Wuj0P,
      hashid         =&gt; 'someid',
      sortingnamekeytemplatename =&gt; 'template name',
    }
</pre> <h2>NAME</h2>
<p>Biber::Input::file::bibtex - look in a BibTeX file for an entry and create it if found</p> <h2>DESCRIPTION</h2>
<p>Provides the <b>extract_entries()</b> method to get entries from a BibTeX data source and instantiate Biber::Entry objects for what it finds</p> <h2>AUTHOR</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
