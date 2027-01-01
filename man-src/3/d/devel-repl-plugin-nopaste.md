---
title: "Devel::REPL::Plugin::Nopaste(3)"
name: "devel-repl-plugin-nopaste"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-nopaste/"
description: "Devel::REPL::Plugin::Nopaste – #nopaste to upload session's input and output"
---

<p>Devel::REPL::Plugin::Nopaste – #nopaste to upload session's input and output</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>COMMANDS</h2>
<p>This module provides these commands to your Devel::REPL shell:</p> <h3>#nopaste</h3>
<p>The &quot;#nopaste&quot; sends a transcript of your session to a nopaste site.</p> <h3>#pastetitle</h3>
<p>The &quot;#pastetitle&quot; command allows you to set the title of the paste on the nopaste site. For example:</p>
<p>&quot;#pastetitle example of some code&quot;</p>
<p>defaults to 'Devel::REPL session'.</p> <h2>CONFIGURATION</h2> <h3>nopaste_format</h3>
<p>The format sent to the nopaste server can be adjusted with the &quot;nopaste_format&quot; option. By default, the output of each perl statement is commented out, and the perl statements themselves are not. This can be reversed by setting the &quot;nopaste_format&quot; attribute to &quot;comment_code&quot; like this in your re.pl file:</p>
<p>&quot;$_REPL-&gt;nopaste_format( 'comment_code' );&quot;</p>
<p>The default of commenting out the output would be set like this:</p>
<p>&quot;$_REPL-&gt;nopaste_format( 'comment_output' );&quot;</p>
<p>These options can be set during a Devel::REPL session, but only affect the future parts of the session, not the past parts.</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>Andrew Moore - &quot;&lt;amoore@cpan.org&gt;&quot;</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at gmail dot com&gt;&quot;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
