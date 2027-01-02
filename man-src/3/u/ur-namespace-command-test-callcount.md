---
title: "UR::Namespace::Command::Test::Callcount(3)"
name: "ur-namespace-command-test-callcount"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-namespace-command-test-callcount/"
description: "ur test callcount – collect callcount data from running tests into one file"
---

<p>ur test callcount – collect callcount data from running tests into one file</p> <h2>SYNOPSIS</h2>
<pre><code> # run tests in a given namespace
 cd my_sandbox/TheApp
 ur test run --recurse --callcount
 ur test callcount --output all_tests.callcount</code></pre><h2>DESCRIPTION</h2>
<p>Callcount data can be used to find unused subroutines in your code. When the test suite is run with the &quot;callcount&quot; option, then for each *.t file run by the test suite, a corresponding *.callcount file is created containing information about how often all the defined subroutines were called.</p>
<p>The callcount file is a plain text file with three columns:</p>
<dl> 
<dt>1.</dt> 
<dd>The number of times this subroutine was called</dd> 
<dt>2.</dt> 
<dd>The name of the subroutine</dd> 
<dt>3.</dt> 
<dd>Where in the code this subroutine is defined</dd>
</dl>
<p>After a test suite run with sufficient coverage, subroutines with 0 calls are candidates for removal, and subs with high call counts are candidates for optimization.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--input</dt> 
<dd>Name the *.callcount input file(s). When run from the command line, it accepts a list of files separated by ','s. Input files can also be given as plain, unnamed command line arguments (&quot;bare_args&quot;). When run as a command module within another program, the &quot;input&quot;) property can be an arrayref of pathanmes. <p>After inputs are determined, any directories given are expanded by searching them recursively for files ending in .callcount with File::Find.</p> <p>If no inputs in any form are given, then it defaults to '.', the current directory, which means all *.callcount files under the current directory are used.</p> </dd> 
<dt>--output</dt> 
<dd>The pathname to write the collected data to. The user may use '-' to print the results to STDOUT.</dd> 
<dt>--sort</dt> 
<dd>How the collected results should be sorted before being reported. The default is 'count', which sorts incrementally by call count (the first column). 'sub' performs a string sort by subroutine name (column 2).</dd>
</dl> <h2><b>execute()</b></h2>
<p>The execute() method returns an arrayref of data sorted in the appropriate way. Each element is itself an arrayref of three items: count, sub name, and sub location.</p>
