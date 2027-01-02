---
title: "Text::Context::EitherSide(3)"
name: "text-context-eitherside"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-context-eitherside/"
description: "Text::Context::EitherSide – Get n words either side of search keywords"
---

<p>Text::Context::EitherSide – Get n words either side of search keywords</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Context::EitherSide;
  my $text = "The quick brown fox jumped over the lazy dog";
  my $context = Text::Context::EitherSide-&gt;new($text);
  $context-&gt;as_string("fox") # "... quick brown fox jumped over ..."
  $context-&gt;as_string("fox", "jumped") 
    # "... quick brown fox jumped over the ..."
  
  my $context = Text::Context::EitherSide-&gt;new($text, context =&gt; 1);
    # 1 word on either side
  
  $context-&gt;as_string("fox", "jumped", "dog");
    # "... brown fox jumped over ... lazy dog",</code></pre><p>Or, if you don't believe in all this OO rubbish:</p><pre><code>  use Text::Context::EitherSide qw(get_context);
  get_context(1, $text, "fox", "jumped", "dog") 
        # "... brown fox jumped over ... lazy dog"</code></pre><h2>DESCRIPTION</h2>
<p>Suppose you have a large piece of text - typically, say, a web page or a mail message. And now suppose you've done some kind of full-text search on that text for a bunch of keywords, and you want to display the context in which you found the keywords inside the body of the text.</p>
<p>A simple-minded way to do that would be just to get the two words either side of each keyword. But hey, don't be too simple minded, because you've got to make sure that the list doesn't overlap. If you have</p>

<pre>    the quick brown fox jumped over the lazy dog
</pre>
<p>and you extract two words either side of &quot;fox&quot;, &quot;jumped&quot; and &quot;dog&quot;, you really don't want to end up with</p>

<pre>    quick brown fox jumped over brown fox jumped over the the lazy dog
</pre>
<p>so you need a small amount of smarts. This module has a small amount of smarts.</p> <h2>EXPORTABLE</h2> <h3>get_context</h3>
<p>This is primarily an object-oriented module. If you don't care about that, just import the &quot;get_context&quot; subroutine, and call it like so:</p>

<pre>    get_context($num_of_words, $text, @words_to_find)
</pre>
<p>and you'll get back a string with ellipses as in the synopsis. That's all that most people need to know. But if you want to do clever stuff...</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $c = Text::Context::EitherSite-&gt;new($text [, context=&gt; $n]);
</pre>
<p>Create a new object storing some text to be searched, plus optionally some information about how many words on either side you want. (If you don't like the default of 2.)</p> <h3>context</h3>
<pre>    $c-&gt;context(5);
</pre>
<p>Allows you to get and set the number of the words on either side.</p> <h3>as_sparse_list</h3>
<pre>    $c-&gt;as_sparse_list(@keywords)
</pre>
<p>Returns the keywords, plus <i>n</i> words on either side, as a sparse list; the original text is split into an array of words, and non-contextual elements are replaced with &quot;undef&quot;s. (That's not actually how it works, but conceptually, it's the same.)</p> <h3>as_list</h3>
<pre>    $c-&gt;as_list(@keywords)
</pre>
<p>The same as &quot;as_sparse_list&quot;, but single or multiple &quot;undef&quot;s are collapsed into a single ellipsis:</p>

<pre>    (undef, &quot;foo&quot;, undef, undef, undef, &quot;bar&quot;)
</pre>
<p>becomes</p>

<pre>    (&quot;...&quot;, &quot;foo&quot;, &quot;...&quot;, &quot;bar&quot;)
</pre> <h3>as_string</h3>
<pre>    $c-&gt;as_string(@keywords)
</pre>
<p>Takes the &quot;as_list&quot; output above and joins them all together into a string. This is what most people want from &quot;Text::Context::EitherSide&quot;.</p> <h3>EXPORT</h3>
<p>&quot;get_context&quot; is available as a shortcut for</p>

<pre>   Text::Context::EitherSide-&gt;new($text, context =&gt; $n)-&gt;as_string(@words);
</pre>
<p>but needs to be explicitly imported. Nothing is exported by default.</p> <h2>SEE ALSO</h2>
<p>Text::Context is an even smarter way of extracting a contextual string.</p> <h2>AUTHOR</h2>
<p>Current maintainer: Tony Bowden</p>
<p>Original author: Simon Cozens</p> <h2>BUGS and QUERIES</h2>
<p>Please direct all correspondence regarding this module to: <br/> bug-Text-Context-EitherSide@rt.cpan.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002-2005 by Kasei Limited, http://www.kasei.com/</p>
<p>You may use and redistribute this module under the terms of the Artistic License 2.0.</p>
<p>http://www.perlfoundation.org/artistic_license_2_0</p>
