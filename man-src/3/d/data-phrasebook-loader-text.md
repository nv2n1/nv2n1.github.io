---
title: "Data::Phrasebook::Loader::Text(3)"
name: "data-phrasebook-loader-text"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook-loader-text/"
description: "Data::Phrasebook::Loader::Text – Absract your phrases with plain text files."
---

<p>Data::Phrasebook::Loader::Text – Absract your phrases with plain text files.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Phrasebook;
    my $q = Data::Phrasebook-&gt;new(
        class  =&gt; 'Fnerk',
        loader =&gt; 'Text',
        file   =&gt; 'phrases.txt',
    );
    # use default delimiters (:variable)
    my $phrase = $q-&gt;fetch($keyword,{variable =&gt; 'substitute'});
    # use Template Toolkit style delimiters
    $q-&gt;delimiters( qr{ \[% \s* (\w+) \s* %\] }x );
    my $phrase = $q-&gt;fetch($keyword,{variable =&gt; 'substitute'});</code></pre><h2>DESCRIPTION</h2>
<p>This loader plugin implements phrasebook patterns using plain text files.</p>
<p>Phrases can be contained within one or more dictionaries, with each phrase accessible via a unique key. Phrases may contain placeholders, please see Data::Phrasebook for an explanation of how to use these. Groups of phrases are kept in a dictionary. In this implementation a single file is one complete dictionary.</p>
<p>An example plain text file:</p>

<pre>  foo=Welcome to :my world. It is a nice :place.
</pre>
<p>Within the phrase text placeholders can be used, which are then replaced with the appropriate values once the <b>get()</b> method is called. The default style of placeholders can be altered using the <b>delimiters()</b> method.</p> <h2>INHERITANCE</h2>
<p>Data::Phrasebook::Loader::Text inherits from the base class Data::Phrasebook::Loader::Base. See that module for other available methods and documentation.</p> <h2>METHODS</h2> <h3>load</h3>
<p>Given a &quot;file&quot;, load it. &quot;file&quot; must contain a valid phrase map.</p>

<pre>   my $file = 'english.txt';
   $loader-&gt;load( $file );
</pre>
<p>This method is used internally by Data::Phrasebook::Generic's &quot;data&quot; method, to initialise the data store.</p>
<p>To utilise the dictionary framework for a Plain Text phrasebook, the idea is to use a directory of files, where the directory is passed via the &quot;file&quot; argument and the dictionary, the specific name of the file, is passed via the &quot;dictionary&quot; argument.</p>

<pre>   my $file = '/tmp/phrasebooks';
   my $dictionary = 'english.txt';
   $loader-&gt;load( $file, $dictionary );
</pre> <h3>get</h3>
<p>Returns the phrase stored in the phrasebook, for a given keyword.</p>

<pre>   my $value = $loader-&gt;get( $key );
</pre> <h3>dicts</h3>
<p>Having instantiated the &quot;Data::Phrasebook&quot; object class, and using the &quot;file&quot; attribute as a directory path, the object can return a list of the current dictionaries available as:</p>

<pre>  my $pb = Data::Phrasebook-&gt;new(
    loader =&gt; 'Text',
    file   =&gt; '/tmp/phrasebooks',
  );
  my @dicts = $pb-&gt;dicts;
</pre>
<p>or</p>

<pre>  my @dicts = $pb-&gt;dicts( $path );
</pre> <h3>keywords</h3>
<p>Having instantiated the &quot;Data::Phrasebook&quot; object class, using the &quot;file&quot; and &quot;dict&quot; attributes as required, the object can return a list of the current keywords available as:</p>

<pre>  my $pb = Data::Phrasebook-&gt;new(
    loader =&gt; 'Text',
    file   =&gt; '/tmp/phrasebooks',
    dict   =&gt; 'TEST',
  );
  my @keywords = $pb-&gt;keywords;
</pre>
<p>or</p>

<pre>  my @keywords = $pb-&gt;keywords( $path, $dict );
</pre>
<p>Note that $path can either be the directory path, where $dict must be the specific file name of the dictionary, or the full path of the dictionary file.</p>
<p>In the second instance, the function will not load a dictionary, but can be used to interrogate the contents of a known dictionary.</p> <h2>SEE ALSO</h2>
<p>Data::Phrasebook.</p> <h2>SUPPORT</h2>
<p>Please see the README file.</p> <h2>AUTHOR</h2>
<pre>  Barbie, &lt;barbie@cpan.org&gt;
  for Miss Barbell Productions &lt;http://www.missbarbell.co.uk&gt;.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2004-2013 Barbie for Miss Barbell Productions.
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic License v2.
</pre>
