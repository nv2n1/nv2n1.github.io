---
title: "Env::Dot::Functions(3)"
name: "env-dot-functions"
section: "3"
letter: "e"
url: "/docs/linux/man/3-env-dot-functions/"
description: "Env::Dot::Functions – Read environment variables from a .env file"
---

<p>Env::Dot::Functions – Read environment variables from a .env file</p> <h2>VERSION</h2>
<p>version 0.022</p> <h2>SYNOPSIS</h2>
<pre><code>    use Env::Dot::Functions qw( get_dotenv_vars interpret_dotenv_filepath_var );
    # or
    use Env::Dot::Functions ':all';</code></pre> <h2>STATUS</h2>
<p>This module is currently being developed so changes in the API are possible, though not likely.</p>
<p>This package just contains functions for use in the main package Env::Dot and in the command line tool <b>envdot</b>.</p> <h2>FUNCTIONS</h2>
<p>No functions are automatically exported to the calling namespace.</p> <h3>get_dotenv_vars(@)</h3>
<p>Return all variables from the <i>.env</i> file as a list of hashes (name/value pairs). This list is created in the same order the variables are read from the files and may therefore contain the same variable several times.</p>
<p>The files, however, are read in reversed order, just like paths in variable <b>PATH</b> are used.</p>
<p>Arguments:</p>
<dl> 
<dt>•</dt> 
<dd>filepaths, list of dotenv filepaths.</dd>
</dl>
<p>If a file does not exist, we break the execution.</p> <h3>interpret_dotenv_filepath_var( $filepaths )</h3>
<p>Return a list of file paths.</p> <h3>get_envdot_filepaths_var_name</h3>
<p>Return the name of the environment variable which user can use to specify the paths of .env files.</p> <h3>extract_error_msg</h3>
<p>Extract the elements of error message (exception): err, line and filepath.</p> <h3>create_error_msg</h3>
<p>create an error message (exception) from the three elements: err, line and filepath.</p> <h2>AUTHOR</h2>
<p>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mikko Koivunalho.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
