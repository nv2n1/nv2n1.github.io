---
title: "String::ToIdentifier::EN::Unicode(3)"
name: "string-toidentifier-en-unicode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-toidentifier-en-unicode/"
description: "String::ToIdentifier::EN::Unicode – Convert Strings to Unicode English Program Identifiers"
---

<p>String::ToIdentifier::EN::Unicode – Convert Strings to Unicode English Program Identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>    use utf8;
    use String::ToIdentifier::EN::Unicode 'to_identifier';
    to_identifier 'foo亰bar∑'; # foo亰BarNDashArySummation</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass String::ToIdentifier::EN, see that module for details.</p>
<p>Unlike String::ToIdentifier::EN, this module will not convert the Unicode subset of &quot;\w&quot; into ASCII.</p> <h2>EXPORT</h2>
<p>Optionally exports the to_identifier function.</p> <h2>SEE ALSO</h2>
<p>String::ToIdentifier::EN, Text::Unidecode, Lingua::EN::Inflect::Phrase</p> <h2>AUTHOR</h2>
<p>Rafael Kitover, &quot;&lt;rkitover@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-string-toidentifier-en at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=String-ToIdentifier-EN&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>REPOSITORY</h2>
<p>&lt;http://github.com/rkitover/string-toidentifier-en&gt;</p> <h2>SUPPORT</h2>
<p>More information on this module is available at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=String-ToIdentifier-EN&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/String-ToIdentifier-EN&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/String-ToIdentifier-EN&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/module/String::ToIdentifier::EN&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/String-ToIdentifier-EN/&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2011 Rafael Kitover &lt;rkitover@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
