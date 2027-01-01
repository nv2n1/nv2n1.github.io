---
title: "Log::Log4perl::Appender::TestBuffer(3)"
name: "log-log4perl-appender-testbuffer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-testbuffer/"
description: "Log::Log4perl::Appender::TestBuffer – Appender class for testing"
---

<p>Log::Log4perl::Appender::TestBuffer – Appender class for testing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Log4perl::Appender::TestBuffer;
  my $appender = Log::Log4perl::Appender::TestBuffer-&gt;new( 
      name      =&gt; 'mybuffer',
  );
      # Append to the buffer
  $appender-&gt;log( 
      level =  &gt; 'alert', 
      message =&gt; "I'm searching the city for sci-fi wasabi\n" 
  );
      # Retrieve the result
  my $result = $appender-&gt;buffer();
      # Clear the buffer to the empty string
  $appender-&gt;clear();</code></pre><h2>DESCRIPTION</h2>
<p>This class is used for internal testing of &quot;Log::Log4perl&quot;. It is a &quot;Log::Dispatch&quot;-style appender, which writes to a buffer in memory, from where actual results can be easily retrieved later to compare with expected results.</p>
<p>Every buffer created is stored in an internal global array, and can later be referenced by name:</p>

<pre>    my $app = Log::Log4perl::Appender::TestBuffer-&gt;by_name(&quot;mybuffer&quot;);
</pre>
<p>retrieves the appender object of a previously created buffer &quot;mybuffer&quot;. To reset this global array and have it forget all of the previously created testbuffer appenders (external references to those appenders nonwithstanding), use</p>

<pre>    Log::Log4perl::Appender::TestBuffer-&gt;reset();
</pre>  <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
