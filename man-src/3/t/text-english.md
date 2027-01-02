---
title: "Text::English(3)"
name: "text-english"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-english/"
description: "Text::English – Porter's stemming algorithm"
---

<p>Text::English – Porter's stemming algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::English;
    @stems = Text::English::stem( @words );</code></pre><h2>DESCRIPTION</h2>
<p>This routine applies the Porter Stemming Algorithm to its parameters, returning the stemmed words. It is derived from the C program &quot;stemmer.c&quot; as found in freewais and elsewhere, which contains these notes:</p>

<pre>   Purpose:    Implementation of the Porter stemming algorithm documented 
               in: Porter, M.F., &quot;An Algorithm For Suffix Stripping,&quot; 
               Program 14 (3), July 1980, pp. 130-137.
   Provenance: Written by B. Frakes and C. Cox, 1986.
</pre>
<p>I have re-interpreted areas that use Frakes and Cox's &quot;WordSize&quot; function. My version may misbehave on short words starting with &quot;y&quot;, but I can't think of any examples.</p>
<p>The step numbers correspond to Frakes and Cox, and are probably in Porter's article (which I've not seen). Porter's algorithm still has rough spots (e.g current/currency, -ings words), which I've not attempted to cure, although I have added support for the British -ise suffix.</p> <h2>NOTES</h2>
<p>This is version 0.1. I would welcome feedback, especially improvements to the punctuation-stripping step.</p> <h2>AUTHOR</h2>
<p>Ian Phillipps &lt;ian@unipalm.pipex.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright Public IP Exchange Ltd (PIPEX). Available for use under the same terms as perl.</p>
