---
title: "PerlIO::via::QuotedPrint(3)"
name: "perlio-via-quotedprint"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-via-quotedprint/"
description: "PerlIO::via::QuotedPrint – PerlIO layer for quoted-printable strings"
---

<p>PerlIO::via::QuotedPrint – PerlIO layer for quoted-printable strings</p> <h2>SYNOPSIS</h2>
<pre><code>    use PerlIO::via::QuotedPrint;
    open(my $in, '&lt;:via(QuotedPrint)', 'file.qp') or
        die "Can't open file.qp for reading: $!\n";
    open(my $out, '&gt;:via(QuotedPrint)', 'file.qp') or
        die "Can't open file.qp for writing: $!\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a PerlIO layer that works on files encoded in the quoted-printable format. It will decode from quoted-printable while reading from a handle, and it will encode as quoted-printable while writing to a handle.</p> <h2>EXPORTS</h2>
<p><i>None</i>.</p> <h2>KNOWN BUGS</h2>
<p><i>None</i>.</p> <h2>FEEDBACK</h2>
<p>Patches, bug reports, suggestions or any other feedback is welcome.</p>
<p>Patches can be sent as GitHub pull requests at &lt;https://github.com/steve-m-hay/PerlIO-via-QuotedPrint/pulls&gt;.</p>
<p>Bug reports and suggestions can be made on the CPAN Request Tracker at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=PerlIO-via-QuotedPrint&gt;.</p>
<p>Currently active requests on the CPAN Request Tracker can be viewed at &lt;https://rt.cpan.org/Public/Dist/Display.html?Status=Active;Queue=PerlIO-via-QuotedPrint&gt;.</p>
<p>Please test this distribution. See CPAN Testers Reports at &lt;https://www.cpantesters.org/&gt; for details of how to get involved.</p>
<p>Previous test results on CPAN Testers Reports can be viewed at &lt;https://www.cpantesters.org/distro/P/PerlIO-via-QuotedPrint.html&gt;.</p>
<p>Please rate this distribution on CPAN Ratings at &lt;https://cpanratings.perl.org/rate/?distribution=PerlIO-via-QuotedPrint&gt;.</p> <h2>SEE ALSO</h2>
<p>PerlIO::via, MIME::QuotedPrint.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Based on an example in the standard library module MIME::QuotedPrint in Perl (version 5.8.0).</p> <h2>AVAILABILITY</h2>
<p>The latest version of this module is available from CPAN (see &quot;CPAN&quot; in perlmodlib for details) at</p>
<p>&lt;https://metacpan.org/release/PerlIO-via-QuotedPrint&gt; or</p>
<p>&lt;https://www.cpan.org/authors/id/S/SH/SHAY/&gt; or</p>
<p>&lt;https://www.cpan.org/modules/by-module/PerlIO/&gt;.</p>
<p>The latest source code is available from GitHub at &lt;https://github.com/steve-m-hay/PerlIO-via-QuotedPrint&gt;.</p> <h2>INSTALLATION</h2>
<p>See the <i>INSTALL</i> file.</p> <h2>AUTHOR</h2>
<p>Elizabeth Mattijsen &lt;liz@dijkmat.nl &lt;mailto:liz@dijkmat.nl&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining PerlIO::via::QuotedPrint as of version 0.08.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-2004, 2012 Elizabeth Mattijsen. All rights reserved.</p>
<p>Copyright (C) 2015, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 0.10</p> <h2>DATE</h2>
<p>22 May 2022</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
