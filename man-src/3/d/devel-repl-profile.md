---
title: "Devel::REPL::Profile(3)"
name: "devel-repl-profile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-profile/"
description: "Devel::REPL::Profile – Code to execute when re.pl starts"
---

<p>Devel::REPL::Profile – Code to execute when re.pl starts</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code> package Devel::REPL::Profile::MyProject;
 use Moose;
 use namespace::autoclean;
 with 'Devel::REPL::Profile';
 sub apply_profile {
     my ($self, $repl) = @_;
     # do something here
 }
 1;</code></pre><h2>DESCRIPTION</h2>
<p>For particular projects you might well end up running the same commands each time the REPL shell starts up - loading Perl modules, setting configuration, and so on.</p>
<p>A mechanism called <i>profiles</i> exists to let you package and distribute these start-up scripts, as Perl modules.</p> <h2>USAGE</h2>
<p>Quite simply, follow the &quot;SYNOPSIS&quot; section above to create a boilerplate profile module. Within the &quot;apply_profile&quot; method, the $repl variable can be used to run any commands as the user would, within the context of their running &quot;Devel::REPL&quot; shell instance.</p>
<p>For example, to load a module, you might have something like this:</p>

<pre> sub apply_profile {
     my ($self, $repl) = @_;
     $repl-&gt;eval('use Carp');
 }
</pre>
<p>As you can see, the &quot;eval&quot; method is used to run any code. The user won't see any output from that, and the code can &quot;safely&quot; die without destroying the REPL shell. The return value of &quot;eval&quot; will be the return value of the code you gave, or else if it died then a &quot;Devel::REPL::Error&quot; object is returned.</p>
<p>If you want to load a &quot;Devel::REPL&quot; plugin, then use the following method:</p>

<pre> $repl-&gt;load_plugin('Timing');
</pre>
<p>The &quot;load_plugin&quot; and &quot;eval&quot; methods should cover most of what you would want to do before the user has access to the shell. Remember that plugin features are immediately available, so you can load for example the &quot;LexEnv&quot; plugin, and then declare &quot;my&quot; variables which the user will have access to.</p> <h3>Selecting a Profile</h3>
<p>To run the shell with a particular profile, use the following command:</p>

<pre> system$ re.pl --profile MyProject
</pre>
<p>Alternatively, you can set the environment variable &quot;DEVEL_REPL_PROFILE&quot; to MyProject.</p>
<p>When the profile name is unqualified, as in the above example, the profile is assumed to be in the &quot;Devel::REPL::Profile::&quot; namespace. Otherwise if you pass something which contains the &quot;::&quot; character sequence, it will be loaded as-is.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;)</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Matt S Trout - mst (at) shadowcatsystems.co.uk (&lt;http://www.shadowcatsystems.co.uk/&gt;).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
