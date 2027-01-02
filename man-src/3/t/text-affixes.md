---
title: "Text::Affixes(3)"
name: "text-affixes"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-affixes/"
description: "Text::Affixes – Prefixes and suffixes analysis of text"
---

<p>Text::Affixes – Prefixes and suffixes analysis of text</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Affixes;
  my $text = "Hello, world. Hello, big world.";
  my $prefixes = get_prefixes($text);
  # $prefixes now holds
  # {
  #     3 =&gt; {
  #             'Hel' =&gt; 2,
  #             'wor' =&gt; 2,
  #     }
  # }
  # or
  $prefixes = get_prefixes({min =&gt; 1, max =&gt; 2},$text);
  # $prefixes now holds
  # {
  #     1 =&gt; {
  #             'H' =&gt; 2,
  #             'w' =&gt; 2,
  #             'b' =&gt; 1,
  #     },
  #     2 =&gt; {
  #             'He' =&gt; 2,
  #             'wo' =&gt; 2,
  #             'bi' =&gt; 1,
  #     }
  # }
  # the use for get_suffixes is similar</code></pre><h2>DESCRIPTION</h2>
<p>Provides methods for prefix and suffix analysis of text.</p> <h2>METHODS</h2> <h3>get_prefixes</h3>
<p>Extracts prefixes from text. You can specify the minimum and maximum number of characters of prefixes you want.</p>
<p>Returns a reference to a hash, where the specified limits are mapped in hashes; each of those hashes maps every prefix in the text into the number of times it was found.</p>
<p>By default, both minimum and maximum limits are 3. If the minimum limit is greater than the lower one, an empty hash is returned.</p>
<p>A prefix is considered to be a sequence of word characters (\w) in the beginning of a word (that is, after a word boundary) that does not reach the end of the word (&quot;regular expressionly&quot;, a prefix is the $1 of /\b(\w+)\w/).</p>

<pre>  # extracting prefixes of size 3
  $prefixes = get_prefixes( $text );
  # extracting prefixes of sizes 2 and 3
  $prefixes = get_prefixes( {min =&gt; 2}, $text );
  # extracting prefixes of sizes 3 and 4
  $prefixes = get_prefixes( {max =&gt; 4}, $text );
  # extracting prefixes of sizes 2, 3 and 4
  $prefixes = get_prefixes( {min =&gt; 2, max=&gt; 4}, $text);
</pre> <h3>get_suffixes</h3>
<p>The get_suffixes function is similar to the get_prefixes one. You should read the documentation for that one and than come back to this point.</p>
<p>A suffix is considered to be a sequence of word characters (\w) in the end of a word (that is, before a word boundary) that does not start at the beginning of the word (&quot;regular expressionly&quot; speaking, a suffix is the $1 of /\w(\w+)\b/).</p>

<pre>  # extracting suffixes of size 3
  $suffixes = get_suffixes( $text );
  # extracting suffixes of sizes 2 and 3
  $suffixes = get_suffixes( {min =&gt; 2}, $text );
  # extracting suffixes of sizes 3 and 4
  $suffixes = get_suffixes( {max =&gt; 4}, $text );
  # extracting suffixes of sizes 2, 3 and 4
  $suffixes = get_suffixes( {min =&gt; 2, max=&gt; 4}, $text);
</pre> <h2>OPTIONS</h2>
<p>Apart from deciding on a minimum and maximum size for prefixes or suffixes, you can also decide on some configuration options.</p> <h3>exclude_numbers</h3>
<p>Set to 0 if you consider numbers as part of words. Default value is 1.</p>

<pre>  # this
  get_suffixes( {min =&gt; 1, max =&gt; 1, exclude_numbers =&gt; 0}, &quot;Hello, but w8&quot; );
  # returns this:
    {
      1 =&gt; {
             'o' =&gt; 1,
             't' =&gt; 1,
             '8' =&gt; 1
           }
    }
</pre> <h3>lowercase</h3>
<p>Set to 1 to extract all prefixes in lowercase mode. Default value is 0.</p>
<p>ATTENTION: This does not mean that prefixes with uppercased characters won't be extracted. It means they will be extracted after being lowercased.</p>

<pre>  # this...
  get_prefixes( {min =&gt; 2, max =&gt; 2, lowercase =&gt; 1}, &quot;Hello, hello&quot;);
  # returns this:
    {
      2 =&gt; {
             'he' =&gt; 2
           }
    }
</pre> <h2>TO DO</h2>
<dl> 
<dt>•</dt> 
<dd>Make it more efficient (use C for that)</dd>
</dl> <h2>AUTHOR</h2>
<p>Jose Castro, &quot;&lt;cog@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2004 Jose Castro, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
