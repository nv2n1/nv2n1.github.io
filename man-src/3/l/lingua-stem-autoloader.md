---
title: "Lingua::Stem::AutoLoader(3)"
name: "lingua-stem-autoloader"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-autoloader/"
description: "Lingua::Stem::AutoLoader – A manager for autoloading Lingua::Stem modules"
---

<p>Lingua::Stem::AutoLoader – A manager for autoloading Lingua::Stem modules</p> <h2>SYNOPSIS</h2>
<pre><code>use Lingua::Stem::AutoLoader;</code></pre><h2>DESCRIPTION</h2>
<p>Sets up the autoloader to load the modules in the Lingua::Stem system on demand.</p>

<pre> Lingua::Stem::Da - Danish
 Lingua::Stem::De - German
 Lingua::Stem::En - English
 Lingua::Stem::Fr - French 
 Lingua::Stem::Gl - Galician
 Lingua::Stem::It - Italian
 Lingua::Stem::No - Norwegian
 Lingua::Stem::Ru - Rusian 
 Lingua::Stem::Pt - Portuguese
 Lingua::Stem::Sv - Swedish
</pre> <h2>CHANGES</h2>
<pre> 2.31 2020.09.26 - Fix for Latin1/UTF8 issue in documentation
 2.30 2020.06.20 - Version renumber for module consistency
 1.03 2004.07.25 - Added 'Lingua::Stem::Ru'
 1.02 2004.04.26 - Added 'Lingua::Stem::Fr'
 1.01 2003.04.05 - Added 'Lingua::Stem::De',   'Lingua::Stem::Da',
                         'Lingua::Stem::Gl',   'Lingua::Stem::It',
                         'Lingua::Stem::No',   'Lingua::Stem::Pt',
                         'Lingua::Stem::Sv',
                   to the list of autoloaded modules.
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 1999, Jerilyn Franz &lt;cpan@jerilyn.info&gt; and FreeRun Technologies, Inc. (&lt;URL:http://www.freeruntech.com/&gt;). All Rights Reserved. This software may be copied or redistributed under the same terms as Perl itelf.</p> <h2>AUTHOR</h2>
<p>Jerilyn Franz</p> <h2>TODO</h2>
<p>Nothing.</p>
