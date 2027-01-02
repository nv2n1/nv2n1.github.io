---
title: "Lingua::StopWords(3)"
name: "lingua-stopwords"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stopwords/"
description: "Lingua::StopWords – Stop words for several languages."
---

<p>Lingua::StopWords – Stop words for several languages.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::StopWords qw( getStopWords );
    my $stopwords = getStopWords('en');
    my @words = qw( i am the walrus goo goo g'joob );
    # prints "walrus goo goo g'joob"
    print join ' ', grep { !$stopwords-&gt;{$_} } @words;</code></pre><h2>DESCRIPTION</h2>
<p>In keyword search, it is common practice to suppress a collection of &quot;stopwords&quot;: words such as &quot;the&quot;, &quot;and&quot;, &quot;maybe&quot;, etc. which exist in in a large number of documents and do not tell you anything important about any document which contains them. This module provides such &quot;stoplists&quot; in several languages.</p> <h3>Supported Languages</h3>
<pre>    |-----------------------------------------------------------|
    | Language   | ISO code | default encoding | also available |
    |-----------------------------------------------------------|
    | Danish     | da       | ISO-8859-1       | UTF-8          |
    | Dutch      | nl       | ISO-8859-1       | UTF-8          |
    | English    | en       | ISO-8859-1       | UTF-8          |
    | Finnish    | fi       | ISO-8859-1       | UTF-8          |
    | French     | fr       | ISO-8859-1       | UTF-8          |
    | German     | de       | ISO-8859-1       | UTF-8          |
    | Hungarian  | hu       | ISO-8859-2       | UTF-8          |
    | Indonesian | id       | ISO-8859-1       | UTF-8          |
    | Italian    | it       | ISO-8859-1       | UTF-8          |
    | Norwegian  | no       | ISO-8859-1       | UTF-8          |
    | Portuguese | pt       | ISO-8859-1       | UTF-8          |
    | Romanian   | ro       | ISO-8859-2       | UTF-8          |
    | Spanish    | es       | ISO-8859-1       | UTF-8          |
    | Swedish    | sv       | ISO-8859-1       | UTF-8          |
    | Russian    | ru       | KOI8-R           | UTF-8          |
    |-----------------------------------------------------------|
</pre> <h2>FUNCTIONS</h2> <h3>getStopWords</h3>
<pre>    my $stoplist      = getStopWords('en');
    my $utf8_stoplist = getStopWords('en', 'UTF-8');
</pre>
<p>Retrieve a stoplist in the form of a hashref where the keys are all stopwords and the values are all 1.</p>

<pre>    $stoplist = {
        and =&gt; 1,
        if  =&gt; 1,
        # ...
    };
</pre>
<p><b>getStopWords()</b> expects 1-2 arguments. The first, which is required, is an ISO code representing a supported language. If the ISO code cannot be found, getStopWords returns undef.</p>
<p>The second argument should be 'UTF-8' if you want the stopwords encoded in UTF-8. The UTF-8 flag will be turned on, so make sure you understand all the implications of that.</p> <h2>INSTALLATION</h2>
<p>To install this module type the following:</p>

<pre>   perl Build.PL
   ./Build
   ./Build test
   ./Build install
</pre> <h2>SEE ALSO</h2>
<p>The stoplists supplied by this module were created as part of the Snowball project (see &lt;http://snowball.tartarus.org&gt;, Lingua::Stem::Snowball).</p>
<p>Lingua::EN::StopWords provides a different stoplist for English.</p> <h2>SOURCE REPOSITORY</h2>
<p>&lt;https://github.com/wollmers/Lingua-StopWords&gt;</p> <h2>AUTHOR</h2>
<p>Maintained by Helmut Wollmersdorfer &lt;helmut@wollmersdorfer.at&gt; and Marvin Humphrey &lt;marvin at rectangular dot com&gt;. Original author Fabien Potencier, &lt;fabpot at cpan dot org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 Helmut Wollmersdorfer Copyright 2004-2008 Fabien Potencier, Marvin Humphrey</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p>
