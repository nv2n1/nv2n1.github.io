---
title: "POE::Test::Loops(3)"
name: "poe-test-loops"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-test-loops/"
description: "POE::Test::Loops – Reusable tests for POE::Loop authors"
---

<p>POE::Test::Loops – Reusable tests for POE::Loop authors</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/perl -w
        use strict;
        use Getopt::Long;
        use POE::Test::Loops;
        my ($dir_base, $flag_help, @loop_modules, $flag_verbose);
        my $result = GetOptions(
                'dirbase=s' =&gt; \$dir_base,
                'loop=s' =&gt; \@loop_modules,
                'verbose' =&gt; \$flag_verbose,
                'help' =&gt; \$flag_help,
        );
        if (
                !$result or !$dir_base or $flag_help or !@loop_modules
        ) {
                die(
                        "$0 usage:\n",
                        "  --dirbase DIR   (required) base directory for tests\n",
                        "  --loop MODULE   (required) loop modules to test\n",
                        "  --verbose   show some extra output\n",
                        "  --help   you're reading it\n",
                );
        }
        POE::Test::Loops::generate($dir_base, \@loop_modules, $flag_verbose);
        exit 0;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Test::Loops contains one function, <b>generate()</b>, which will generate all the loop tests for one or more POE::Loop subclasses.</p>
<p>The &quot;SYNOPSIS&quot; example is a version of poe-gen-tests, which is a stand-alone utility to generate the actual tests. poe-gen-tests also documents the POE::Test::Loops system in more detail.</p> <h2>FUNCTIONS</h2> <h3>generate( $DIRBASE, \@LOOPS, $VERBOSE )</h3>
<p>Generates the loop tests. DIRBASE is the (relative) directory in which a subdirectory for each of the LOOPS is created. If VERBOSE is set to a TRUE value some progress reporting is printed.</p>

<pre>        POE::Test::Loops::generate(
                &quot;./t&quot;,
                [ &quot;POE::Loop::Yours&quot; ],
                1,
        );
</pre> <h2>SEE ALSO</h2>
<p>POE::Loop and poe-gen-tests.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>See poe-gen-tests.</p>
