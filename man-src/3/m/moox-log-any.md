---
title: "MooX::Log::Any(3)"
name: "moox-log-any"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-log-any/"
description: "MooX::Log::Any – Role to add Log::Any"
---

<p>MooX::Log::Any – Role to add Log::Any</p> <h2>VERSION</h2>
<p>version 0.004004</p> <h2>DESCRIPTION</h2>
<p>A logging role building a very lightweight wrapper to Log::Any for use with your Moo or Moose classes. Connecting a Log::Any::Adapter should be performed prior to logging the first log message, otherwise nothing will happen, just like with Log::Any</p>
<p>Using the logger within a class is as simple as consuming a role:</p>

<pre>    package MyClass;
    use Moo;
    with 'MooX::Log::Any';
    
    sub dummy {
        my $self = shift;
        $self-&gt;log-&gt;info(&quot;Dummy log entry&quot;);
    }
</pre>
<p>The logger needs to be setup before using the logger, which could happen in the main application:</p>

<pre>    package main;
    use Log::Any::Adapter;
    # Send all logs to Log::Log4perl
    Log::Any::Adapter-&gt;set('Log4perl')
    
    use MyClass;
    my $myclass = MyClass-&gt;new();
    $myclass-&gt;log-&gt;info(&quot;In my class&quot;); # Access the log of the object
    $myclass-&gt;dummy;                    # Will log &quot;Dummy log entry&quot;
</pre> <h2>SYNOPSIS;</h2>
<pre>    package MyApp;
    use Moo;
    
    with 'MooX::Log::Any';
    
    sub something {
        my ($self) = @_;
        $self-&gt;log-&gt;debug(&quot;started bar&quot;);    ### logs with default class catergory &quot;MyApp&quot;
        $self-&gt;log-&gt;error(&quot;started bar&quot;);    ### logs with default class catergory &quot;MyApp&quot;
    }
</pre> <h2>ACCESSORS</h2> <h3>log</h3>
<p>The &quot;log&quot; attribute holds the Log::Any::Adapter object that implements all logging methods for the defined log levels, such as &quot;debug&quot; or &quot;error&quot;. As this method is defined also in other logging roles/systems like MooseX::Log::LogDispatch this can be thought of as a common logging interface.</p>

<pre>  package MyApp::View::JSON;
  extends 'MyApp::View';
  with 'MooseX:Log::Log4perl';
  sub bar {
    $self-&gt;logger-&gt;info(&quot;Everything fine so far&quot;);    # logs a info message
    $self-&gt;logger-&gt;debug(&quot;Something is fishy here&quot;);  # logs a debug message
  }
</pre> <h3>logger([$category])</h3>
<p>This is an alias for log.</p> <h2>SEE ALSO</h2>
<p>Log::Any, Moose, Moo</p> <h3>Inspired by</h3>
<p>Inspired by the work by Chris Prather &quot;&lt;perigrin@cpan.org&gt;&quot; and Ash Berlin &quot;&lt;ash@cpan.org&gt;&quot; on MooseX::LogDispatch and Roland Lammel &quot;&lt;lammel@cpan.org&gt;&quot;</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests through github &lt;https://github.com/cazador481/MooX-Log-Any&gt;.</p> <h2>CONTRIBUTORS</h2>
<p>In alphabetical order:</p>
<p>Jens Rehsack &quot;rehsack@gmail.com&gt;&quot;</p> <h2>AUTHOR</h2>
<p>Edward Ash &lt;eddie+cpan@ashfamily.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Edward Ash.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
