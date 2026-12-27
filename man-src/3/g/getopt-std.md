---
title: "Getopt::Std(3)"
name: "getopt-std"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-std/"
description: "Getopt::Std – Process single-character switches with switch clustering"
---

<p>Getopt::Std – Process single-character switches with switch clustering</p> <h2>SYNOPSIS</h2>
<pre><code>    use Getopt::Std;
    getopts('oif:');  # -o &amp; -i are boolean flags, -f takes an argument
                      # Sets $opt_* global variables as a side effect
    getopts('oif:', \my %opts);  # Options as above, values in %opts
    getopt('oDI');    # -o, -D &amp; -I take arguments
                      # Sets $opt_* global variables as a side effect
    getopt('oDI', \my %opts);    # -o, -D &amp; -I take arg, values in %opts</code></pre><h2>DESCRIPTION</h2>
<p>The getopts() function processes single-character switches with switch clustering. Pass one argument which is a string containing all switches to be recognized. For each switch found, if an argument is expected and provided, getopts() sets $opt_x (where &quot;x&quot; is the switch name) to the value of the argument. If an argument is expected but none is provided, $opt_x is set to an undefined value. If a switch does not take an argument, $opt_x is set to 1.</p>
<p>Switches which take an argument don't care whether there is a space between the switch and the argument. If unspecified switches are found on the command-line, the user will be warned that an unknown option was given.</p>
<p>The getopts() function returns true unless an invalid option was found.</p>
<p>The getopt() function is similar, but its argument is a string containing all switches that take an argument. If no argument is provided for a switch, say, &quot;y&quot;, the corresponding $opt_y will be set to an undefined value. Unspecified switches are silently accepted. Use of getopt() is <b>not</b> <b>recommended</b>.</p>
<p>Note that, if your code is running under the recommended &quot;use strict vars&quot; pragma, you will need to declare these package variables with &quot;our&quot;:</p>

<pre>    our($opt_x, $opt_y);
</pre>
<p>For those of you who don't like additional global variables being created, getopt() and getopts() will also accept a hash reference as an optional second argument. Hash keys will be &quot;x&quot; (where &quot;x&quot; is the switch name) with key values the value of the argument or 1 if no argument is specified.</p>
<p>To allow programs to process arguments that look like switches, but aren't, both functions will stop processing switches when they see the argument &quot;--&quot;. The &quot;--&quot; will be removed from @ARGV.</p> <h2>&quot;--help&quot; and &quot;--version&quot;</h2>
<p>If &quot;-&quot; is not a recognized switch letter, getopts() supports arguments &quot;--help&quot; and &quot;--version&quot;. If main::HELP_MESSAGE() and/or main::VERSION_MESSAGE() are defined, they are called; the arguments are the output file handle, the name of option-processing package, its version, and the switches string. If the subroutines are not defined, an attempt is made to generate intelligent messages; for best results, define $main::VERSION.</p>
<p>If embedded documentation (in pod format, see perlpod) is detected in the script, &quot;--help&quot; will also show how to access the documentation.</p>
<p>Note that due to excessive paranoia, if $Getopt::Std::STANDARD_HELP_VERSION isn't true (the default is false), then the messages are printed on &quot;STDERR&quot;, and the processing continues after the messages are printed. This being the opposite of the standard-conforming behaviour, it is strongly recommended to set $Getopt::Std::STANDARD_HELP_VERSION to true.</p>
<p>One can change the output file handle of the messages by setting $Getopt::Std::OUTPUT_HELP_VERSION. One can print the messages of &quot;--help&quot; (without the &quot;Usage:&quot; line) and &quot;--version&quot; by calling functions help_mess() and version_mess() with the switches string as an argument.</p>
