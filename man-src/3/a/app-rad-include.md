---
title: "App::Rad::Include(3)"
name: "app-rad-include"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-rad-include/"
description: "App::Rad::Include – 'include' command extension for App::Rad"
---

<p>App::Rad::Include – 'include' command extension for App::Rad</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>'include' is an opt-in command for you App::Rad programs (myapp.pl):</p><pre><code>    use App::Rad qw(include);  # add the 'include' command
    App::Rad-&gt;run();
and now you can turn your one-liners (e.g:)
    [user@host]$ perl -i -pe 's/\r//' file.txt</code></pre><p>into nice scalable commands, simply replacing 'perl' for 'yourapp include &lt;NAME&gt;'</p><pre><code>    [user@host]$ myapp.pl include dos2unix -i -pe 's/\r//'</code></pre><p>and there you go, a brand new 'dos2unix' command:</p><pre><code>    [user@host]$ myapp.pl dos2unix file.txt</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal module for App::Rad and should not be used separately. Please refer to App::Rad for further documentation.</p> <h2>INTERNAL METHODS</h2> <h3>load</h3>
<p>Loads the module into App::Rad</p> <h3>include</h3>
<p>Translates perl one-liner into self-contained command (subroutine) and adds it to your App::Rad program.</p> <h2>DEPENDENCIES</h2>
<ul> <li>O, which is core in Perl 5.8.</li> <li>B::Deparse, also core in 5.8.</li> <li>Perl::Tidy (optional)</li>
</ul> <h2>AUTHOR</h2>
<p>Breno G. de Oliveira, &quot;&lt;garu at cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The one-liner conversion and beautification was *much* easened because of the nice &quot;O&quot; , &quot;B::Deparse&quot; and &quot;Perl::Tidy&quot; modules. So many thanks to Malcolm Beattie, Nicholas Clark, Stephen McCamant, Steve Hancock, and everyone that helped those projects.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Breno G. de Oliveira &quot;&lt;garu at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
