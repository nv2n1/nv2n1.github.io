---
title: "Dancer::Error(3)"
name: "dancer-error"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-error/"
description: "Dancer::Error – class for representing fatal errors"
---

<p>Dancer::Error – class for representing fatal errors</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    # taken from send_file:
    use Dancer::Error;
    my $error = Dancer::Error-&gt;new(
        code    =&gt; 404,
        message =&gt; "No such file: `$path'"
    );
    $error-&gt;render;</code></pre><h2>DESCRIPTION</h2>
<p>With Dancer::Error you can throw reasonable-looking errors to the user instead of crashing the application and filling up the logs.</p>
<p>This is usually used in debugging environments, and it's what Dancer uses as well under debugging to catch errors and show them on screen.</p> <h2>ATTRIBUTES</h2> <h3>code</h3>
<p>The code that caused the error.</p>
<p>This is only an attribute getter, you'll have to set it at &quot;new&quot;.</p> <h3>title</h3>
<p>The title of the error page.</p>
<p>This is only an attribute getter, you'll have to set it at &quot;new&quot;.</p> <h3>message</h3>
<p>The message of the error page.</p>
<p>This is only an attribute getter, you'll have to set it at &quot;new&quot;.</p> <h3>exception</h3>
<p>The exception that caused the error. If the error was not caused by an exception, returns undef. Exceptions are usually objects that inherit from Dancer::Exception.</p>
<p>This is only an attribute getter, you'll have to set it at &quot;new&quot;.</p> <h2>METHODS/SUBROUTINES</h2> <h3>new</h3>
<p>Create a new Dancer::Error object.</p>
<p><i>title</i></p>
<p>The title of the error page.</p>
<p><i>type</i></p>
<p>What type of error this is.</p>
<p><i>code</i></p>
<p>The code that caused the error.</p>
<p><i>message</i></p>
<p>The message that will appear to the user.</p>
<p><i>exception</i></p>
<p>The exception that will be useable by the rendering.</p> <h3>backtrace</h3>
<p>Create a backtrace of the code where the error is caused.</p>
<p>This method tries to find out where the error appeared according to the actual error message (using the &quot;message&quot; attribute) and tries to parse it (supporting the regular/default Perl warning or error pattern and the Devel::SimpleTrace output) and then returns an error-highlighted &quot;message&quot;.</p> <h3>tabulate</h3>
<p>Small subroutine to help output nicer.</p> <h3>dumper</h3>
<p>This uses Data::Dumper to create nice content output with a few predefined options.</p> <h3>render</h3>
<p>Renders a response using Dancer::Response.</p> <h3>environment</h3>
<p>A main function to render environment information: the caller (using &quot;get_caller&quot;), the settings and environment (using &quot;dumper&quot;) and more.</p> <h3>get_caller</h3>
<p>Creates a stack trace of callers.</p> <h3>_censor</h3>
<p>An internal method that tries to censor out content which should be protected.</p>
<p>&quot;dumper&quot; calls this method to censor things like passwords and such.</p> <h3>_html_encode</h3>
<p>Internal method to encode entities that are illegal in (X)HTML. We output as UTF-8, so no need to encode all non-ASCII characters or use a module. FIXME : this is not true any more, output can be any charset. Need fixing.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
