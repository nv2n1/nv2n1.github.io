---
title: "Statistics::Descriptive::Smoother(3)"
name: "statistics-descriptive-smoother"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-descriptive-smoother/"
description: "Statistics::Descriptive::Smoother – Base module for smoothing statistical data"
---

<p>Statistics::Descriptive::Smoother – Base module for smoothing statistical data</p> <h2>VERSION</h2>
<p>version 3.0801</p> <h2>SYNOPSIS</h2>
<pre><code>  use Statistics::Descriptive::Smoother;
  my $smoother = Statistics::Descriptive::Smoother-&gt;instantiate({
           method   =&gt; 'exponential',
           coeff    =&gt; 0.5,
           data     =&gt; [1, 2, 3, 4, 5],
           samples  =&gt; [110, 120, 130, 140, 150],
    });
  my @smoothed_data = $smoother-&gt;get_smoothed_data();</code></pre><h2>DESCRIPTION</h2>
<p>This module provide methods to smooth the trend of a series of statistical data.</p>
<p>The methods provided are the &quot;Exponential&quot; and the &quot;Weighted Exponential&quot; (see respectively &quot;Statistics::Descriptive::Smoother::Exponential&quot; and &quot;Statistics::Descriptive::Smoother::Weightedexponential&quot; for more details).</p>
<p>This class is just a factory that will instantiate the object to perform the chosen smoothing algorithm.</p> <h2>METHODS</h2>
<dl> 
<dt>Statistics::Descriptive::Smoother-&gt;instantiate({});</dt> 
<dd>Create a new Smoother object. <p>This method require several parameters:</p> </dd>
</dl> <dl> 
<dt>method</dt> 
<dd>Method used for the smoothing. Allowed values are: &quot;exponential&quot; and &quot;weightedexponential&quot;</dd> 
<dt>coeff</dt> 
<dd>Smoothing coefficient. It needs to be in the [0;1] range, otherwise undef will be reutrned. 0 means that the series is not smoothed at all, while 1 the series is universally equal to the initial unsmoothed value.</dd> 
<dt>data</dt> 
<dd>Array ref with the data of the series. At least 2 values are needed to smooth the series, undef is returned otherwise.</dd> 
<dt>samples</dt> 
<dd>Array ref with the samples each data value has been built with. This is an optional parameter since it is not used by all the smoothing algorithm.</dd>
</dl> 
<dl> 
<dt>$smoother-&gt;<b>get_smoothing_coeff()</b>;</dt> 
<dd>Returns the smoothing coefficient.</dd> 
<dt>$smoother-&gt;set_smoothing_coeff(0.5);</dt> 
<dd>Set the smoothing coefficient value. It needs to be in the [0;1] range, otherwise undef will be reutrned.</dd>
</dl> <h2>AUTHOR</h2>
<p>Fabio Ponciroli</p> <h2>COPYRIGHT</h2>
<p>Copyright(c) 2012 by Fabio Ponciroli.</p> <h2>LICENSE</h2>
<p>This file is licensed under the MIT/X11 License: http://www.opensource.org/licenses/mit-license.php.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Statistics-Descriptive&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Statistics-Descriptive&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Statistics-Descriptive&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/S/Statistics-Descriptive&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Statistics-Descriptive&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Statistics::Descriptive&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-statistics-descriptive at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Statistics-Descriptive&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-Statistics-Descriptive&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-Statistics-Descriptive.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-Statistics-Descriptive/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1997 by Jason Kastner, Andrea Spinelli, Colin Kuskie, and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
