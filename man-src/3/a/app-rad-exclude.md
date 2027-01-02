---
title: "App::Rad::Exclude(3)"
name: "app-rad-exclude"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-rad-exclude/"
description: "App::Rad::Exclude – 'exclude' command extension for App::Rad"
---

<p>App::Rad::Exclude – 'exclude' command extension for App::Rad</p> <h2>VERSION</h2>
<p>Version 0.01</p> <h2>SYNOPSIS</h2>
<p>'exclude' is an opt-in command for you App::Rad programs (myapp.pl):</p><pre><code>    use App::Rad qw(exclude);  # add the 'exclude' command
    App::Rad-&gt;run();
    
    sub mycmd {
        print "hello, world\n";
    }</code></pre><p>and now you can permanently remove a command from your application</p><pre><code>    [user@host]$ myapp.pl exclude mycmd</code></pre><p>Note that this *will* edit the program's source code and try to remove the command (subroutine) automatically, so use it with extreme caution.</p><h2>DESCRIPTION</h2>
<p>This is an internal module for App::Rad and should not be used separately. Please refer to App::Rad for further documentation.</p> <h2>INTERNAL METHODS</h2> <h3>load</h3>
<p>Loads the module into App::Rad</p> <h3>exclude</h3>
<p>Removes given command (subroutine) from your App::Rad program.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>•</dt> 
<dd>Carp, which is core in Perl 5.8.</dd>
</dl> <h2>AUTHOR</h2>
<p>Breno G. de Oliveira, &quot;&lt;garu at cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Breno G. de Oliveira &quot;&lt;garu at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
