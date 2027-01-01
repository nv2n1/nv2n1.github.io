---
title: "BibTeX::Parser(3)"
name: "bibtex-parser"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bibtex-parser/"
description: "BibTeX::Parser – A pure perl BibTeX parser"
---

<p>BibTeX::Parser – A pure perl BibTeX parser</p> <h2>SYNOPSIS</h2>
<p>Parses BibTeX files.</p><pre><code>    use BibTeX::Parser;
        use IO::File;
    my $fh = IO::File-&gt;new("filename");
    # Create parser object ...
    my $parser = BibTeX::Parser-&gt;new($fh, $opts);
    
    # ... and either iterate over entries
    while (my $entry = $parser-&gt;next ) {
            if ($entry-&gt;parse_ok) {
                    my $type    = $entry-&gt;type;
                    my $title   = $entry-&gt;field("title");
                    my @authors = $entry-&gt;author;
                    # or:
                    my @editors = $entry-&gt;editor;
                    
                    foreach my $author (@authors) {
                            print $author-&gt;first . " "
                                . $author-&gt;von . " "
                                . $author-&gt;last . ", "
                                . $author-&gt;jr;
                    }
            } else {
                    warn "Error parsing file: " . $entry-&gt;error;
            }
    }
   # ... or read all entries at once
   $parser-&gt;read();
   my $num_entries = $parser-&gt;n();
   my $entrykeys = $parser-&gt;entrykeys();
   foreach my $key (@{$entrykeys}) {
      my $entry = $parser-&gt;entry($key);
      ...
   }
   if ($parser-&gt;has{'thekey') {
     $theentry = $parser-&gt;entry('thekey');
   }</code></pre><h2>DESCRIPTION</h2>
<pre>  There are two interfaces for BiBTeX::Parser: the serial one and
  the caching one.  The serial interface can be used for very large
  files.  It reads entries one by one, and outputs them using $parser-&gt;next()
  function.  In other cases you might be better off with the caching
  interface.  It reads all the entries at once, and can output the
  list of keys or the entry with the given key.
</pre> <h2>FUNCTIONS</h2> <h3>new</h3>
<p>Creates new parser object.</p>
<p>Parameters:</p>

<pre>        * fh: A filehandle
        * opts: a refernce to the hash of options.  Among other
          options is 'errorlevel', used in the caching interface when
          processing a non-parseable entry.  Can be 'warn' (the
          default), 'erorr', or 'ignore'.  Note that in serial
          interface the error processing is the responsibility of the
          user.
</pre> <h3>next</h3>
<p>Returns the next parsed entry or undef. Cannot be combined with the read interface described below.</p> <h3>read</h3>
<p>Read all the entries from the filehandle in the internal cache.</p> <h3>n</h3>
<p>Returns the number of entries after read function has been called</p> <h3>entrykeys</h3>
<p>Returns the array of keys after read function has been called</p> <h3>entry</h3>
<p>Returns an entry with the given key after read function has been called</p>
<p>Parameters:</p>

<pre>    * key: the key
</pre> <h3>has</h3>
<p>Returns true if the cached file has the given entry</p>
<p>Parameters:</p>

<pre>    * key: the key
</pre> <h2>NOTES</h2>
<p>The fields &quot;author&quot; and &quot;editor&quot; are canonicalized, see BibTeX::Parser::Author.</p> <h2>SEE ALSO</h2>
<ul> <li>BibTeX::Parser::Entry</li> <li>BibTeX::Parser::Author</li>
</ul> <h2>VERSION</h2>
<p>version 1.95</p> <h2>AUTHOR</h2>
<p>Gerhard Gossen &lt;gerhard.gossen@googlemail.com&gt; and Boris Veytsman &lt;boris@varphi.com&gt; and Karl Berry &lt;karl@freefriends.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013-2026 Gerhard Gossen, Boris Veytsman, Karl Berry</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
