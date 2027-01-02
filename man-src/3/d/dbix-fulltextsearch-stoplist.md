---
title: "DBIx::FullTextSearch::StopList(3)"
name: "dbix-fulltextsearch-stoplist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-fulltextsearch-stoplist/"
description: "DBIx::FullTextSearch::StopList – Stopwords for DBIx::FullTextSearch"
---

<p>DBIx::FullTextSearch::StopList – Stopwords for DBIx::FullTextSearch</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::FullTextSearch::StopList;
  # connect to database (regular DBI)
  my $dbh = DBI-&gt;connect('dbi:mysql:database', 'user', 'passwd');
  # create a new empty stop word list
  my $sl1 = DBIx::FullTextSearch::StopList-&gt;create_empty($dbh, 'sl_web_1');
  # or create a new one with default stop words
  my $sl2 = DBIx::FullTextSearch::StopList-&gt;create_default($dbh, 'sl_web_2', 'english');
  # or open an existing one
  my $sl3 = DBIx::FullTextSearch::StopList-&gt;open($dbh, 'sl_web_3');
  # add stop words
  $sl1-&gt;add_stop_word(['a','in','on','the']);
  # remove stop words
  $sl2-&gt;remove_stop_word(['be','because','been','but','by']);
  # check if word is in stoplist
  $bool = $sl1-&gt;is_stop_word('in');
  # empty stop words
  $sl3-&gt;empty;
  # drop stop word table
  $sl2-&gt;drop;</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::FullTextSearch::StopList provides stop lists that can be used -DBIx::FullTextSearch. StopList objects can be reused accross several FullTextSearch objects.</p> <h2>METHODS</h2> <h3>CONSTRUCTERS</h3>
<dl> 
<dt>create_empty</dt> 
<dd> <pre>  my $sl = DBIx::FullTextSearch::StopList-&gt;create_empty($dbh, $sl_name);
    </pre> <p>This class method creates a new StopList object.</p> </dd> 
<dt>create_default</dt> 
<dd> <pre>  my $sl = DBIx::FullTextSearch::StopList-&gt;create_default($dbh, $sl_name, $language);
    </pre> <p>This class method creates a new StopList object, with default words loaded in for the given language. Supported languages include Czech, Danish, Dutch, English, Finnish, French, German, Italian, Portuguese, Spanish, and Swedish.</p> </dd> 
<dt>open</dt> 
<dd> <pre>  my $sl = DBIx::FullTextSearch::StopList-&gt;open($dbh, $sl_name);
    </pre> <p>Opens and returns StopList object</p> </dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt>add_stop_word</dt> 
<dd> <pre>  $sl-&gt;add_stop_word(\@stop_words);
    </pre> <p>Adds stop words to StopList object. Expects array reference as argument.</p> </dd> 
<dt>remove_stop_word</dt> 
<dd> <pre>  $sl-&gt;remove_stop_word(\@stop_words);
    </pre> <p>Remove stop words from StopList object.</p> </dd> 
<dt>is_stop_word</dt> 
<dd> <pre>  $bool = $sl-&gt;is_stop_word($stop_word);
    </pre> <p>Returns true iff stop_word is StopList object</p> </dd> 
<dt>empty</dt> 
<dd> <pre>  $sl-&gt;empty;
    </pre> <p>Removes all stop words in StopList object.</p> </dd> 
<dt>drop</dt> 
<dd> <pre>  $sl-&gt;drop;
    </pre> <p>Removes table associated with the StopList object.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>T.J. Mather, tjmather@tjmather.com, http://www.tjmather.com/</p> <h2>COPYRIGHT</h2>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DBIx::FullTextSearch</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 203:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 205:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 225:</dt> 
<dd>You forgot a '=back' before '=head2'</dd> 
<dt>Around line 227:</dt> 
<dd>'=item' outside of any '=over'</dd>
</dl>
