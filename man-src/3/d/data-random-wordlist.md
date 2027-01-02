---
title: "Data::Random::WordList(3)"
name: "data-random-wordlist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-random-wordlist/"
description: "Data::Random::WordList – Perl module to get random words from a word list"
---

<p>Data::Random::WordList – Perl module to get random words from a word list</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Random::WordList;
  my $wl = new Data::Random::WordList( wordlist =&gt; '/usr/share/dict/words' );
  my @rand_words = $wl-&gt;get_words(10);
  $wl-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>Data::Random::WordList is a module that manages a file containing a list of words.</p>
<p>The module expects each line of the word list file to contain only one word. It could thus be easily used to select random lines from a file, but for coherency's sake, I'll keep referring to each line as a word.</p>
<p>The module uses a persistent filehandle so that there isn't a lot of overhead every time you want to fetch a list of random words. However, it's much more efficient to grab multiple words at a time than it is to fetch one word at a time multiple times.</p>
<p>The module also refrains from reading the whole file into memory, so it can be safer to use with larger files.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Returns a reference to a new Data::Random::WordList object. Use the &quot;wordlist&quot; param to initialize the object:</p>
<dl> 
<dt>•</dt> 
<dd>wordlist - the path to the wordlist file. If a path isn't supplied, the wordlist distributed with this module is used.</dd>
</dl> <h3>get_words([NUM])</h3>
<p>NUM contains the number of words you want from the wordlist. NUM defaults to 1 if it's not specified. <b>get_words()</b> dies if NUM is greater than the number of words in the wordlist. This function returns an array or an array reference depending on the context in which it's called.</p> <h3><b>close()</b></h3>
<p>Closes the filehandle associated with the word list. It's good practice to do this every time you're done with the word list.</p> <h2>VERSION</h2>
<p>0.12</p> <h2>AUTHOR</h2>
<p>Originally written by: Adekunle Olonoh</p>
<p>Currently maintained by: Buddy Burden (barefoot@cpan.org), starting with version 0.06</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2011 Adekunle Olonoh. Copyright (c) 2011-2015 Buddy Burden. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Data::Random</p>
