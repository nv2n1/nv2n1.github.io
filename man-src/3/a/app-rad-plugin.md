---
title: "App::Rad::Plugin(3)"
name: "app-rad-plugin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-rad-plugin/"
description: "App::Rad::Plugin – Extend the App::Rad framework!"
---

<p>App::Rad::Plugin – Extend the App::Rad framework!</p> <h2>SYNOPSIS</h2>
<p>This document is intended to help developers write their own App::Rad plugins. For specific usage on any given plugin, please refer to it's actual documentation.</p><h2>WARNING!</h2>
<p>Since the plugin API is very new, there might be some changes in the future. Please drop me an email or RT wishlist if you feel something can be done to make plugin creation even better. Thanks!</p> <h2>PLUGIN CREATION BASICS</h2>
<p>Creating App::Rad plugins is very easy.</p>

<pre>   package App::Rad::Plugin::MyPlugin;
</pre>
<p>and create your subs as if they were methods of the App::Rad's $c variable.</p>

<pre>   sub newmethod {
       my $c = shift;
       # ...
   }
</pre>
<p>If a user invokes your plugin, she can use your new methods at any point in their program:</p>

<pre>   use App::Rad  qw(MyPlugin);
   App::Rad-&gt;run();
   sub default {
       my $c = shift;
       $c-&gt;newmethod();    # this works!
   }
</pre>
<p>you can also extend App::Rad's functionality by overriding methods, such as &quot;getopt&quot; or &quot;config&quot;.</p> <h2>CREATING INTERNAL (HELPER) SUBS</h2>
<p>App::Rad will only import methods not starting with an underscore:</p>

<pre>   package App::Rad::Plugin::YetAnother;
   sub something {
       my $c = shift;
       _internal( $c-&gt;stash-&gt;{somevalue} );
   }
   sub _internal {
       my $value = shift;
       #...
   }
</pre>
<p>So you can safely create several internal subs for your plugin.</p>

<pre>   use App::Rad  qw(YetAnother);
   sub default {
       my $c = shift;
       $c-&gt;something()    # this works!
       $c-&gt;_internal()    # this won't...
   }
</pre> <h2>RESERVED SUB NAMES</h2>
<p>Currently there are no reserved names for your plugin subs. However, they might be added in the future to be called on some predefined times in the App::Rad command workflow. Let me know if you feel this would improve your plugin's usability. Thanks!</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc App::Rad::Plugin
</pre> <h2>AUTHOR</h2>
<p>Breno G. de Oliveira, &quot;&lt;garu at cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Lots of thanks to Fernando Correa (FCO) for his help with this module.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2009 Breno G. de Oliveira &quot;&lt;garu at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
