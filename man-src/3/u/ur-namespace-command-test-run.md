---
title: "UR::Namespace::Command::Test::Run(3)"
name: "ur-namespace-command-test-run"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-namespace-command-test-run/"
description: "ur test run – run one or more test scripts"
---

<p>ur test run – run one or more test scripts</p> <h2>SYNOPSIS</h2>
<pre><code> # run everything in a given namespace
 cd my_sandbox/TheNamespace
 ur test run --recurse
 # run only selected tests
 cd my_sandbox/TheNamespace
 ur test run My/Module.t Another/Module.t t/foo.t t/bar.t
 # run only tests which load the TheNamespace::DNA module
 cd my_sandbox/TheNamespace
 ur test run --cover TheNamespace/DNA.pm
 # run only tests which cover the changes you have in Subversion
 cd my_sandbox/TheNamespace
 ur test run --cover-svn-changes
 # run 5 tests in parallel as jobs scheduled via LSF
 cd my_sandbox/TheNamespace
  ur test run --lsf --jobs 5</code></pre><h2>DESCRIPTION</h2>
<p>Runs a test harness around automated test cases, like &quot;make test&quot; in a make-oriented software distrbution, and similar to &quot;prove&quot; run in bulk.</p>
<p>When run w/o parameters, it looks for &quot;t&quot; directory in the current working directory, and runs ALL tests under that directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--recurse</dt> 
<dd> <pre> Run all tests in the current directory, and in sub-directories.  Without
 --recurse, it will first recursively search for directories named 't' under
 the current directory, and then recursively seatch for *.t files under those
 directories.
    </pre> </dd> 
<dt>--long</dt> 
<dd> <pre> Include &quot;long&quot; tests, which are otherwise skipped in test harness execution
    </pre> </dd> 
<dt>-v</dt> 
<dd> <pre> Be verbose, meaning that individual cases will appear instead of just a full-script summary
    </pre> </dd> 
<dt>--cover My/Module.pm</dt> 
<dd> <pre> Looks in a special sqlite database which is updated by the cron which runs tests,
 to find all tests which load My/Module.pm at some point before they exit.  Only
 these tests will be run.
    </pre> <p>* you will still need the --long flag to run long tests.</p> <p>* if you specify tests on the command-line, only tests in both lists will run</p> <p>* this can be specified multiple times</p> </dd> 
<dt>--cover-TOOL-changes</dt> 
<dd> <pre> TOOL can be svn, svk, or cvs.
 The script will run either &quot;svn status&quot;, &quot;svk status&quot;, or &quot;cvs -q up&quot; on a parent
 directory with &quot;GSC&quot; in it, and get all of the changes in your perl_modules trunk.
 It will behave as though those modules were listed as individual --cover options.
    </pre> </dd> 
<dt>--lsf</dt> 
<dd> <pre> Tests should not be run locally, instead they are submitted as jobs to the
 LSF cluster with bsub.
    </pre> </dd> 
<dt>--lsf-params</dt> 
<dd> <pre> Parameters given to bsub when sceduling jobs.  The default is
 &quot;-q short -R select[type==LINUX64]&quot;
    </pre> </dd> 
<dt>--jobs &lt;number&gt;</dt> 
<dd> <pre> This many tests should be run in parallel.  If --lsf is also specified, then
 these parallel tests will be submitted as LSF jobs.
    </pre> </dd>
</dl> <h2>PENDING FEATURES</h2>
<dl> 
<dt>automatic remote execution for tests requiring a distinct hardware platform</dt> 
 
<dt>logging profiling and coverage metrics with each test</dt> 

</dl>
