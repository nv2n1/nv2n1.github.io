---
title: "Log::Handler::Output::Forward(3)"
name: "log-handler-output-forward"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-output-forward/"
description: "Log::Handler::Output::Forward – Forward messages to routines."
---

<p>Log::Handler::Output::Forward – Forward messages to routines.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Output::Forward;
    my $forwarder = Log::Handler::Output::Forward-&gt;new(
        forward_to =&gt; sub { },
        arguments  =&gt; [ "foo" ],
    );
    $forwarder-&gt;log(message =&gt; $message);</code></pre><h2>DESCRIPTION</h2>
<p>This output module makes it possible to forward messages to sub routines.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new Log::Handler::Output::Forward object.</p>
<p>The following options are possible:</p>
<dl> 
<dt><b>forward_to</b></dt> 
<dd>This option excepts a code reference. <p>Please note that the message is forwarded as a hash reference. If you change it then this would have an effect to all outputs.</p> </dd> 
<dt><b>arguments</b></dt> 
<dd>With this option you can define arguments that will be passed to the sub routine. <p>In the following example the arguments would be passed as a array to &quot;Class::method()&quot;.</p>  <pre>    my $forwarder = Log::Handler::Output::Forward-&gt;new(
        forward_to =&gt; \&amp;Class::method,
        arguments  =&gt; [ $self, &quot;foo&quot; ],
    );
    </pre> <p>This would call intern:</p>  <pre>    Class::method(@arguments, $message);
    </pre> <p>If this option is not set then the message will be passed as first argument.</p> </dd>
</dl> <h3><b>log()</b></h3>
<p>Call &quot;log()&quot; if you want to forward messages to the subroutines.</p>
<p>Example:</p>

<pre>    $forwarder-&gt;log(&quot;this message will be forwarded to all sub routines&quot;);
</pre> <h3><b>validate()</b></h3>
<p>Validate a configuration.</p> <h3><b>reload()</b></h3>
<p>Reload with a new configuration.</p> <h3><b>errstr()</b></h3>
<p>This function returns the last error message.</p> <h2>FORWARDED MESSAGE</h2>
<p>Note that the message will be forwarded as a hash reference.</p>
<p>If you make changes to the reference it affects all other outputs.</p>
<p>The hash key &quot;message&quot; contains the message.</p> <h2>PREREQUISITES</h2>
<pre>    Carp
    Params::Validate
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
