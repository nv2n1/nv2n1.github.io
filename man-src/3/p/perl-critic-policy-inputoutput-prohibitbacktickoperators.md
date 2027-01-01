---
title: "Perl::Critic::Policy::InputOutput::ProhibitBacktickOperators(3)"
name: "perl-critic-policy-inputoutput-prohibitbacktickoperators"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibitbacktickoperators/"
description: "Perl::Critic::Policy::InputOutput::ProhibitBacktickOperators – Discourage stuff like \"@files = `ls $directory`\"."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitBacktickOperators – Discourage stuff like &quot;@files = `ls $directory`&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Backticks are super-convenient, especially for CGI programs, but I find that they make a lot of noise by filling up STDERR with messages when they fail. I think its better to use IPC::Open3 to trap all the output and let the application decide what to do with it.</p>

<pre>    use IPC::Open3 'open3';
    $SIG{CHLD} = 'IGNORE';
    @output = `some_command`;                      #not ok
    my ($writer, $reader, $err);
    open3($writer, $reader, $err, 'some_command'); #ok;
    @output = &lt;$reader&gt;;  #Output here
    @errors = &lt;$err&gt;;     #Errors here, instead of the console
</pre> <h2>CONFIGURATION</h2>
<p>Alternatively, if you do want to use backticks, you can restrict checks to void contexts by adding the following to your <i>.perlcriticrc</i> file:</p>

<pre>    [InputOutput::ProhibitBacktickOperators]
    only_in_void_context = 1
</pre>
<p>The purpose of backticks is to capture the output of an external command. Use of them in a void context is likely a bug. If the output isn't actually required, system() should be used. Otherwise assign the result to a variable.</p>

<pre>    `some_command`;                      #not ok
    $output = `some_command`;            #ok
    @output = `some_command`;            #ok
</pre> <h2>NOTES</h2>
<p>This policy also prohibits the generalized form of backticks seen as &quot;qx{}&quot;.</p>
<p>See perlipc for more discussion on using wait() instead of &quot;$SIG{CHLD} = 'IGNORE'&quot;.</p>
<p>You might consider using the capture() function from the IPC::System::Simple module for a safer way of doing what backticks do, especially on Windows. The module also has a safe wrapper around system().</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
