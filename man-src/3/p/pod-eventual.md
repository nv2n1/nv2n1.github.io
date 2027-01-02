---
title: "Pod::Eventual(3)"
name: "pod-eventual"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-eventual/"
description: "Pod::Eventual – read a POD document as a series of trivial events"
---

<p>Pod::Eventual – read a POD document as a series of trivial events</p> <h2>VERSION</h2>
<p>version 0.094003</p> <h2>SYNOPSIS</h2>
<pre><code>  package Your::Pod::Parser;
  use base 'Pod::Eventual';
  sub handle_event {
    my ($self, $event) = @_;
    print Dumper($event);
  }</code></pre><h2>DESCRIPTION</h2>
<p>POD is a pretty simple format to write, but it can be a big pain to deal with reading it and doing anything useful with it. Most existing POD parsers care about semantics, like whether a &quot;=item&quot; occurred after an &quot;=over&quot; but before a &quot;back&quot;, figuring out how to link a &quot;L&lt;&gt;&quot;, and other things like that.</p>
<p>Pod::Eventual is much less ambitious and much more stupid. Fortunately, stupid is often better. (That's what I keep telling myself, anyway.)</p>
<p>Pod::Eventual reads line-based input and produces events describing each POD paragraph or directive it finds. Once complete events are immediately passed to the &quot;handle_event&quot; method. This method should be implemented by Pod::Eventual subclasses. If it isn't, Pod::Eventual's own &quot;handle_event&quot; will be called, and will raise an exception.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>read_handle</h3>
<pre>  Pod::Eventual-&gt;read_handle($io_handle, \%arg);
</pre>
<p>This method iterates through the lines of a handle, producing events and calling the &quot;handle_event&quot; method.</p>
<p>The only valid argument in %arg (for now) is &quot;in_pod&quot;, which indicates whether we should assume that we are parsing pod when we start parsing the file. By default, this is false.</p>
<p>This is useful to behave differently when reading a <i>.pm</i> or <i>.pod</i> file.</p>
<p><b>Important:</b> the handle is expected to have an encoding layer so that it will return text, not bytes, on reads.</p> <h3>read_file</h3>
<p>This behaves just like &quot;read_handle&quot;, but expects a filename rather than a handle. The file will be assumed to be UTF-8 encoded.</p> <h3>read_string</h3>
<p>This behaves just like &quot;read_handle&quot;, but expects a string containing POD text rather than a handle.</p> <h3>handle_event</h3>
<p>This method is called each time Pod::Eventual finishes scanning for a new POD event. It must be implemented by a subclass or it will raise an exception.</p> <h3>handle_nonpod</h3>
<p>This method is called each time a non-POD segment is seen -- that is, lines after &quot;=cut&quot; and before another command.</p>
<p>If unimplemented by a subclass, it does nothing by default.</p> <h3>handle_blank</h3>
<p>This method is called at the end of a sequence of one or more blank lines.</p>
<p>If unimplemented by a subclass, it does nothing by default.</p> <h2>EVENTS</h2>
<p>There are four kinds of events that Pod::Eventual will produce. All are represented as hash references.</p> <h3>Command Events</h3>
<p>These events represent commands -- those things that start with an equals sign in the first column. Here are some examples of POD and the event that would be produced.</p>
<p>A simple header:</p>

<pre>  =head1 NAME
  { type =&gt; 'command', command =&gt; 'head1', content =&gt; &quot;NAME\n&quot;, start_line =&gt; 4 }
</pre>
<p>Notice that the content includes the trailing newline. That's to maintain similarity with this possibly-surprising case:</p>

<pre>  =for HTML
  We're actually still in the command event, here.
  {
    type    =&gt; 'command',
    command =&gt; 'for',
    content =&gt; &quot;HTML\nWe're actually still in the command event, here.\n&quot;,
    start_line =&gt; 8,
  }
</pre>
<p>Pod::Eventual does not care what the command is. It doesn't keep track of what it's seen or whether you've used a command that isn't defined. The only special case is &quot;=cut&quot;, which is never more than one line.</p>

<pre>  =cut
  We are no longer parsing POD when this line is read.
  {
    type    =&gt; 'command',
    command =&gt; 'cut',
    content =&gt; &quot;\n&quot;,
    start_line =&gt; 15,
  }
</pre>
<p>Waiving this special case may be an option in the future.</p> <h3>Text Events</h3>
<p>A text event is just a paragraph of text, beginning after one or more empty lines and running until the next empty line (or <i>=cut</i>). In Perl 5's standard usage of Pod, text content that begins with whitespace is a &quot;verbatim&quot; paragraph, and text content that begins with non-whitespace is an &quot;ordinary&quot; paragraph.</p>
<p>Pod::Eventual doesn't care.</p>
<p>Text events look like this:</p>

<pre>  {
    type    =&gt; 'text',
    content =&gt; &quot;a string of text ending with a\n&quot;,
    start_line =&gt;  16,
  }
</pre> <h3>Blank events</h3>
<p>These events represent blank lines (or many blank lines) within a Pod section.</p>
<p>Blank events look like this:</p>

<pre>  {
    type    =&gt; 'blank',
    content =&gt; &quot;\n\n\n\n&quot;,
    start_line =&gt; 21,
  }
</pre> <h3>Non-Pod events</h3>
<p>These events represent non-Pod segments of the input.</p>
<p>Non-Pod events look like this:</p>

<pre>  {
    type    =&gt; 'nonpod',
    content =&gt; &quot;#!/usr/bin/perl\nuse strict;\n\nuse Acme::ProgressBar\n\n&quot;,
    start_line =&gt; 1,
  }
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li> <li>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
