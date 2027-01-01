---
title: "Log::Any::Adapter::Capture(3)"
name: "log-any-adapter-capture"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-capture/"
description: "Log::Any::Adapter::Capture – Adapter for capturing log messages into an arrayref"
---

<p>Log::Any::Adapter::Capture – Adapter for capturing log messages into an arrayref</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>  # temporarily redirect arrays of [ $level, $category, $message ] into an array
  Log::Any::Adapter-&gt;set( { lexically =&gt; \my $scope }, Capture =&gt; to =&gt; \my @array );
  # temporarily redirect just the text of log messages into an array
  Log::Any::Adapter-&gt;set( { lexically =&gt; \my $scope }, Capture =&gt; text =&gt; \my @array );
  # temporarily redirect the full argument list and context of each call, but only for
  # log levels 'info' and above.
  Log::Any::Adapter-&gt;set(
    { lexically =&gt; \my $scope },
    Capture =&gt;
        format =&gt; 'structured',
        to =&gt; \my @array,
        log_level =&gt; 'info'
  );</code></pre><h2>DESCRIPTION</h2>
<p>This logging adapter provides a convenient way to capture log messages into a callback or arrayref of your choice without needing to write your own adapter. It is intended for cases where you want to temporarily capture log messages, such as showing them to a user of your application rather than having them written to a log file.</p> <h2>ATTRIBUTES</h2> <h3>to</h3>
<p>Specify a coderef or arrayref where the messages will be delivered. The content pushed onto the array or passed to the coderef depends on &quot;format&quot;.</p> <h3>format</h3>
<dl> 
<dt>'messages'</dt> 
<dd> <pre>  sub ( $level, $category, $message_text ) { ... }
  push @to, [ $level, $category, $message_text ];
    </pre> <p>This is the default format. It passes/pushes 3 arguments: the name of the log level, the logging category, and the message text as a plain string.</p> </dd> 
<dt>'text'</dt> 
<dd> <pre>  sub ( $message_text ) { ... }
  push @to, $message_text;
    </pre> <p>This format is the simplest, and only passes/pushes the text of the message.</p> </dd> 
<dt>'structured'</dt> 
<dd> <pre>  sub ( $level, $category, @message_parts, \%context? ) { ... }
  push @to, [ $level, $category, @message_parts, \%context? ];
    </pre> <p>This passes/pushes the full information available about the call to the logging method. The @message_parts are the actual arguments passed to the logging method, and if the final argument is a hashref, it is the combined &quot;context&quot; from the logging proxy and any overrides passed to the logging method.</p> </dd>
</dl> <h3>log_level</h3>
<p>Like other logging adapters, this optional argument can filter out any log messages above the specified threshhold. The default is to pass through all messages regardless of level.</p> <h2>ATTRIBUTE ALIASES</h2>
<p>These are not actual attributes, just shortcuts for others:</p> <h3>text</h3>
<pre>  text =&gt; $dest
</pre>
<p>is shorthand for</p>

<pre>  format =&gt; 'text', to =&gt; $dest
</pre> <h3>structured</h3>
<pre>  structured =&gt; $dest
</pre>
<p>is shorthand for</p>

<pre>  format =&gt; 'structured', to =&gt; $dest
</pre> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
