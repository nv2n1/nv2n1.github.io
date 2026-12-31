---

title: "globus-sh-exec(1)"
name: "globus-sh-exec"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-sh-exec/"
description: "globus-sh-exec – Run a shell script"
---

<p>globus-sh-exec – Run a shell script</p> <h2>SYNOPSIS</h2>
<p>globus-sh-exec [ -help | -usage | -version ]</p><p>globus-sh-exec COMMAND [ARGS...]</p><p>globus-sh-exec -e EXEC</p><h2>DESCRIPTION</h2>
<p>The <b>globus-sh-exec</b> command executes a shell script, setting the GLOBUS_SH_PERL and GLOBUS_SH environment variables to the perl and posix shell interpreters respectively. The <i>COMMAND</i> script can be a local file or a GASS url, in which case it is downloaded by <b>globus-url-copy</b> before execution. The <i>ARGS</i> parameters, if any, are passed as the command-line options to <i>COMMAND</i>.</p>
<p>The full set of options to <b>globus-sh-exec</b> are</p>
<p><b>-help, -usage</b></p>
<p>Print usage information and exit.</p>
<p><b>-version</b></p>
<p>Print version information and exit.</p>
<p><b>-list, -l</b></p>
<p>Lists the defined <i>GLOBUS_SH_</i> variables and exits.</p>
<p><b>-exec </b><b></b><i>EXEC</i><b>, -e </b><b></b><i>EXEC</i></p>
<p>Run the command <i>EXEC</i> instead of executing a separate script.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
