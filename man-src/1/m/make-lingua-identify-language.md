---
title: "make-lingua-identify-language(1)"
name: "make-lingua-identify-language"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make-lingua-identify-language/"
description: "make-lingua-identify-language – creates language modules for Lingua::Identify"
---

<p>make-lingua-identify-language – creates language modules for Lingua::Identify</p> <h2>SYNOPSIS</h2>
<pre><code>  make-lingua-identify-language Language-Tag Language-Name file1 [file2 ...]</code></pre><p>or</p><pre><code>  make-lingua-identify-language -d TAG1-LANGUAGE1/ [TAG2-LANGUAGE2/ ...]</code></pre><p>or</p><pre><code>  make-lingua-identify</code></pre><h2>DESCRIPTION</h2>
<p>Creates language modules to be used by Lingua::Identify.</p>
<p>After creating the modules, you still have to install them.</p>
<p>Please note that this script is still at an early stage. Please do not even look at the code...</p>
<p>Without parameters, make-lingua-identify-language assumes mode -d and goes through all the directories in the current one. This is useful to be used in a directory where you something like this:</p>

<pre>  .
  |-- en-english
  |   `-- english.txt
  |-- fr-french
  |   `-- french1.txt
  |   `-- french2.txt
  `-- pt-portuguese
      `-- portuguese.txt
</pre> <h3>OPTIONS</h3> <h3>-d</h3>
<p>Directory mode. Each parameter passed should be a directory whose name must be of the form tag-name (e.g., en-english/ ). Each of the directories passed should contain text files that can be used to train Lingua::Identify.</p> <h3>-D</h3>
<p>Debug mode. Only for development.</p> <h3>-h</h3>
<p>Display help and exit.</p> <h3>-v</h3>
<p>Show version and exit.</p> <h3>-verbose</h3>
<p>Verbose mode.</p> <h3>-locale=&quot;&lt;locale&gt;&quot;</h3>
<p>Set a specific locale. This way your text will be all lowercased before analysed.</p> <h2>META.yml</h2>
<p>&quot;META.yml&quot; files are not parsed as other files, they are ignored.</p>
<p>In directory mode (&quot;-d&quot; switch), &quot;META.yml&quot; files are checked for info on languages codes and sets.</p>
<p>Here's a simple &quot;META.yml&quot; for you to put in your directories:</p>

<pre>  two_letter_code:   pt
  three_letter_code: por
  sets:
    spoken_in_portugal
</pre>
<p>With that, the language will be identified with the two letter code &quot;pt&quot; or the three letter code &quot;por&quot;; it will also be in the set &quot;:spoken_in_portugal&quot;.</p> <h2>CONTRIBUTING WITH NEW LANGUAGES</h2>
<p>Please do not contribute with modules you made yourself. It's easier to contribute with unprocessed text, because that allows for new versions of Lingua::Identify not having to drop languages down in case I can't contact you by that time.</p>
<p>Use <i>make-lingua-identify-language</i> to create a new module for your own personal use, if you must, but try to contribute with unprocessed text rather than those modules.</p> <h2>SEE ALSO</h2>
<p><b>Lingua::Identify</b>(3), <b>langident</b>(1)</p>
<p>A linguist and/or a shrink.</p>
<p>The latest CVS version of &quot;Lingua::Identify&quot; (which includes <i>make-lingua-identify</i>) can be attained at http://natura.di.uminho.pt/natura/viewcvs.cgi/Lingua/Identify/</p>
<p>ISO 639 Language Codes, at http://www.w3.org/WAI/ER/IG/ert/iso639.htm</p> <h2>AUTHOR</h2>
<p>Jose Alves de Castro, &lt;cog@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2005 by Jose Alves de Castro</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
