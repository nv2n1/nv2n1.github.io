---
title: "Data::Phrasebook(3)"
name: "data-phrasebook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-phrasebook/"
description: "Data::Phrasebook – Abstract your queries!"
---

<p>Data::Phrasebook – Abstract your queries!</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Phrasebook;
    my $q = Data::Phrasebook-&gt;new(
        class  =&gt; 'Plain',
        loader =&gt; 'Text',
        file   =&gt; 'phrases.txt',
    );
    # simple keyword to phrase mapping
    my $phrase = $q-&gt;fetch($keyword);
    # keyword to phrase mapping with parameters
    $q-&gt;delimiters( qr{ \[% \s* (\w+) \s* %\] }x );
    my $phrase = $q-&gt;fetch($keyword,{this =&gt; 'that'});</code></pre><h2>DESCRIPTION</h2>
<p>Data::Phrasebook is a collection of modules for accessing phrasebooks from various data sources.</p> <h2>PHRASEBOOKS</h2>
<p>To explain what phrasebooks are it is worth reading Rani Pinchuk's (author of Class::Phrasebook) article on Perl.com:</p>
<p>&lt;http://www.perl.com/pub/a/2002/10/22/phrasebook.html&gt;</p>
<p>Common uses of phrasebooks are in handling error codes, accessing databases via SQL queries and written language phrases. Examples are the mime.types file and the hosts file, both of which use a simple phrasebook design.</p>
<p>Unfortunately Class::Phrasebook is a complete work and not a true class based framework. If you can't install XML libraries, you cannot use it. This distribution is a collaboration between Iain Truskett and myself to create an extendable and class based framework for implementing phrasebooks.</p> <h2>CLASSES</h2>
<p>In creating a phrasebook object, a class type is required. This class defines the nature of the phrasebook or the behaviours associated with it. Currently there are two classes, Plain and SQL.</p>
<p>The Plain class is the default class, and allows retrieval of phrases via the <b>fetch()</b> method. The <b>fetch()</b> simply returns the phrase that maps to the given keyword.</p>
<p>The SQL class allows specific database handling. Phrases are retrieved via the <b>query()</b> method. The <b>query()</b> method internally retrieves the SQL phrase, then returns the statement handler object, which the user can then perform a prepare/execute/fetch/finish sequence on. For more details see Data::Phrasebook::SQL.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>The arguments to new depend upon the exact class you're creating.</p>
<p>The default class is &quot;Plain&quot; and only requires the Loader arguments. The &quot;SQL&quot; class requires a database handle as well as the Loader arguments.</p>
<p>The &quot;class&quot; argument defines the object class of the phrasebook and the behaviours that can be associated with it. Using &quot;Foobar&quot; as a fake class, the class module is searched for in the following order:</p>
<dl> 
<dt>1.</dt> 
<dd>If you've subclassed &quot;Data::Phrasebook&quot;, for example as &quot;Dictionary&quot;, then &quot;Dictionary::Foobar&quot; is tried.</dd> 
<dt>2.</dt> 
<dd>If that failed, &quot;Data::Phrasebook::Foobar&quot; is tried.</dd> 
<dt>3.</dt> 
<dd>If <b>that</b> failed, &quot;Foobar&quot; is tried.</dd> 
<dt>4.</dt> 
<dd>If all the above failed, we croak.</dd>
</dl>
<p>This should allow you some flexibility in what sort of classes you use while not having you type too much.</p>
<p>For other parameters, see the specific class you wish to instantiate. The class argument is removed from the arguments list and the &quot;new&quot; method of the specified class is called with the remaining arguments.</p> <h2>DELIMITERS</h2>
<p>Delimiters allow for variable substitution in the phrase. The default style is ':variable', which would be passed as:</p>

<pre>    $q-&gt;delimiters( qr{ :(\w+) }x );
</pre>
<p>As an alternative, a Template Toolkit style would be passed as:</p>

<pre>    $q-&gt;delimiters( qr{ \[% \s* (\w+) \s* %\] }x );
</pre> <h2>DICTIONARIES</h2> <h3>Simple Dictionaries</h3>
<p>Data::Phrasebook supports the use of dictionaries. See the specific Loader module to see how to implement the dictionary within your phrasebook. Using Data::Phrasebook::Loader::Ini as an example, the dictionary might be laid out as:</p>

