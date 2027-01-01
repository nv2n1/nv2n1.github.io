---
title: "plparseopts(3)"
name: "plparseopts"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plparseopts/"
description: "plparseopts – Parse command-line arguments"
---

<p><b>plparseopts</b> - Parse command-line arguments</p> <h2>SYNOPSIS</h2>
<pre><code>PLINT plparseopts(p_argc, argv, mode)</code></pre><h2>DESCRIPTION</h2>
<p>Parse command-line arguments.</p>
<p><b>plparseopts</b>(3plplot) removes all recognized flags (decreasing argc accordingly), so that invalid input may be readily detected. It can also be used to process user command line flags. The user can merge an option table of type PLOptionTable into the internal option table info structure using <b>plMergeOpts</b>(3plplot). Or, the user can specify that ONLY the external table(s) be parsed by calling <b>plClearOpts</b>(3plplot) before <b>plMergeOpts</b>(3plplot).</p>
<p>The default action taken by <b>plparseopts</b>(3plplot) is as follows:</p> 
<p>Returns with an error if an unrecognized option or badly formed option-value pair are encountered.</p>
<p>Returns immediately (return code 0) when the first non-option command line argument is found.</p>
<p>Returns with the return code of the option handler, if one was called.</p>
<p>Deletes command line arguments from argv list as they are found, and decrements argc accordingly.</p>
<p>Does not show &quot;invisible&quot; options in usage or help messages.</p>
<p>Assumes the program name is contained in argv[0].</p>
<p>These behaviors may be controlled through the <i>mode</i> argument.</p>
<p>Redacted form: General: <b>plparseopts(argv, mode)</b></p>

<p>This function is used in all of the examples.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_argc</i> (int *, input/output)</dt> 
<dd>Number of arguments.</dd> 
<dt><i>argv</i> (<b>PLCHAR_NC_MATRIX</b>(3plplot), input/output)</dt> 
<dd>A vector of character strings containing <i>*p_argc</i> command-line arguments.</dd> 
<dt><i>mode</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Parsing mode with the following possibilities: PL_PARSE_FULL (1) -- Full parsing of command line and all error messages enabled, including program exit when an error occurs. Anything on the command line that isn't recognized as a valid option or option argument is flagged as an error. PL_PARSE_QUIET (2) -- Turns off all output except in the case of errors. PL_PARSE_NODELETE (4) -- Turns off deletion of processed arguments. PL_PARSE_SHOWALL (8) -- Show invisible options PL_PARSE_NOPROGRAM (32) -- Specified if argv[0] is NOT a pointer to the program name. PL_PARSE_NODASH (64) -- Set if leading dash is NOT required. PL_PARSE_SKIP (128) -- Set to quietly skip over any unrecognized arguments.   </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
