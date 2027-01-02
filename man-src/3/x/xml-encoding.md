---
title: "XML::Encoding(3)"
name: "xml-encoding"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-encoding/"
description: "XML::Encoding – A perl module for parsing XML encoding maps."
---

<p>XML::Encoding – A perl module for parsing XML encoding maps.</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Encoding;
    my $em_parser = new XML::Encoding(ErrorContext  =&gt; 2,
                                      ExpatRequired =&gt; 1,
                                      PushPrefixFcn =&gt; \&amp;push_prefix,
                                      PopPrefixFcn  =&gt; \&amp;pop_prefix,
                                      RangeSetFcn   =&gt; \&amp;range_set);
    my $encmap_name = $em_parser-&gt;parsefile($ARGV[0]);</code></pre><h2>DESCRIPTION</h2>
<p>This module, which is built as a subclass of XML::Parser, provides a parser for encoding map files, which are XML files. The file maps/encmap.dtd in the distribution describes the structure of these files. Calling a parse method returns the name of the encoding map (obtained from the name attribute of the root element). The contents of the map are processed through the callback functions push_prefix, pop_prefix, and range_set.</p> <h3>Methods</h3>
<p>This module provides no additional methods to those provided by XML::Parser, but it does take the following additional options.</p>
<ul> <li>ExpatRequired <p>When this has a true value, then an error occurs unless the encmap &quot;expat&quot; attribute is set to &quot;yes&quot;. Whether or not the ExpatRequired option is given, the parser enters expat mode if this attribute is set. In expat mode, the parser checks if the encoding violates expat restrictions.</p> </li> <li>PushPrefixFcn <p>The corresponding value should be a code reference to be called when a prefix element starts. The single argument to the callback is an integer which is the byte value of the prefix. An undef value should be returned if successful. If in expat mode, a defined value causes an error and is used as the message string.</p> </li> <li>PopPrefixFcn <p>The corresponding value should be a code reference to be called when a prefix element ends. No arguments are passed to this function. An undef value should be returned if successful. If in expat mode, a defined value causes an error and is used as the message string.</p> </li> <li>RangeSetFcn <p>The corresponding value should be a code reference to be called when a &quot;range&quot; or &quot;ch&quot; element is seen. The 3 arguments passed to this function are: (byte, unicode_scalar, length) The byte is the starting byte of a range or the byte being mapped by a &quot;ch&quot; element. The unicode_scalar is the Unicode value that this byte (with the current prefix) maps to. The length of the range is the last argument. This will be 1 for the &quot;ch&quot; element. An undef value should be returned if successful. If in expat mode, a defined value causes an error and is used as the message string.</p> </li>
</ul> <h2>EXPORTS</h2>
<p><i>None</i>.</p> <h2>KNOWN BUGS</h2>
<p><i>None</i>.</p> <h2>FEEDBACK</h2>
<p>Patches, bug reports, suggestions or any other feedback is welcome.</p>
<p>Patches can be sent as GitHub pull requests at &lt;https://github.com/steve-m-hay/XML-Encoding/pulls&gt;.</p>
<p>Bug reports and suggestions can be made on the CPAN Request Tracker at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=XML-Encoding&gt;.</p>
<p>Currently active requests on the CPAN Request Tracker can be viewed at &lt;https://rt.cpan.org/Public/Dist/Display.html?Status=Active;Queue=XML-Encoding&gt;.</p>
<p>Please test this distribution. See CPAN Testers Reports at &lt;https://www.cpantesters.org/&gt; for details of how to get involved.</p>
<p>Previous test results on CPAN Testers Reports can be viewed at &lt;https://www.cpantesters.org/distro/X/XML-Encoding.html&gt;.</p>
<p>Please rate this distribution on CPAN Ratings at &lt;https://cpanratings.perl.org/rate/?distribution=XML-Encoding&gt;.</p> <h2>SEE ALSO</h2>
<p>XML::Parser.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this module is available from CPAN (see &quot;CPAN&quot; in perlmodlib for details) at</p>
<p>&lt;https://metacpan.org/release/XML-Encoding&gt; or</p>
<p>&lt;https://www.cpan.org/authors/id/S/SH/SHAY/&gt; or</p>
<p>&lt;https://www.cpan.org/modules/by-module/XML/&gt;.</p>
<p>The latest source code is available from GitHub at &lt;https://github.com/steve-m-hay/XML-Encoding&gt;.</p> <h2>INSTALLATION</h2>
<p>See the <i>INSTALL</i> file.</p> <h2>AUTHOR</h2>
<p>Clark Cooper &lt;coopercc@netheaven.com &lt;mailto:coopercc@netheaven.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining XML::Encoding as of version 2.00.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998 Clark Cooper. All rights reserved.</p>
<p>Copyright (C) 2007-2010, 2014, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 2.11</p> <h2>DATE</h2>
<p>08 Dec 2020</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
