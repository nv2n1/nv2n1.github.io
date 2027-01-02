---
title: "Pod::Simple::Wiki::Markdown(3)"
name: "pod-simple-wiki-markdown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-wiki-markdown/"
description: "Pod::Simple::Wiki::Markdown – A class for creating Pod to Markdown wiki filters."
---

<p>Pod::Simple::Wiki::Markdown – A class for creating Pod to Markdown wiki filters.</p> <h2>SYNOPSIS</h2>
<p>This module isn't used directly. Instead it is called via "Pod::Simple::Wiki":</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Pod::Simple::Wiki;
    my $parser = Pod::Simple::Wiki-&gt;new('markdown');
    ...</code></pre><p>Convert Pod to a markdown wiki format using the installed "pod2wiki" utility:</p><pre><code>    pod2wiki --style markdown file.pod &gt; file.wiki</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Pod::Simple::Wiki::Markdown&quot; module is used for converting Pod text to Markdown text.</p>
<p>Pod (Plain Old Documentation) is a simple markup language used for writing Perl documentation.</p>
<p>This module isn't generally invoked directly. Instead it is called via &quot;Pod::Simple::Wiki&quot;. See the Pod::Simple::Wiki and pod2wiki documentation for more information.</p> <h2>METHODS</h2>
<p>Pod::Simple::Wiki::Markdown inherits all of the methods of &quot;Pod::Simple&quot; and &quot;Pod::Simple::Wiki&quot;. See Pod::Simple and Pod::Simple::Wiki for more details.</p> <h2>Markdown Specific information</h2>
<p>Some format features of Pod are not present in base Markdown (and vice-versa). In particular this module supports both code blocks and definition lists - in a somewhat inconsistent fashion. Code blocks are supported using GitHub Markdown syntax: three backticks at the start and end of the codeblock. Definition lists are (crudely) supported in the PHP Markdown Extra syntax: A colon followed by three spaces starting the line with the definition. PHP Markdown Extra works with the GitHub syntax, so this should not cause a problem. (GitHub does not support definition lists.) This module also creates nested definition lists - which may or may not be supported. (And may need extra newlines entered, which is beyond the technical limits of this module.)</p>
<p>Links are always output in the universal [link text](link source) format, even when it's redundant, or overlong. Anything POD considers a link will be treated as one, even if it's not a valid link. (In particular, automatic 'man page' links will not point to anything useful - the user will be required to turn &quot;(Pod::Simple)&quot; into something useful, likely your favorite interface for CPAN.)</p>
<p>Escapes are automatically applied to asterisks, underscores, backticks, and backslashes, and they are always required. Markdown provides escapes for other characters (in particular braces and parenthesis), but they are not required in all cases. I leave it up to the user to determine when they would be considered formatting and when they wouldn't.</p> <h2>SEE ALSO</h2>
<p>This module also installs a &quot;pod2wiki&quot; command line utility. See &quot;pod2wiki --help&quot; for details.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Daniel T. Staal for patches, documentation or bugfixes.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Please refer to the DISCLAIMER OF WARRANTY in Pod::Simple::Wiki.</p> <h2>AUTHORS</h2>
<p>John McNamara jmcnamara@cpan.org</p>
<p>Daniel T. Staal DStaal@usa.net</p> <h2>COPYRIGHT</h2>
<p>MMIII-MMXV, John McNamara, Daniel T. Staal</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
