---
title: "parallel.moreutils(1)"
name: "parallel-moreutils"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parallel-moreutils/"
description: "parallel – run programs in parallel"
---

<p>parallel – run programs in parallel</p> <h2>SYNOPSIS</h2>
<p>parallel [options] [command]-- [argument ...]</p><p>parallel [options]-- [command ...]</p><h2>DESCRIPTION</h2>
<p><b>parallel</b> runs the specified command, passing it a single one of the specified arguments. This is repeated for each argument. Jobs may be run in parallel. The default is to run one job per CPU.</p>
<p>If no command is specified before the --, the commands after it are instead run in parallel.</p> <h2>OPTIONS</h2>
<p><b>-j maxjobs</b></p>
<p>Use to limit the number of jobs that are run at the same time.</p>
<p><b>-l maxload</b></p>
<p>Wait as needed to avoid starting new jobs when the system's load average is not below the specified limit.</p>
<p><b>-i</b></p>
<p>Normally the command is passed the argument at the end of its command line. With this option, any instances of &quot;{}&quot; in the command are replaced with the argument.</p>
<p><b>-n</b></p>
<p>Number of arguments to pass to a command at a time. Default is 1. Incompatible with -i</p> <h2>EXAMPLE</h2>
<p><b>parallel sh -c &quot;echo hi; sleep 2; echo bye&quot; -- 1 2 3</b></p>
<p>This runs three subshells that each print a message, delay, and print another message. If your system has multiple CPUs, parallel will run some of the jobs in parallel, which should be clear from the order the messages are output.</p>
<p><b>parallel -j 3 ufraw -o processed -- *.NEF</b></p>
<p>This runs three ufraw processes at the same time until all of the NEF files have been processed.</p>
<p><b>parallel -j 3 -- ls df &quot;echo hi&quot;</b></p>
<p>This runs three independent commands in parallel.</p> <h2>EXIT STATUS</h2>
<p>Its exit status is the combination of the exit statuses of each command ran, ORed together. (Thus, if any one command exits nonzero, <b>parallel</b> as a whole will exit nonzero.)</p> <h2>NOTES</h2>
<p>All output to stdout and stderr is serialised through a corresponding internal pipe, in order to prevent annoying concurrent output behaviour. Note that serialisation is not done on any other file descriptors and file position based access to a nonstandard file descriptor might have unexpected results.</p> <h2>AUTHOR</h2>
<p>Tollef Fog Heen</p>