<pre>  [Stuff]
  language=Perl
  platform=Linux
  [Nonsense]
  platform=Windows
</pre>
<p>The phrasebook object is then created and used as:</p>

<pre>  my $q = Data::Phrasebook-&gt;new(
    class  =&gt; 'Plain',
    loader =&gt; 'Ini',
    file   =&gt; 'phrases.ini',
    dict   =&gt; 'Nonsense',
  );
  my $language = $q-&gt;fetch('language'); # retrieves 'Perl'
  my $platform = $q-&gt;fetch('platform'); # retrieves 'Windows'
</pre>
<p>The former is from the default (first) dictionary, and the second is from the named dictionary ('Nonsense'). If a phrase is not found in the named dictionary an attempt is made to find it in the default dictionary. Otherwise undef will be returned.</p>
<p>Once a dictionary or file is specified, changing either requires reloading. As this is done at the loader stage, we need to let it know what it needs to reload. This can be done with the either (or both) of the following:</p>

<pre>  $q-&gt;file('phrases2.ini');
  $q-&gt;dict('Stuff');
</pre>
<p>A subsequent <b>fetch()</b> will then reload the file and dictionary, before retrieving the phrase required. However, a reload only takes place if both the file and the dictionary passed are not the ones currently loaded.</p> <h3>Multiple Dictionaries</h3>
<p>As of version 0.25, the ability to provide prescendence over multiple dictionaries for the same phrasebook. Using Data::Phrasebook::Loader::Ini again as an example, the phrasebook might be laid out as:</p>

<pre>  [AndTheOther]
  language=Perl
  platform=Linux
  network=LAN
  [That]
  platform=Solaris
  network=WLAN
  [This]
  platform=Windows
</pre>
<p>The phrasebook object is then created and used as:</p>

<pre>  my $q = Data::Phrasebook-&gt;new(
    class  =&gt; 'Plain',
    loader =&gt; 'Ini',
    file   =&gt; 'phrases.ini',
    dict   =&gt; ['This','That','AndTheOther'],
  );
  my $language = $q-&gt;fetch('language'); # retrieves 'Perl'
  my $platform = $q-&gt;fetch('platform'); # retrieves 'Windows'
  my $network  = $q-&gt;fetch('nework');   # retrieves 'WLAN'
</pre>
<p>The first dictionary, if not specified and supported by the Loader module, is still used as the default dictionary.</p>
<p>The dictionaries can be specified, or reordered, using the object method:</p>

<pre>  $q-&gt;dict('That','AndTheOther','This');
</pre>
<p>A subsequent reload will occur with the next fetch call.</p> <h2>DEDICATION</h2>
<p>Much of the code for the original class framework is from Iain's original code. My code was much simpler and was tied to using just an INI data source. Merging all the ideas and code together we came up with this distribution.</p>
<p>Unfortunately Iain died in December 2003, so he never got to see or play with the final working version. I can only thank him for his thoughts and ideas in getting this distribution into a state worthy of release.</p>

<pre>  Iain Campbell Truskett (16.07.1979 - 29.12.2003)
</pre> <h2>SEE ALSO</h2>
<p>Data::Phrasebook::Plain, Data::Phrasebook::SQL, Data::Phrasebook::SQL::Query, Data::Phrasebook::Debug, Data::Phrasebook::Generic, Data::Phrasebook::Loader, Data::Phrasebook::Loader::Text, Data::Phrasebook::Loader::Base.</p> <h2>SUPPORT</h2>
<p>Please see the README file.</p> <h2>AUTHOR</h2>
<pre>  Original author: Iain Campbell Truskett (16.07.1979 - 29.12.2003)
  Maintainer: Barbie &lt;barbie@cpan.org&gt; since January 2004.
  for Miss Barbell Productions &lt;http://www.missbarbell.co.uk&gt;.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2003 Iain Truskett.
  Copyright (C) 2004-2013 Barbie for Miss Barbell Productions.
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic License v2.
</pre>
