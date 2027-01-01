---
title: "cmdline(3)"
name: "cmdline"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmdline/"
description: "cmdline – Procedures to process command lines and options."
---

<p>cmdline – Procedures to process command lines and options.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require cmdline ?1.5.3?</p><p>::cmdline::getopt argvVar optstring optVar valVar</p><p>::cmdline::getKnownOpt argvVar optstring optVar valVar</p><p>::cmdline::getoptions argvVar optlist ?usage?</p><p>::cmdline::getKnownOptions argvVar optlist ?usage?</p><p>::cmdline::usage optlist ?usage?</p><p>::cmdline::getfiles patterns quiet</p><p>::cmdline::getArgv0</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands to parse command lines and options.</p> <h2>::ARGV HANDLING</h2>
<p>One of the most common variables this package will be used with is <b>::argv</b>, which holds the command line of the current application. This variable has a companion <b>::argc</b> which is initialized to the number of elements in <b>::argv</b> at the beginning of the application.</p>
<p>The commands in this package will <i>not</i> modify the <b>::argc</b> companion when called with <b>::argv</b>. Keeping the value consistent, if such is desired or required, is the responsibility of the caller.</p> <h2>API</h2>
<dl> 
<dt><b>::cmdline::getopt</b> <i>argvVar</i> <i>optstring</i> <i>optVar</i> <i>valVar</i></dt> 
<dd>This command works in a fashion like the standard C based <b>getopt</b> function. Given an option string and a pointer to an array of args this command will process the <i>first argument</i> and return info on how to proceed. The command returns 1 if an option was found, 0 if no more options were found, and -1 if an error occurred. <p><i>argvVar</i> contains the name of the list of arguments to process. If options are found the list is modified and the processed arguments are removed from the start of the list.</p> <p><i>optstring</i> contains a list of command options that the application will accept. If the option ends in &quot;.arg&quot; the command will use the next argument as an argument to the option, or extract it from the current argument, if it is of the form &quot;option=value&quot;. Otherwise the option is a boolean that is set to 1 if present.</p> <p><i>optVar</i> refers to the variable the command will store the found option into (without the leading '-' and without the .arg extension).</p> <p><i>valVar</i> refers to the variable to store either the value for the specified option into upon success or an error message in the case of failure. The stored value comes from the command line for .arg options, otherwise the value is 1.</p> </dd> 
<dt><b>::cmdline::getKnownOpt</b> <i>argvVar</i> <i>optstring</i> <i>optVar</i> <i>valVar</i></dt> 
<dd>Like <b>::cmdline::getopt</b>, except it ignores any unknown options in the input.</dd> 
<dt><b>::cmdline::getoptions</b> <i>argvVar</i> <i>optlist</i> ?<i>usage</i>?</dt> 
<dd>Processes the entire set of command line options found in the list variable named by <i>argvVar</i> and fills in defaults for those not specified. This also generates an error message that lists the allowed flags if an incorrect flag is specified. The optional <i>usage</i>-argument contains a string to include in front of the generated message. If not present it defaults to &quot;options:&quot;. <p><i>argvVar</i> contains the name of the list of arguments to process. If options are found the list is modified and the processed arguments are removed from the start of the list.</p> <p><i>optlist</i> contains a list of lists where each element specifies an option in the form: <i>flag</i> <i>default</i> <i>comment</i>.</p> <p>If <i>flag</i> ends in &quot;.arg&quot; then the value is taken from the command line. Otherwise it is a boolean and appears in the result if present on the command line. If <i>flag</i> ends in &quot;.secret&quot;, it will not be displayed in the usage.</p> <p>The options <b>-?</b>, <b>-help</b>, and <b>--</b> are implicitly understood. The first two abort option processing by throwing an error and force the generation of the usage message, whereas the the last aborts option processing without an error, leaving all arguments coming after for regular processing, even if starting with a dash.</p> <p>The result of the command is a dictionary mapping all options to their values, be they user-specified or defaults.</p> </dd> 
<dt><b>::cmdline::getKnownOptions</b> <i>argvVar</i> <i>optlist</i> ?<i>usage</i>?</dt> 
<dd>Like <b>::cmdline::getoptions</b>, but ignores any unknown options in the input.</dd> 
<dt><b>::cmdline::usage</b> <i>optlist</i> ?<i>usage</i>?</dt> 
<dd>Generates and returns an error message that lists the allowed flags. <i>optlist</i> is defined as for <b>::cmdline::getoptions</b>. The optional <i>usage</i>-argument contains a string to include in front of the generated message. If not present it defaults to &quot;options:&quot;.</dd> 
<dt><b>::cmdline::getfiles</b> <i>patterns</i> <i>quiet</i></dt> 
<dd>Given a list of file <i>patterns</i> this command computes the set of valid files. On windows, file globbing is performed on each argument. On Unix, only file existence is tested. If a file argument produces no valid files, a warning is optionally generated (set <i>quiet</i> to true). <p>This code also uses the full path for each file. If not given it prepends the current working directory to the filename. This ensures that these files will never conflict with files in a wrapped zip file. The last sentence refers to the pro-tools.</p> </dd> 
<dt><b>::cmdline::getArgv0</b></dt> 
<dd>This command returns the &quot;sanitized&quot; version of <i>argv0</i>. It will strip off the leading path and removes the extension &quot;.bin&quot;. The latter is used by the TclPro applications because they must be wrapped by a shell script.</dd>
</dl> <h3>ERROR CODES</h3>
<p>Starting with version 1.5 all errors thrown by the package have a proper <b>::errorCode</b> for use with Tcl's <b>try</b> command. This code always has the word <b>CMDLINE</b> as its first element.</p> <h2>EXAMPLES</h2> <h3>CMDLINE::GETOPTIONS</h3>
<p>This example, taken from the package <b>fileutil</b> and slightly modified, demonstrates how to use <b>cmdline::getoptions</b>. First, a list of options is created, then the 'args' list is passed to cmdline for processing. Subsequently, different options are checked to see if they have been passed to the script, and what their value is.</p>
 <pre>        package require Tcl 8.5
        package require try         ;# Tcllib.
        package require cmdline 1.5 ;# First version with proper error-codes.
        # Notes:
        # - Tcl 8.6+ has 'try' as a builtin command and therefore does not
        #   need the 'try' package.
        # - Before Tcl 8.5 we cannot support 'try' and have to use 'catch'.
        #   This then requires a dedicated test (if) on the contents of
        #   ::errorCode to separate the CMDLINE USAGE signal from actual errors.
        set options {
            {a          &quot;set the atime only&quot;}
            {m          &quot;set the mtime only&quot;}
            {c          &quot;do not create non-existent files&quot;}
            {r.arg  &quot;&quot;  &quot;use time from ref_file&quot;}
            {t.arg  -1  &quot;use specified time&quot;}
        }
        set usage &quot;: MyCommandName \[options] filename ...\noptions:&quot;
        try {
            array set params [::cmdline::getoptions argv $options $usage]
	    # Note: argv is modified now. The recognized options are
	    # removed from it, leaving the non-option arguments behind.
        } trap {CMDLINE USAGE} {msg o} {
            # Trap the usage signal, print the message, and exit the application.
            # Note: Other errors are not caught and passed through to higher levels!
	    puts $msg
	    exit 1
        }
        if {  $params(a) } { set set_atime &quot;true&quot; }
        set has_t [expr {$params(t) != -1}]
        set has_r [expr {[string length $params(r)] &gt; 0}]
        if {$has_t &amp;&amp; $has_r} {
            return -code error &quot;Cannot specify both -r and -t&quot;
        } elseif {$has_t} {
	    ...
        }
</pre> <h3>CMDLINE::GETOPT</h3>
<p>This example shows the core loop of <b>cmdline::getoptions</b> from the previous example. It demonstrates how it uses <b>cmdline::get</b> to process the options one at a time.</p> <pre>    while {[set err [getopt argv $opts opt arg]]} {
	if {$err &lt; 0} {
            set result(?) &quot;&quot;
            break
	}
	set result($opt) $arg
    }
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>cmdline</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>argument processing, argv, argv0, cmdline processing, command line processing</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
