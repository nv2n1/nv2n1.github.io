---
title: "dejagnu(1)"
name: "dejagnu"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dejagnu/"
description: "dejagnu – DejaGnu auxiliary command launcher"
---

<p><code>dejagnu</code> – DejaGnu auxiliary command launcher</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dejagnu</code></td> <td>⟨<var>command</var>⟩ [<code>--help</code> | <var>options...</var>]</td> </tr>
</table><table> <tr> <td><code>dejagnu</code></td> <td><code>--help</code></td> </tr>
</table><table> <tr> <td><code>dejagnu</code></td> <td><code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>dejagnu</code> command finds a script that implements the requested <var>command</var>, selects from multiple implementations if available according to a fixed internal list, and executes the command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>--help</code></dt> 
<dd>Print a help message instead of running a command. If no command is given, prints brief usage for <code>dejagnu</code> itself.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print a version banner for the launcher itself including the version of DejaGnu. Any command given is ignored.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Emit additional output describing the operation of the <code>dejagnu</code> launcher itself. This option is also passed on to the invoked command.</dd>
</dl>
<p>All arguments after the command name are passed to the invoked command.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>DEJAGNULIBS</code></dt> 
<dd>If set, the location of DejaGnu's library in the filesystem. The search described in FILES does not happen if <code>DEJAGNULIBS</code> is set.</dd> 
<dt><code>AWK</code></dt> 
<dd>Full file name for an Awk interpreter that may or may not actually be GNU Awk. If not set, <code>PATH</code> will be searched for an <code>awk</code> program. If the Awk interpreter is actually GNU Awk, the <code>--posix</code> option will be given if an Awk implementation is used.</dd> 
<dt><code>GAWK</code></dt> 
<dd>Full file name for GNU Awk. If not set, <code>PATH</code> will be searched for a <code>gawk</code> program.</dd> 
<dt><code>BASH</code></dt> 
<dd>Full file name for GNU Bash. If not set, <code>PATH</code> will be searched for a <code>bash</code> program. Note that Bash itself sets this variable, even when run as <code>sh</code>, even when running a script.</dd> 
<dt><code>EXPECT</code></dt> 
<dd>Full file name for Expect, which is a Tcl interpreter with the Expect extension already loaded. If not set, <code>PATH</code> will be searched for an <code>expect</code> program. Note that the DejaGnu core is written in Expect, so this interpreter should always be available.</dd> 
<dt><code>TCLSH</code></dt> 
<dd>Full file name for a Tcl interpreter. If not set, <code>PATH</code> will be searched for a <code>tclsh</code> program.</dd>
</dl>
<p>Note that GNU Awk is considered a superset of Awk and that Expect is considered a superset of Tcl, allowing the former to be used to run scripts written for the latter. This means that, while Awk programs will generally be run with GNU extensions disabled using the <code>--posix</code> option to GNU Awk, Tcl programs may be run with either <code>tclsh</code> or <code>expect</code> and should be written accordingly.</p> <h2>FILES</h2>
<dl> 
<dt>$DEJAGNULIBS/commands</dt> 
<dd>If <code>DEJAGNULIBS</code> is set, all command scripts are expected to be in this directory.</dd>
</dl>
<p>Otherwise, the first directory that actually exists in the following list is used, where @bindir@ represents the directory containing <code>dejagnu</code> itself.</p>
<ul> <li>@bindir@/../share/dejagnu/commands</li> <li>@bindir@/../../share/dejagnu/commands</li> <li>/usr/share/dejagnu/commands</li> <li>/usr/local/share/dejagnu/commands</li>
</ul> <h2>SEE ALSO</h2>
<p>The full documentation for DejaGnu is maintained as a Texinfo manual. If the <code>info</code> program is properly installed at your site, the command <code>info dejagnu</code> should give you access to the complete manual.</p> <h2>AUTHORS</h2>
<p>Jacob Bachmeyer</p> <h2>BUGS</h2>
<p>The command name must precede all other arguments due to limitations of the shell.</p>
