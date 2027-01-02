---
title: "pgFormatter::CLI(3)"
name: "pgformatter-cli"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgformatter-cli/"
description: "pgFormatter::CLI – Implementation of command line program to format SQL queries."
---

<p>pgFormatter::CLI – Implementation of command line program to format SQL queries.</p> <h2>VERSION</h2>
<p>Version 5.10</p> <h2>SYNOPSIS</h2>
<p>This module is called by pg_format program, when it detects it is not being run in CGI environment. In such case all control over flow is passed to this module by calling:</p><pre><code>    my $program = pgFormatter::CLI-&gt;new();
    $program-&gt;run()</code></pre><h2>FUNCTIONS</h2> <h3>new</h3>
<p>Object constructor, nothing fancy in here.</p> <h3>run</h3>
<p>Wraps all work related to pg_format CLI program. This includes calling methods to read command line parameters, validate them, read query, beautify it, and output.</p> <h3>beautify</h3>
<p>Actually formats loaded query using pgFormatter::Beautify library. If necessary runs anonymization.</p> <h3>save_output</h3>
<p>Saves beautified query to whatever is output filehandle</p> <h3>logmsg</h3>
<p>Display message following the log level</p> <h3>show_help_and_die</h3>
<p>As name suggests - shows help page, with optional error message, and ends program.</p> <h3>load_sql</h3>
<p>Loads SQL from input file or stdin.</p> <h3>get_command_line_args</h3>
<p>Parses command line options into $self-&gt;{'cfg'}.</p> <h3>validate_args</h3>
<p>Validates that options parsed from command line have sensible values, opens input and output files.</p> <h2>AUTHOR</h2>
<p>pgFormatter is an original work from Gilles Darold</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to: https://github.com/darold/pgFormatter/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2026 Gilles Darold. All rights reserved.</p> <h2>LICENSE</h2>
<p>pgFormatter is free software distributed under the PostgreSQL Licence.</p>
<p>A modified version of the SQL::Beautify Perl Module is embedded in pgFormatter with copyright (C) 2009 by Jonas Kramer and is published under the terms of the Artistic License 2.0.</p>
