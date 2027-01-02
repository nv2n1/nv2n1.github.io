---
title: "Test::Timer::TimeoutException(3)"
name: "test-timer-timeoutexception"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-timer-timeoutexception/"
description: "Test::Timer::TimeoutException – exception class for Test::Timer"
---

<p>Test::Timer::TimeoutException – exception class for Test::Timer</p> <h2>VERSION</h2>
<p>This documentation describes 2.12 of Test::Timer::TimeoutException</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Timer::TimeoutException;
    throw Test::Timer::TimeoutException($timeout);</code></pre><h2>DESCRIPTION</h2>
<p>This is an exception class for Test::Timer. It is used in conjunction with the alarm signal and is thrown if the alarm is set of.</p> <h2>SUBROUTINES/METHODS</h2> <h3>new</h3>
<p>This is the constructor, this is called using throw, please refer to the documentation for Error, see also the SYNOPSIS.</p> <h2>DIAGNOSTICS</h2>
<p>This is an exception class, it holds not special diagnostics apart from what is described above in the general description.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>This module requires no special configuration or environment.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>•</dt> 
<dd>Error</dd>
</dl> <h2>INCOMPATIBILITIES</h2>
<p>This class holds no known incompatibilities.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>This class holds no known bugs or limitations.</p> <h2>TEST AND QUALITY</h2>
<p>This class is tested as part of Test::Timer</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Test::Timer</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Jonas B. Nielsen (jonasbn) &quot;&lt;jonasbn at cpan.org&gt;&quot;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Test::Timer and related modules are (C) by Jonas B. Nielsen, (jonasbn) 2007-2017</p>
<p>Test::Timer and related modules are released under the Artistic License 2.0</p>
<p>Used distributions are under copyright of there respective authors and designated licenses</p>
<p>Image used on website &lt;https://jonasbn.github.io/perl-test-timer/&gt; is under copyright by Veri Ivanova &lt;https://unsplash.com/@veri_ivanova?photo=p3Pj7jOYvnM&gt;</p>
