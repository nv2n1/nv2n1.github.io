---
title: "Test::Effects::ONLY(3)"
name: "test-effects-only"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-effects-only/"
description: "Test::Effects::ONLY – Lexically set Test::Effects verbosity"
---

<p>Test::Effects::ONLY – Lexically set Test::Effects verbosity</p> <h2>VERSION</h2>
<p>This document describes Test::Effects::ONLY version 0.000001</p> <h2>SYNOPSIS</h2>
<pre><code>    {
        use Test::Effects::ONLY;
        # Test::Effects defaults to only testing specified effects in this scope
        {
            no Test::Effects::ONLY;
            # Test::Effects defaults to testing all effects in this scope
        }
        # Test::Effects still only testing specified effects here
    }
    # Test::Effects reverts to original behaviour here</code></pre><h2>DESCRIPTION</h2>
<p>Using this module changes the default behaviour of Test::Effects's &quot;effects_ok()&quot; test.</p>
<p>Normally this test tests all side-effects, even those unspecified (unless explicitly told otherwise via the use of &quot;ONLY()&quot;). If this module is used in a code block, &quot;effects_ok()&quot; defaults to only running specified tests for the remainder of that block's lexical scope.</p>
<p>Note, however, that an explicit &quot;ONLY =&gt; $boolean&quot; option in any call to &quot;&lt;effects_ok()&quot; overrides this lexical default.</p> <h2>INTERFACE</h2> <h3>&quot;use Test::Effects::ONLY;&quot;</h3>
<p>&quot;effects_ok&quot; defaults to only runnign specified test within the rest of the current lexical scope.</p> <h3>&quot;no Test::Effects::ONLY;&quot;</h3>
<p>&quot;effects_ok&quot; defaults to running all tests (including unspecified ones) within the rest of the current lexical scope.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Test::Effects::ONLY requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Requires Perl 5.14 (or better).</p>
<p>Does not require, but is meaningless without, the Test::Effects module.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-lib-test-effects@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2012, Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
