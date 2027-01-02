---
title: "envassert(1)"
name: "envassert"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envassert/"
description: "envassert – Ensure that the environment variables match what you need, or abort."
---

<p>envassert – Ensure that the environment variables match what you need, or abort.</p> <h2>VERSION</h2>
<p>version 0.015</p> <h2>SYNOPSIS</h2>
<p>envassert [options]</p><p>Options: --help --man --version --break-at-first-error, -b --env-description, -e --exact, -x --stdin, -s</p><h2>DESCRIPTION</h2>
<p><b>envassert</b> checks that your runtime environment, as defined with environment variables, matches with what you want.</p>
<p>You can define your required environment in a file. Default file is <i>.envassert</i> but you can use any file.</p>
<p>It is advantageous to use <b>envassert</b> for example when running a container. If you check your environment for missing or wrongly defined environment variables at the beginning of the container run, your container will fail sooner instead of in a later point in execution when the variables are needed.</p> <h3>Errors</h3>
<p>There are three kinds of errors:</p>
<dl> 
<dt>ENV_ASSERT_MISSING_FROM_ENVIRONMENT</dt> 
<dd>&quot;Variable &lt;var_name&gt; is missing from environment&quot;</dd> 
<dt>ENV_ASSERT_INVALID_CONTENT_IN_VARIABLE</dt> 
<dd>&quot;Variable &lt;var_name&gt; has invalid content&quot;</dd> 
<dt>ENV_ASSERT_MISSING_FROM_DEFINITION</dt> 
<dd>&quot;Variable &lt;var_name&gt; is missing from description&quot; <p>This error will only be reported if you have set the special option <b>exact</b>. See below.</p> </dd>
</dl> <h3>Environment Description Language</h3>
<p>Environment is described in file <i>.envdesc</i>. Environment description file is a Unix shell compatible file, similar to a <i>.env</i> file.</p>
<p><i>.envdesc Format</i></p>
<p>In <i>.envdesc</i> file there is only environment variables, comments or empty rows. Example:</p>

<pre>    # Required env
    ## envassert (opts: exact=1)
    FILENAME=^[[:word:]]{1,}$
</pre>
<p>Env var name is followed by a regular expression. The regexp is an extended Perl regular expression without quotation marks. One env var and its descriptive regexp use one row.</p>
<p>A comment begins at the beginning of the row and uses the whole row. It start with '#' character.</p>
<p>Two comment characters and the word <b>envassert</b> at the beginning of the row mean this is an <b>envassert</b> meta command. You can specify different environment related options with these commands.</p>
<p>Supported options:</p>
<dl> 
<dt>exact</dt> 
<dd>The option <i>exact</i> means that all allowed env variables are described in this file. Any unknown env var causes an error when verifying.</dd>
</dl> <h3>CLI interface without dependencies</h3>
<p>The <i>envassert</i> command is also available as self contained executable. You can download it and run it as it is without additional installation of CPAN packages. Of course, you still need Perl, but Perl comes with any normal Linux installation.</p>
<p>This can be convenient if you want to, for instance, include <i>envassert</i> in a docker container build.</p>

<pre>    curl -LSs -o envassert https://raw.githubusercontent.com/mikkoi/env-assert/main/envassert.self-contained
    chmod +x ./envassert
</pre> <h2>NAME</h2>
<p>envassert - Ensure that the environment variables match what you need, or abort.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the version and exits.</dd> 
<dt><b>-b</b>, <b>--break-at-first-error</b></dt> 
<dd>Break checking at the first error and report back. Default: false</dd> 
<dt><b>-e</b>, <b>--env-description</b></dt> 
<dd>Path to file which has the environment description. Default: .envdesc</dd> 
<dt><b>-x</b>, <b>--exact</b></dt> 
<dd>Fail check if environment contains variables not defined in environment description. This option will override the equivalent option in .envdesc file. Default: false</dd> 
<dt><b>-s</b>, <b>--stdin</b></dt> 
<dd>Read environment description from STDIN, not from a file. Incompatible with option <b>--env-description</b>. Default: false</dd>
</dl> <h2>EXAMPLES</h2>
<pre>    $ envassert
    Environment Assert: ERRORS:
        variables:
            FIRST_VAR: Variable FIRST_VAR is missing from environment
            FOURTH_VAR: Variable FOURTH_VAR is missing from environment
</pre> <h3>Embedded In a Script</h3>
<pre>    #!/usr/bin/env sh
    # Ensure we have the required environment setup.
    envassert &lt;&lt;'EOF'
    NUMERIC_VAR=^[[:digit:]]+$
    TIME_VAR=^\d{2}:\d{2}:\d{2}$
    EOF
    echo &quot;${NUMERIC_VAR}: ${TIME_VAR}&quot;
</pre> <h2>DEPENDENCIES</h2>
<p>No external dependencies outside Perl's standard distribution.</p> <h2>SEE ALSO</h2>
<p>Env::Dot is a &quot;sister&quot; to Env::Assert. Read environment variables from a <i>.env</i> file directly into you program. There is also script <i>envdot</i> which can turn <i>.env</i> file's content into environment variables for different shells.</p> <h2>AUTHOR</h2>
<p>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mikko Koivunalho.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
