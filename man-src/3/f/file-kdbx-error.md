---
title: "File::KDBX::Error(3)"
name: "file-kdbx-error"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-error/"
description: "File::KDBX::Error – Represents something bad that happened"
---

<p>File::KDBX::Error – Represents something bad that happened</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>ATTRIBUTES</h2> <h3>details</h3>
<pre>    \%details = $error-&gt;details;
</pre>
<p>Get the error details.</p> <h3>errno</h3>
<p>Get the value of &quot;errno&quot; when the exception was created.</p> <h3>previous</h3>
<p>Get the value of $@ (i.e. latest exception) at the time the exception was created.</p> <h3>trace</h3>
<p>Get a stack trace indicating where in the code the exception was created.</p> <h3>type</h3>
<p>Get the exception type, if any.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $error = File::KDBX::Error-&gt;new($message, %details);
</pre>
<p>Construct a new error.</p> <h3>error</h3>
<pre>    $error = error($error);
    $error = error($message, %details);
    $error = File::KDBX::Error-&gt;error($error);
    $error = File::KDBX::Error-&gt;error($message, %details);
</pre>
<p>Wrap a thing to make it an error object. If the thing is already an error, it gets returned. Otherwise what is passed will be forwarded to &quot;new&quot; to create a new error object.</p>
<p>This can be convenient for error handling when you're not sure what the exception is but you want to treat it as a <b>File::KDBX::Error</b>. Example:</p>

<pre>    eval { ... };
    if (my $error = error(@_)) {
        if ($error-&gt;type eq 'key.missing') {
            handle_missing_key($error);
        }
        else {
            handle_other_error($error);
        }
    }
</pre> <h3>to_string</h3>
<pre>    $message = $error-&gt;to_string;
    $message = &quot;$error&quot;;
</pre>
<p>Stringify an error.</p>
<p>This does not contain a stack trace, but you can set the &quot;DEBUG&quot; environment variable to at least 2 to stringify the whole error object.</p> <h3>throw</h3>
<pre>    File::KDBX::Error::throw($message, %details);
    $error-&gt;throw;
</pre>
<p>Throw an error.</p> <h3>warn</h3>
<pre>    File::KDBX::Error::warn($message, %details);
    $error-&gt;warn;
</pre>
<p>Log a warning.</p> <h3>alert</h3>
<pre>    alert $error;
</pre>
<p>Importable alias for &quot;warn&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
