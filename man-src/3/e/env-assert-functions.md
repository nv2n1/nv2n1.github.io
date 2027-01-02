---
title: "Env::Assert::Functions(3)"
name: "env-assert-functions"
section: "3"
letter: "e"
url: "/docs/linux/man/3-env-assert-functions/"
description: "Env::Assert::Functions – The functionality of Env::Assert and bin/envassert."
---

<p>Env::Assert::Functions – The functionality of Env::Assert and bin/envassert.</p> <h2>VERSION</h2>
<p>version 0.015</p> <h2>SYNOPSIS</h2>
<pre><code>    use Env::Assert::Functions qw( assert report_errors );
    my %want = (
        options =&gt; {
            exact =&gt; 1,
        },
        variables =&gt; {
            USER =&gt; { regexp =&gt; '^[[:word:]]{1}$', required =&gt; 1 },
        },
    );
    my %parameters;
    $parameters{'break_at_first_error'} = 1;
    my $r = assert( \%ENV, \%want, \%parameters );
    if( ! $r-&gt;{'success'} ) {
        print report_errors( $r-&gt;{'errors'} );
    }</code></pre><h2>STATUS</h2>
<p>Package Env::Assert is currently being developed so changes in the API are possible, though not likely.</p> <h2>NOTES</h2>
<p>Functionality of Env::Assert has been moved to this package since version 0.013. Env::Assert has a different API now. It can be used by itself at the start of the program, similar to Env::Dot.</p> <h2>FUNCTIONS</h2>
<p>No functions are automatically exported to the calling namespace.</p> <h3>assert( \%env, \%want, \%params )</h3>
<p>Ensure your environment, parameter <i>env</i> (hashref), matches with the environment description, parameter <i>want</i> (hashref). Use parameter <i>params</i> (hashref) to specify processing options.</p>
<p>Supported params:</p>
<dl> 
<dt>break_at_first_error</dt> 
<dd>Verify environment only up until the first error. Then break and return with only that error.</dd>
</dl>
<p>Return: hashref: { success =&gt; 1/0, errors =&gt; hashref, };</p> <h3>report_errors( \%errors )</h3>
<p>Report errors in a nicely formatted way.</p> <h3>file_to_desc( @rows )</h3>
<p>Extract an environment description from a <i>.envdesc</i> file.</p> <h2>DEPENDENCIES</h2>
<p>No external dependencies outside Perl's standard distribution.</p> <h2>SEE ALSO</h2>
<p>Env::Dot is a &quot;sister&quot; to Env::Assert. Read environment variables from a <i>.env</i> file directly into you program. There is also script <i>envdot</i> which can turn <i>.env</i> file's content into environment variables for different shells.</p> <h2>AUTHOR</h2>
<p>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mikko Koivunalho.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
