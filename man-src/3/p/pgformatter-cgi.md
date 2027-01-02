---
title: "pgFormatter::CGI(3)"
name: "pgformatter-cgi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgformatter-cgi/"
description: "pgFormatter::CGI – Implementation of CGI-BIN script to format SQL queries."
---

<p>pgFormatter::CGI – Implementation of CGI-BIN script to format SQL queries.</p> <h2>VERSION</h2>
<p>Version 5.10</p> <h2>SYNOPSIS</h2>
<p>This module is called by pg_format program, when it detects it is run in CGI environment. In such case all control over flow is passed to this module by calling:</p><pre><code>    my $program = pgFormatter::CGI-&gt;new();
    $program-&gt;run()</code></pre><h2>FUNCTIONS</h2> <h3>new</h3>
<p>Object constructor, calls set_config method to set default values for various parameters.</p> <h3>run</h3>
<p>Route to the right handler based on what sort of data we receive</p> <h3>run_webpage</h3>
<p>Wraps all work related to generating html page.</p>
<p>It calls set of functions to get CGI object, receive parameters from request, sanitize them, beautify query (if provided) and print ghtml.</p> <h3>run_api</h3>
<p>Wraps all work related to generating JSON response when used as API.</p> <h3>get_cgi</h3>
<p>Creates CGI object, and sets POST size limit</p> <h3></h3>
<p>Sets config for the page and beautifier. URLs, names of auxiliary files, configuration for pgFormatter::Beautify module.</p> <h3></h3>
<p>Loads, and returns, default CSS from __DATA__.</p> <h3></h3>
<p>Gets values of parameters, and possibly uploaded file from CGI object to structures in $self.</p> <h3></h3>
<p>Get params for the API version of this service</p> <h3>sanitize_params</h3>
<p>Overrides parameter values if given values were not within acceptable ranges.</p> <h3>beautify_query</h3>
<p>Runs beautification on provided query, and stores new version in $self-&gt;{'content'}</p> <h3>print_json</h3>
<p>Outputs beautified SQL as JSON</p> <h3></h3>
<p>Outputs body of the page.</p> <h3>print_footer</h3>
<p>Outputs footer of the page</p> <h3>_load_optional_file</h3>
<p>Helper function to try to load file. If it succeeds, it returns file content, it not, it returns empty string (instead of dying).</p> <h3>print_error</h3>
<p>Outputs an error message when no acceptable response is found.</p> <h3>print_headers</h3>
<p>Outputs page headers - both HTTP level headers, and HTML.</p> <h2>DATA</h2>
<p>__DATA__ section (at the end of this file) is used to store default CSS Style, so that it will not &quot;pollute&quot; Perl code, and will not need to be indented.</p> <h2>AUTHOR</h2>
<p>pgFormatter is an original work from Gilles Darold</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to: https://github.com/darold/pgFormatter/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2026 Gilles Darold. All rights reserved.</p> <h2>LICENSE</h2>
<p>pgFormatter is free software distributed under the PostgreSQL Licence.</p>
<p>A modified version of the SQL::Beautify Perl Module is embedded in pgFormatter with copyright (C) 2009 by Jonas Kramer and is published under the terms of the Artistic License 2.0.</p>
