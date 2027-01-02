---
title: "SDL::Platform(3)"
name: "sdl-platform"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-platform/"
description: "SDL-Platform – Platform Specific Information about SDL Perl"
---

<p>SDL-Platform – Platform Specific Information about SDL Perl</p> <h2>CATEGORY</h2>
<p>Documentation</p> <h2>DESCRIPTION</h2>
<p>This document describes OS specific information regarding the installation and use of SDL.</p> <h3>General (all OS)</h3>
<p>You need to install Alien::SDL to acquire all prerequisites of SDL.</p>
<p>On Windows, Alien::SDL will get you zip-files containing prebuilt libs.</p>
<p>On Unixes you can choose between compiling libs or use libs provided by the dist. The different options on Unixes are available when requirements are met. Like having specific libs installed.</p>
<p>There is some additional documentation in the Github-Wiki &lt;https://github.com/PerlGameDev/SDL/wiki/Testing&gt;. You definitively want to look there, if you want to know how to install SDL from the latest sources (e.g. in an unfinished, unreleased state).</p> <h2>Windows</h2> <h3>Installation</h3>
<p>We recommend Strawberry Perl. You can get it here &lt;http://strawberryperl.com/&gt;.</p>
<p>Once you installed Strawberry Perl, you can access the cpan shell via the start menu.</p>
<p>Open up the cpan shell and type &quot;install Alien::SDL SDL&quot;. Please follow the dialog and answer the questions to the best of your knowledge.</p> <h2>Mac OS X</h2> <h3>Installation</h3>
<p>You will need a newer version of Perl that you can install with App::perlbrew.</p>
<p>Once you have a newer Perl installed please use &quot;cpan&quot; to install Alien::SDL (and of course SDL).</p> <h3>Using SDL on Mac OS X</h3>
<p>You can't use the &quot;perl&quot; executable to run SDL scripts on Mac OS X, you need to use &quot;SDLPerl&quot;. When you install SDL, a program named &quot;SDLPerl&quot; is installed. It should be in your path.</p>
<p>Using Mac OS X, your SDL Perl script have to look like this:</p>

<pre>  #!SDLPerl
  
  use strict;
  use warnings;
  use SDL;
  # your code here ...
</pre>
<p>Using the wrong Perl executable, you might encounter a lot of error messages resulting in &quot;terminate called after throwing an instance of 'NSException'&quot;. cf. the corresponding github issue &lt;https://github.com/PerlGameDev/SDL/issues/208&gt;.</p> <h2>SEE ALSO</h2>
<ul> <li>Alien::SDL</li> <li>SDL</li>
</ul> <h2>AUTHORS</h2>
<p>See list of module authors in SDL.</p>
<p>If you would like to contribute to SDL Perl, please post a message on the mailing list:</p>
<p>sdl-devel@perl.org</p>
<p>And request access to the github repository. Or drop us a line on #sdl over at irc.perl.org</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2002-2010 SDL Authors as listed above, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
