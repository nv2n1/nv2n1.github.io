---
title: "wmk(1)"
name: "wmk"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmk/"
description: "WMk – Website META Language Make"
---

<p>WMk – Website META Language Make</p> <h2>VERSION</h2>
<p>2.32.0</p> <h2>SYNOPSIS</h2>
<p>wmk [-a] [-A WILDMAT] [-F WILDMAT] [-x PATH] [-X PATH] [-a] [-f] [-n] [-r] [WML-options] [path ...]</p><p>wmk [-V] [-h]</p><h2>DESCRIPTION</h2>
<p>This is the high-level frontend to the <i>Website META Language</i> (WML), a free HTML generation toolkit for Unix, internally consisting of 9 independent languages. See <b>wml</b>(1) for more details on WML.</p>
<p>Use this command to run <i>wml</i> on a bunch of <i>.wml</i> files either directly given on the command line as <i>path</i> or found via directory traversal in <i>path</i>.</p>
<p>WMk recognizes WML's <i>shebang</i> lines (``&quot;#!wml&quot; <i>options</i>'') in the <i>.wml</i> files and automatically adds <i>options</i> to the command line of <i>wml</i> when invoking it for this particular file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Specifies that WMk should recursively process <b>all</b> <i>.wml</i> files it finds in <i>path</i>.</dd> 
<dt><b>-A</b>, <b>--accept=</b><i>WILDMAT</i></dt> 
<dd>Accepts (=includes) all files matched by the shell wildcard pattern <i>WILDMAT</i> for processing. WMk always has a pre-configured ``&quot;-A *.wml&quot;'' option which forces it to process all WML files per default. This option is only used when <i>path</i> is a directory.</dd> 
<dt><b>-F</b>, <b>--forget=</b><i>WILDMAT</i></dt> 
<dd>Forgets (=exclude) all files and directories matched by the shell wildcard pattern <i>WILDMAT</i> which were previously accepted by option <b>-A</b>.</dd> 
<dt><b>-o</b>, <b>--outputfile=</b><i>PATH</i></dt> 
<dd>Specifies output files. When this flag is used in <i>.wmlrc</i>, the same flag must be put in <i>.wmkrc</i> to let WMk know when to rebuild these output files.</dd> 
<dt><b>-x</b>, <b>--exec-prolog=</b><i>PATH</i></dt> 
<dd>Executes <i>PATH</i> in the local context of <i>path</i> <b>before</b> the WML commands are run. This options is only used when <i>path</i> is a directory.</dd> 
<dt><b>-X</b>, <b>--exec-epilog=</b><i>PATH</i></dt> 
<dd>Executes <i>PATH</i> in the local context of <i>path</i> <b>after</b> the WML commands are run. This options is only used when <i>path</i> is a directory.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Forces the creation of output files. Usually WMk tries to determine if the input file was really modified and skips WML invocations if the output files are still up-to-date.</dd> 
<dt><b>-n</b>, <b>--nop</b></dt> 
<dd>Sets <i>no-operation</i> (nop) where WMk runs as usual but does not actually invoce the <i>wml</i> commands. Use this option to see what <i>wmk</i> would do.</dd> 
<dt><b>-r</b>, <b>--norcfile</b></dt> 
<dd>This forces WMk to ignore all <i>.wmkrc</i> and WML to ignore all <i>.wmlrc</i> files.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Gives the version identification string of WMk. Use this to determine the version of a installed WML toolkit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the usage summary page.</dd>
</dl>
<p>All <i>WML-options</i> directly correspond to their counterparts in <i>wml</i>(1) because they are just forwarded by <i>wmk</i> except the <b>-n</b> and <b>-o</b> options which are implicitly created by <i>wmk</i> for each <i>wml</i> invocation.</p> <h2>USER FILES</h2>
<dl> 
<dt><i>$HOME</i><i>/.wmkrc</i> and <i>(../)*.wmkrc</i></dt> 
<dd>These files can also contain option strings, one option per line. One may use this file to exclude some directories from being searched for input files  <pre>  -F images
  -F templates
   ...
    </pre> </dd>
</dl> <h2>CAVEAT</h2>
<p>Auto-adjusted variables specified as <b>-DNAME~PATH</b> on the <i>wmk</i> command-line will not necessarily have the same effect as a similar definition in a <i>./.wmlrc</i> file. This is because, when processing sub-directories, <i>wmk</i> changes its working directory to each of those directories, which can influence the interpolation of such auto-adjusted variables. When specified on the command line, such variables are interpolated with respect to <i>wml</i>'s current working directory at the time of its invocation. So, if you wish such variables to be interpolated relative to <i>wmk</i>'s current working directory at the time of its invocation, one can work-around this issue by specifying <b>-DNAME~PATH</b> in a <i>.wmlrc</i> in that directory rather than specifying it on the <i>wmk</i> command-line.</p> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre> <h2>SEE ALSO</h2>
<p><b>wml</b>(1), <b>wml_intro</b>(1)</p>
