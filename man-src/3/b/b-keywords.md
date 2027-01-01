---
title: "B::Keywords(3)"
name: "b-keywords"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-keywords/"
description: "B::Keywords – Lists of reserved barewords and symbol names"
---

<p>B::Keywords – Lists of reserved barewords and symbol names</p> <h2>SYNOPSIS</h2>
<pre><code>  use B::Keywords qw( @Symbols @Barewords );
  print join "\n", @Symbols,
                   @Barewords;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;B::Keywords&quot; supplies several arrays of exportable keywords: @Scalars, @Arrays, @Hashes, @Filehandles, @Symbols, @Functions, @Barewords, @BarewordsExtra, @TieIOMethods, @UNIVERSALMethods and @ExporterSymbols.</p>
<p>The @Symbols array includes the contents of each of @Scalars, @Arrays, @Hashes, @Functions and @Filehandles.</p>
<p>Similarly, @Barewords adds a few non-function keywords and operators to the @Functions array.</p>
<p>@BarewordsExtra adds a few barewords which are not in keywords.h.</p>
<p>All additions and modifications are welcome.</p>
<p>The perl parser uses a static list of keywords from <i>regen/keywords.pl</i> which constitutes the strict list of keywords @Functions and @Barewords, though some @Functions are not functions in the strict sense. Several library functions use more special symbols, handles and methods.</p> <h2>DATA</h2>
<dl> 
<dt>@Scalars</dt> 
 
<dt>@Arrays</dt> 
 
<dt>@Hashes</dt> 
 
<dt>@Filehandles</dt> 
 
<dt>@Functions</dt> 
<dd>The above are lists of variables, special file handles, and built in functions.</dd> 
<dt>@Symbols</dt> 
<dd>This is just the combination of all of the above: variables, file handles, and functions.</dd> 
<dt>@Barewords</dt> 
<dd>This is a list of other special keywords in perl including operators and all the control structures.</dd> 
<dt>@BarewordsExtra</dt> 
<dd>This is a list of barewords which are missing from keywords.h, handled extra in the tokenizer.</dd> 
<dt>@TieIOMethods</dt> 
<dd>Those are special tie or PerlIO methods called by the perl core, namely for tieing or PerlIO::via (or both of those) or threads.</dd> 
<dt>@UNIVERSALMethods</dt> 
<dd>Methods defined by the core package UNIVERSAL.</dd> 
<dt>@ExporterSymbols</dt> 
<dd>Variables or functions used by Exporter (some internal), which is almost as good as being keywords, for you mustn't use them for any other purpose in any package that isa Exporter, which is quite common.</dd>
</dl> <h2>EXPORT</h2>
<p>Anything can be exported if you desire. Use the :all tag to get everything.</p> <h2>SEE ALSO</h2>
<p><i>regen/keywords.pl</i> from the perl source, perlvar, perlfunc, perldelta.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-B-Keywords at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=B-Keywords&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc B::Keywords
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=B-Keywords&gt;</p> </li> <li>GIT repository <p>&lt;http://github.com/rurban/b-keywords/&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/B-Keywords&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/B-Keywords&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/B-Keywords&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Michael G Schwern, Reini Urban, Florian Ragwitz and Zsbán Ambrus for patches and releases.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 Joshua ben Jore, All rights reserved. Copyright 2013, 2015, 2017-2021 Reini Urban, All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<p>a) the GNU General Public License as published by the Free Software <br/> Foundation; version 2, or</p>
<p>b) the &quot;Artistic License&quot; which comes with Perl.</p> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in Github: &lt;git://github.com/rurban/b-keywords.git&gt;</p> <h2>AUTHOR</h2>
<p>Joshua ben Jore &lt;jjore@cpan.org&gt;</p> <h2>MAINTAINER</h2>
<p>Reini Urban &lt;rurban@cpan.org&gt;</p>
