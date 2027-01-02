---
title: "Dancer2::Core::Error(3)"
name: "dancer2-core-error"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-error/"
description: "Dancer2::Core::Error – Class representing fatal errors"
---

<p>Dancer2::Core::Error – Class representing fatal errors</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer2::Core::Error;
    my $error = Dancer2::Core::Error-&gt;new(
        status    =&gt; 404,
        message =&gt; "No such file: `$path'"
    );
    $error-&gt;throw;</code></pre><h2>DESCRIPTION</h2>
<p>With Dancer2::Core::Error you can throw reasonable-looking errors to the user instead of crashing the application and filling up the logs.</p>
<p>This is usually used in debugging environments, and it's what Dancer2 uses as well under debugging to catch errors and show them on screen.</p> <h2>ATTRIBUTES</h2> <h3>show_stacktrace</h3> <h3>charset</h3> <h3>type</h3>
<p>The error type.</p> <h3>title</h3>
<p>The title of the error page.</p>
<p>This is only an attribute getter, you'll have to set it at &quot;new&quot;.</p> <h3>status</h3>
<p>The status that caused the error.</p>
<p>This is only an attribute getter, you'll have to set it at &quot;new&quot;.</p> <h3>message</h3>
<p>The message of the error page.</p> <h3>censor</h3>
<p>The function to use to censor error messages. By default it uses the &quot;censor&quot; method of Data::Censor&quot;</p>

<pre>         # default censor function used by `error_censor` 
         # is equivalent to
         sub MyApp::censor {
             Data::Censor-&gt;new(
                sensitive_fields =&gt; qr/pass|card.?num|pan|secret/i,
                replacement      =&gt; &quot;Hidden (looks potentially sensitive)&quot;,
            )-&gt;censor(@_);
         }
         setting error_censor =&gt; 'MyApp::censor';
</pre>
<p>It can be configured via the app setting &quot;error_censor&quot;. If provided, &quot;error_censor&quot; has to be the fully qualified name of the censor function. That function is expected to take in the data as a hashref, modify it in place and return the number of items 'censored'.</p>
<p>For example, using Data::Censor.</p>

<pre>    # in config.yml
    error_censor: MyApp::Censor::censor
    # in MyApp::Censor
    package MyApp::Censor;
    use Data::Censor;
    my $data_censor = Data::Censor-&gt;new(
        sensitive_fields =&gt; [ qw(card_number password hush) ],
        replacement =&gt; '(Sensitive data hidden)',
    );
    sub censor { $data_censor-&gt;censor(@_) }
    1;
</pre>
<p>As a shortcut, &quot;error_censor&quot; can also be the key/value combo of a class and the arguments for its constructor. The created object is expected to have a method &quot;censor&quot;. For example, the use of Data::Censor above could also have been done via the config</p>

<pre>    error_censor:
        Data::Censor: 
            sensitive_fields:
                - card_number 
                - password 
                - hush 
            replacement: '(Sensitive data hidden)'
</pre> <h2>METHODS</h2> <h3>my $error=new Dancer2::Core::Error(status =&gt; 404, message =&gt; &quot;No such file: `$path'&quot;);</h3>
<p>Create a new Dancer2::Core::Error object. For available arguments see ATTRIBUTES.</p> <h3>supported_hooks ();</h3> <h3>throw($response)</h3>
<p>Populates the content of the response with the error's information. If <i>$response</i><i></i> is not given, acts on the <i>app</i> attribute's response.</p> <h3>backtrace</h3>
<p>Show the surrounding lines of context at the line where the error was thrown.</p>
<p>This method tries to find out where the error appeared according to the actual error message (using the &quot;message&quot; attribute) and tries to parse it (supporting the regular/default Perl warning or error pattern and the Devel::SimpleTrace output) and then returns an error-highlighted &quot;message&quot;.</p> <h3>environment</h3>
<p>A main function to render environment information: the caller (using &quot;get_caller&quot;), the settings and environment (using &quot;dumper&quot;) and more.</p> <h3>get_caller</h3>
<p>Creates a stack trace of callers.</p> <h2>FUNCTIONS</h2> <h3>_censor</h3>
<p>An private function that tries to censor out content which should be protected.</p>
<p>&quot;dumper&quot; calls this method to censor things like passwords and such.</p> <h3>my $string=_html_encode ($string);</h3>
<p>Private function that replaces illegal entities in (X)HTML with their escaped representations.</p>
<p><b>html_encode()</b> doesn't do any UTF black magic.</p> <h3>dumper</h3>
<p>This uses Data::Dumper to create nice content output with a few predefined options.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
