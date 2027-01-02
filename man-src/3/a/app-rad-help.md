---
title: "App::Rad::Help(3)"
name: "app-rad-help"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-rad-help/"
description: "App::Rad::Help – 'help' command extension for App::Rad"
---

<p>App::Rad::Help – 'help' command extension for App::Rad</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<p>you can add inline help for your App::Rad commands via "$c-&gt;register()" or "$c-&gt;register_commands()":</p><pre><code>    use App::Rad;
    App::Rad-&gt;run();
    
    sub setup {
        my $c = shift;
        
        $c-&gt;register_commands( {
                foo =&gt; 'expand your foo!',
                bar =&gt; 'have a drink! arguments: --drink=DRINK',
            });
            
        $c-&gt;register('baz', \&amp;baz, 'do your thing');
    }</code></pre><p>you can also do it with the attribute 'Help' in your subs</p><pre><code>    sub my_command :Help(this is my command) {
        ...
    }
    
    sub another_cmd
    :Help(yet another command)
    {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal module for App::Rad and should not be used separately (unless, perhaps, you want to use one of its methods to customize your own 'help' command). Please refer to App::Rad for further documentation.</p> <h2>INTERNAL METHODS</h2> <h3>load</h3>
<p>Loads the module into App::Rad</p> <h3>help</h3>
<p>Show help text</p> <h3>register_help</h3>
<p>Associates help text with command</p> <h3>usage</h3>
<p>Prints usage string. Default is &quot;Usage: $0 command [arguments]&quot;, where $0 is your program's name.</p> <h3>helpstr</h3>
<p>Prints a help string with all available commands and their help description.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>•</dt> 
<dd>Attribute::Handlers, which is core as of Perl 5.8.</dd>
</dl> <h2>AUTHOR</h2>
<p>Breno G. de Oliveira, &quot;&lt;garu at cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The attribute handling was *much* easened because of the nice &quot;Attribute::Handlers&quot; module. So many thanks to Damian Conway, Rafael Garcia-Suarez and Steffen Mueller.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Breno G. de Oliveira &quot;&lt;garu at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
