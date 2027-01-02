---
title: "atf-sh(1)"
name: "atf-sh"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atf-sh/"
description: "atf-sh – interpreter for shell-based test programs"
---

<p><code>atf-sh</code> – interpreter for shell-based test programs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>atf-sh</code></td> <td>[<code>-s</code> <var>shell</var>] <var>script</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>atf-sh</code> is an interpreter that runs the test program given in <var>script</var> after loading the atf-sh(3) library.</p>
<p><code>atf-sh</code> is not a real interpreter though: it is just a wrapper around the system-wide shell defined by <var>ATF_SHELL</var>. <code>atf-sh</code> executes the interpreter, loads the atf-sh(3) library and then runs the script. You must consider <code>atf-sh</code> to be a POSIX shell by default and thus should not use any non-standard extensions.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-s</code> <var>shell</var></dt> 
<dd>Specifies the shell to use instead of the value provided by <var>ATF_SHELL</var>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><var>ATF_LIBEXECDIR</var></dt> 
<dd>Overrides the builtin directory where <code>atf-sh</code> is located. Should not be overridden other than for testing purposes.</dd> 
<dt><var>ATF_PKGDATADIR</var></dt> 
<dd>Overrides the builtin directory where libatf-sh.subr is located. Should not be overridden other than for testing purposes.</dd> 
<dt><var>ATF_SHELL</var></dt> 
<dd>Path to the system shell to be used in the generated scripts. Scripts must not rely on this variable being set to select a specific interpreter.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Scripts using atf-sh(3) should start with:</p> <pre>#! /usr/bin/env atf-sh</pre> <p>Alternatively, if you want to explicitly choose a shell interpreter, you cannot rely on <a href="/docs/linux/man/1-env/">env</a>(1) to find <code>atf-sh</code>. Instead, you have to hardcode the path to <code>atf-sh</code> in the script and then use the <code>-s</code> option afterwards as a <i>single parameter</i>:</p> <pre>#! /path/to/bin/atf-sh -s/bin/bash</pre> <h2>SEE ALSO</h2>
<p>atf-sh(3)</p>
