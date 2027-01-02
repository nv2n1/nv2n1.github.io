---
title: "App::Cmd::Plugin::Prompt(3)"
name: "app-cmd-plugin-prompt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-plugin-prompt/"
description: "App::Cmd::Plugin::Prompt – plug prompting routines into your commands"
---

<p>App::Cmd::Plugin::Prompt – plug prompting routines into your commands</p> <h2>VERSION</h2>
<p>version 1.006</p> <h2>SYNOPSIS</h2>
<p>In your app:</p><pre><code>  package MyApp;
  use App::Cmd::Setup -app =&gt; {
    plugins =&gt; [ qw(Prompt) ],
  };</code></pre><p>In your command:</p><pre><code>  package MyApp::Command::dostuff;
  use MyApp -command;
  sub run {
    my ($self, $opt, $args) = @_;
    return unless prompt_yn('really do stuff?', { default =&gt; 1 });
    ...
  }</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SUBROUTINES</h2> <h3>prompt_str</h3>
<pre>  my $input = prompt_str($prompt, \%opt)
</pre>
<p>This prompts a user for string input. It can be directed to persist until input is 'acceptable'.</p>
<p>Valid options are:</p>
<ul> <li><b>input:</b> optional coderef, which, when invoked, returns the user's response; default is to read from STDIN.</li> <li><b>output:</b> optional coderef, which, when invoked (with two arguments: the prompt and the choices/default), should prompt the user; default is to write to STDOUT.</li> <li><b>valid:</b> an optional coderef which any input is passed into and which must return true in order for the program to continue</li> <li><b>default:</b> may be any string; must pass the 'valid' coderef (if given)</li> <li><b>choices:</b> what to display after the prompt; default is either the 'default' parameter or nothing</li> <li><b>no_valid_default:</b> do not test the 'default' parameter against the 'valid' coderef</li> <li><b>invalid_default_error:</b> error message to throw when the 'default' parameter is not valid (does not pass the 'valid' coderef)</li>
</ul> <h3>prompt_yn</h3>
<pre>  my $bool = prompt_yn($prompt, \%opt);
</pre>
<p>This prompts the user for a yes or no response and won't give up until it gets one. It returns true for yes and false for no.</p>
<p>Valid options are:</p>

<pre> default: may be yes or no, indicating how to interpret an empty response;
          if empty, require an explicit answer; defaults to empty
</pre> <h3>prompt_any_key($prompt)</h3>
<pre>  my $input = prompt_any_key($prompt);
</pre>
<p>This routine prompts the user to &quot;press any key to continue.&quot; $prompt, if supplied, is the text to prompt with.</p> <h2>SEE ALSO</h2>
<p>App::Cmd</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
