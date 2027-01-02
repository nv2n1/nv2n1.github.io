---
title: "MooseX::Log::Log4perl(3)"
name: "moosex-log-log4perl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-log-log4perl/"
description: "MooseX::Log::Log4perl – A Logging Role for Moose based on Log::Log4perl"
---

<p>MooseX::Log::Log4perl – A Logging Role for Moose based on Log::Log4perl</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use Moose;
    with 'MooseX::Log::Log4perl';
    sub something {
        my ($self) = @_;
        $self-&gt;log-&gt;debug("started bar");    ### logs with default class catergory "MyApp"
        ...
        $self-&gt;log('special')-&gt;info('bar');  ### logs with category "special"
        ...
        $self-&gt;log('.special')-&gt;info('bar'); ### logs with category "MyApp.special"
        $self-&gt;log('::special')-&gt;info('bar');### logs with category "MyApp.special"
    }</code></pre><h2>DESCRIPTION</h2>
<p>A logging role building a very lightweight wrapper to Log::Log4perl for use with your Moose or Moo classes. The initialization of the Log4perl instance must be performed prior to logging the first log message. Otherwise the default initialization will happen, probably not doing the things you expect.</p>
<p>For compatibility the &quot;logger&quot; attribute can be accessed to use a common interface for application logging.</p>
<p>Using the logger within a class is as simple as consuming a role:</p>

<pre>    package MyClass;
    use Moose;
    with 'MooseX::Log::Log4perl';
    sub dummy {
        my $self = shift;
        $self-&gt;log-&gt;info(&quot;Dummy log entry&quot;);
    }
</pre>
<p>The logger needs to be setup before using the logger, which could happen in the main application:</p>

<pre>    package main;
    use Log::Log4perl qw(:easy);
    use MyClass;
    BEGIN { Log::Log4perl-&gt;easy_init() };
    my $myclass = MyClass-&gt;new();
    $myclass-&gt;log-&gt;info(&quot;In my class&quot;); # Access the log of the object
    $myclass-&gt;dummy;                    # Will log &quot;Dummy log entry&quot;
</pre> <h2>EVEN SIMPLER USE</h2>
<p>For simple logging needs use MooseX::Log::Log4perl::Easy to directly add log_&lt;level&gt; methods to your class instance.</p>

<pre>    $self-&gt;log_info(&quot;Dummy&quot;);
</pre> <h2>USING WITH MOO INSTEAD OF MOOSE</h2>
<p>As this module is using Moo, you can use it with Moo instead of Moose too.</p>
<p>This will allow you to simply use it as documented above in a Moo based application, like shown in the example below:</p>
<p>This is your class consuming the MooseX::Log::Log4perl role.</p>

<pre>    package MyCat;
    use Moo;
    with 'MooseX::Log::Log4perl';
    sub catch_it {
        my $self = shift;
        $self-&gt;log-&gt;debug(&quot;Say Miau&quot;);
    }
</pre>
<p>Which can be simply used in your main application then.</p>

<pre>    package main;
    use MyCat;
    use Log::Log4perl qw(:easy);
    BEGIN { Log::Log4perl-&gt;easy_init() };
    my $log = Log::Log4perl-&gt;get_logger();
    $log-&gt;info(&quot;Application startup...&quot;);
    MyCat-&gt;new()-&gt;catch_it();   ### Will log &quot;Dummy dodo&quot;
</pre> <h2>ACCESSORS</h2> <h3>logger</h3>
<p>The &quot;logger&quot; attribute holds the Log::Log4perl object that implements all logging methods for the defined log levels, such as &quot;debug&quot; or &quot;error&quot;. As this method is defined also in other logging roles/systems like MooseX::Log::LogDispatch this can be thought of as a common logging interface.</p>

<pre>  package MyApp::View::JSON;
  extends 'MyApp::View';
  with 'MooseX:Log::Log4perl';
  sub bar {
    $self-&gt;logger-&gt;info(&quot;Everything fine so far&quot;);    # logs a info message
    $self-&gt;logger-&gt;debug(&quot;Something is fishy here&quot;);  # logs a debug message
  }
</pre> <h3>log([$category])</h3>
<p>Basically the same as logger, but also allowing to change the log category for this log message. If the category starts with a &quot;+&quot;, we pre-pend the current class (what would have been the category if you didn't specify one).</p>

<pre> if ($myapp-&gt;log-&gt;is_debug()) {
     $myapp-&gt;log-&gt;debug(&quot;Woot&quot;); # category is class myapp
 }
 $myapp-&gt;log(&quot;TempCat&quot;)-&gt;info(&quot;Foobar&quot;); # category TempCat
 $myapp-&gt;log-&gt;info(&quot;Grumble&quot;); # category class again myapp
 $myapp-&gt;log(&quot;.TempCat&quot;)-&gt;info(&quot;Foobar&quot;); # category myapp.TempCat
 $myapp-&gt;log(&quot;::TempCat&quot;)-&gt;info(&quot;Foobar&quot;); # category myapp.TempCat
</pre> <h2>SEE ALSO</h2>
<p>Log::Log4perl, Moose, Moo, MooX::Log::Any, MooX::Role::Logger</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any issues at &lt;https://github.com/lammel/moosex-log-log4perl&gt;</p>
<p>Or come bother us in &quot;#moose&quot; on &quot;irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>Roland Lammel &lt;lammel@cpan.org&gt;</p>
<p>Inspired by the work by Chris Prather &lt;perigrin@cpan.org&gt; and Ash Berlin &lt;ash@cpan.org&gt; on MooseX::LogDispatch</p> <h2>CONTRIBUTORS</h2>
<p>In alphabetical order:</p>
<ul> <li>abraxxa for Any::Moose deprectation</li> <li>Michael Schilli &lt;m@perlmeister.com&gt; for Log::Log4perl and interface suggestions</li> <li>omega for catgory prefix support</li> <li>Tim Bunce &lt;TIMB@cpan.org&gt; for corrections in the MooseX::Log::Log4perl::Easy module.</li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2008-2016, Roland Lammel &lt;lammel@cpan.org&gt;, &lt;http://www.quikit.at&gt;</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
