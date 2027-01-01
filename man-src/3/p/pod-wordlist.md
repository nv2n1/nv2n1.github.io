---
title: "Pod::Wordlist(3)"
name: "pod-wordlist"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-wordlist/"
description: "Pod::Wordlist – English words that come up in Perl documentation"
---

<p>Pod::Wordlist – English words that come up in Perl documentation</p> <h2>VERSION</h2>
<p>version 1.27</p> <h2>DESCRIPTION</h2>
<p>Pod::Wordlist is used by Pod::Spell, providing a set of words that are English jargon words that come up in Perl documentation, but which are not to be found in general English lexicons. (For example: autovivify, backreference, chroot, stringify, wantarray.)</p>
<p>You can also use this wordlist with your word processor by just pasting &quot;share/wordlist&quot;'s content into your wordprocessor, deleting the leading Perl code so that only the wordlist remains, and then spellchecking this resulting list and adding every word in it to your private lexicon.</p> <h2>METHODS</h2> <h3>learn_stopwords</h3>
<pre>    $wordlist-&gt;learn_stopwords( $text );
</pre>
<p>Modifies the stopword list based on a text block. See the rules for adding stopwords for details.</p> <h3>is_stopword</h3>
<pre>    if ( $wordlist-&gt;is_stopword( $word ) ) { ... }
</pre>
<p>Returns true if the word is found in the stopword list.</p> <h3>strip_stopwords</h3>
<pre>    my $out = $wordlist-&gt;strip_stopwords( $text );
</pre>
<p>Returns a string with space separated words from the original text with stopwords removed.</p> <h2>ATTRIBUTES</h2> <h3>wordlist</h3>
<pre>    ref $self-&gt;wordlist eq 'HASH'; # true
</pre>
<p>This is the instance of the wordlist</p> <h3>no_wide_chars</h3>
<p>If true, words with characters outside the Latin-1 range 0x00 to 0xFF will be stripped like stopwords.</p> <h2>WORDLIST</h2>
<p>Note that the scope of this file is only English, specifically American English. (But you may find in useful to incorporate into your own lexicons, even if they are for other dialects/languages.)</p>
<p>remove any q{'s} before adding to the list.</p>
<p>The list should be sorted and uniqued. The following will work (with GNU Coreutils ).</p>

<pre>    sort share/wordlist -u &gt; /tmp/sorted &amp;&amp; mv /tmp/sorted share/wordlist
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Pod-Spell&gt; or by email to bug-Pod-Spell@rt.cpan.org &lt;mailto:bug-Pod-Spell@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>Sean M. Burke &lt;sburke@cpan.org&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Olivier Mengué.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
