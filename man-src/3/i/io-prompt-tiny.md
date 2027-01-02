---
title: "IO::Prompt::Tiny(3)"
name: "io-prompt-tiny"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-prompt-tiny/"
description: "IO::Prompt::Tiny – Prompt for user input with a default option"
---

<p>IO::Prompt::Tiny – Prompt for user input with a default option</p> <h2>VERSION</h2>
<p>version 0.003</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::Prompt::Tiny qw/prompt/;
  my $answer = prompt("Yes or no? (y/n)", "n");</code></pre><h2>DESCRIPTION</h2>
<p>This is an extremely simple prompting module, based on the extremely simple prompt offered by ExtUtils::MakeMaker.In many cases, that's all you need and this module gives it to you without all the overhead of ExtUtils::MakeMaker just to prompt for input.</p>
<p>It doesn't do any validation, coloring, menus, timeouts, or any of the wild, crazy, cool stuff that other prompting modules do. It just prompts with a default. That's it!</p> <h2>USAGE</h2>
<p>The following function may be explicitly imported. No functions are imported by default.</p> <h3>prompt</h3>
<pre>    my $value = prompt($message);
    my $value = prompt($message, $default);
</pre>
<p>The <b>prompt()</b> function displays the message as a prompt for input and returns the (chomped) response from the user, or the default if the response was empty.</p>
<p>If the program is not running interactively or if the PERL_MM_USE_DEFAULT environment variable is set to true, the default will be used without prompting.</p>
<p>If no default is provided, an empty string will be used instead.</p>
<p>Unlike <b>ExtUtils::MakeMaker::prompt()</b>, this <b>prompt()</b> does not use prototypes, so this will work as expected:</p>

<pre>  my @args = ($prompt, $default);
  prompt(@args);
</pre> <h2>ENVIRONMENT</h2> <h3>PERL_MM_USE_DEFAULT</h3>
<p>If set to a true value, IO::Prompt::Tiny will always return the default without waiting for user input, just like ExtUtils::MakeMaker does.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>The guts of this module are based on ExtUtils::MakeMaker and IO::Interactive::Tiny (which is based on IO::Interactive). Thank you to the authors of those modules.</p> <h2>SEE ALSO</h2>
<ul> <li>IO::Prompt</li> <li>IO::Prompt::Simple</li> <li>Prompt::Timeout</li> <li>Term::Prompt</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/IO-Prompt-Tiny/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/IO-Prompt-Tiny&gt;</p>

<pre>  git clone https://github.com/dagolden/IO-Prompt-Tiny.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
