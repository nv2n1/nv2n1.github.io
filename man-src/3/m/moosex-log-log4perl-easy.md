---
title: "MooseX::Log::Log4perl::Easy(3)"
name: "moosex-log-log4perl-easy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-log-log4perl-easy/"
description: "MooseX::Log::Log4perl::Easy – A role for easy usage of logging in your Moose based modules based on MooseX::Log::Log4perl"
---

<p>MooseX::Log::Log4perl::Easy – A role for easy usage of logging in your Moose based modules based on MooseX::Log::Log4perl</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp;
 use Moose;
 use Log::Log4perl qw(:easy);
 with 'MooseX::Log::Log4perl::Easy';
 BEGIN {
         Log::Log4perl-&gt;easy_init();
 }
 sub foo {
   my ($self) = @_;
   $self-&gt;log_debug("started bar");            ### logs with default class catergory "MyApp"
   $self-&gt;log_info('bar');                     ### logs an info message
   $self-&gt;log('AlsoPossible')-&gt;fatal("croak"); ### log
 }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Easy&quot; logging role based on the MooseX::Log::Log4perl logging role for Moose directly adds the log methods for all available levels to your class instance. Hence it is possible to use</p>

<pre>  $self-&gt;log_info(&quot;blabla&quot;);
</pre>
<p>without having to access a separate log attribute as in MooseX::Log::Log4perl;</p>
<p>In case your app grows and you need more of the super-cow powers of Log4perl or simply don't want the additional methods to clutter up your class you can simply replace all code &quot;$self-&gt;log_LEVEL&quot; with &quot;$self-&gt;log-&gt;LEVEL&quot;.</p>
<p>You can use the following regex substitution to accomplish that:</p>

<pre>  s/log(_(trace|debug|info|warn|error|fatal))/log-&gt;$2/g
</pre> <h2>ACCESSORS</h2> <h3>logger</h3>
<p>See MooseX::Log::Log4perl</p> <h3>log</h3>
<p>See MooseX::Log::Log4perl</p> <h3>log_fatal ($msg)</h3>
<p>Logs a fatal message $msg using the logger attribute. Same as calling</p>

<pre>  $self-&gt;logger-&gt;fatal($msg)
</pre> <h3>log_error ($msg)</h3>
<p>Logs an error message using the logger attribute. Same as calling</p>

<pre>  $self-&gt;logger-&gt;error($msg)
</pre> <h3>log_warn ($msg)</h3>
<p>Logs a warn message using the logger attribute. Same as calling</p>

<pre>  $self-&gt;logger-&gt;warn($msg)
</pre> <h3>log_info ($msg)</h3>
<p>Logs an info message using the logger attribute. Same as calling</p>

<pre>  $self-&gt;logger-&gt;info($msg)
</pre> <h3>log_debug ($msg)</h3>
<p>Logs a debug message using the logger attribute. Same as calling</p>

<pre>  $self-&gt;logger-&gt;debug($msg)
</pre> <h3>log_trace ($msg)</h3>
<p>Logs a trace message using the logger attribute. Same as calling</p>

<pre>  $self-&gt;logger-&gt;trace($msg)
</pre> <h2>SEE ALSO</h2>
<p>MooseX::Log::Log4perl</p> <h2>AUTHOR</h2>
<p>Roland Lammel &quot;&lt;lammel@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2008-2016, Roland Lammel &lt;lammel@cpan.org&gt;, http://www.quikit.at</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
