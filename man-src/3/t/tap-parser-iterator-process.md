---
title: "TAP::Parser::Iterator::Process(3)"
name: "tap-parser-iterator-process"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-iterator-process/"
description: "TAP::Parser::Iterator::Process – Iterator for process-based TAP sources"
---

<p>TAP::Parser::Iterator::Process – Iterator for process-based TAP sources</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  use TAP::Parser::Iterator::Process;
  my %args = (
   command  =&gt; ['python', 'setup.py', 'test'],
   merge    =&gt; 1,
   setup    =&gt; sub { ... },
   teardown =&gt; sub { ... },
  );
  my $it   = TAP::Parser::Iterator::Process-&gt;new(\%args);
  my $line = $it-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple iterator wrapper for executing external processes, used by TAP::Parser. Unless you're writing a plugin or subclassing, you probably won't need to use this module directly.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>
<p>Create an iterator. Expects one argument containing a hashref of the form:</p>

<pre>   command  =&gt; \@command_to_execute
   merge    =&gt; $attempt_merge_stderr_and_stdout?
   setup    =&gt; $callback_to_setup_command
   teardown =&gt; $callback_to_teardown_command
</pre>
<p>Tries to uses IPC::Open3 &amp; IO::Select to communicate with the spawned process if they are available. Falls back onto open().</p> <h3>Instance Methods</h3>
<p><i>&quot;next&quot;</i><i></i></p>
<p>Iterate through the process output, of course.</p>
<p><i>&quot;next_raw&quot;</i><i></i></p>
<p>Iterate raw input without applying any fixes for quirky input syntax.</p>
<p><i>&quot;wait&quot;</i><i></i></p>
<p>Get the wait status for this iterator's process.</p>
<p><i>&quot;exit&quot;</i><i></i></p>
<p>Get the exit status for this iterator's process.</p>
<p><i>&quot;handle_unicode&quot;</i><i></i></p>
<p>Upgrade the input stream to handle UTF8.</p>
<p><i>&quot;get_select_handles&quot;</i><i></i></p>
<p>Return a list of filehandles that may be used upstream in a <b>select()</b> call to signal that this Iterator is ready. Iterators that are not handle based should return an empty list.</p> <h2>ATTRIBUTION</h2>
<p>Originally ripped off from Test::Harness.</p> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::Iterator,</p>
