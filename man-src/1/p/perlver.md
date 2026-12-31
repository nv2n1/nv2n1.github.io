---

title: "perlver(1)"
name: "perlver"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlver/"
description: "perlver – The Perl Minimum Version Analyzer"
---

<p>perlver – The Perl Minimum Version Analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>  adam@red:~$ perlver Perl-MinimumVersion
  Found directory '.'
  Searching for Perl files... found 3 file(s)
  Scanning lib/Perl/MinimumVersion.pm... done
  Scanning t/01_compile.t... done
  Scanning t/02_main.t... done
      ---------------------------------------------------------
    | file                       | explicit | syntax | external |
    | --------------------------------------------------------- |
    | lib/Perl/MinimumVersion.pm | 5.005    | ~      | n/a      |
    | t/01_compile.t             | ~        | ~      | n/a      |
    | t/02_main.t                | ~        | ~      | n/a      |
      ---------------------------------------------------------
  Minimum version of Perl required: ...
  adam@red:~$</code></pre><h2>DESCRIPTION</h2>
<p>&quot;perlver&quot; is a console script created to provide convenient access to the functionality provided by Perl::MinimumVersion.</p>
<p>--blame option shows code which requires this version of perl</p>
<p>The synopsis above pretty much covers all you need to know at this point.</p> <h2>TO DO</h2>
<p>- Add PPI::Cache integration</p>
<p>- Add PPI::Metrics integration (once it exists)</p>
<p>- Add some sort of parseable output</p> <h2>SUPPORT</h2>
<p>All bugs should be filed via the bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Perl-MinimumVersion&gt;</p>
<p>For other issues, or commercial enhancement and support, contact the author</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>PPI, Perl::MinimumVersion</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
