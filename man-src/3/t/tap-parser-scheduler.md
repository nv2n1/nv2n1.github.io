---
title: "TAP::Parser::Scheduler(3)"
name: "tap-parser-scheduler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-scheduler/"
description: "TAP::Parser::Scheduler – Schedule tests during parallel testing"
---

<p>TAP::Parser::Scheduler – Schedule tests during parallel testing</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    use TAP::Parser::Scheduler;</code></pre> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>    my $sched = TAP::Parser::Scheduler-&gt;new(tests =&gt; \@tests);
    my $sched = TAP::Parser::Scheduler-&gt;new(
        tests =&gt; [ ['t/test_name.t','Test Description'], ... ],
        rules =&gt; \%rules,
    );
</pre>
<p>Given 'tests' and optional 'rules' as input, returns a new &quot;TAP::Parser::Scheduler&quot; object. Each member of @tests should be either a a test file name, or a two element arrayref, where the first element is a test file name, and the second element is a test description. By default, we'll use the test name as the description.</p>
<p>The optional &quot;rules&quot; attribute provides direction on which tests should be run in parallel and which should be run sequentially. If no rule data structure is provided, a default data structure is used which makes every test eligible to be run in parallel:</p>

<pre>    { par =&gt; '**' },
</pre>
<p>The rules data structure is documented more in the next section.</p> <h3>Rules data structure</h3>
<p>The &quot;&quot;rules&quot;&quot; data structure is the the heart of the scheduler. It allows you to express simple rules like &quot;run all tests in sequence&quot; or &quot;run all tests in parallel except these five tests.&quot;. However, the rules structure also supports glob-style pattern matching and recursive definitions, so you can also express arbitarily complicated patterns.</p>
<p>The rule must only have one top level key: either 'par' for &quot;parallel&quot; or 'seq' for &quot;sequence&quot;.</p>
<p>Values must be either strings with possible glob-style matching, or arrayrefs of strings or hashrefs which follow this pattern recursively.</p>
<p>Every element in an arrayref directly below a 'par' key is eligible to be run in parallel, while vavalues directly below a 'seq' key must be run in sequence.</p>
<p><i>Rules examples</i></p>
<p>Here are some examples:</p>

<pre>    # All tests be run in parallel (the default rule)
    { par =&gt; '**' },
    # Run all tests in sequence, except those starting with &quot;p&quot;
    { par =&gt; 't/p*.t' },
    # Run all tests in parallel, except those starting with &quot;p&quot;
    {
        seq =&gt; [
                  { seq =&gt; 't/p*.t' },
                  { par =&gt; '**'     },
               ],
    }
    # Run some  startup tests in sequence, then some parallel tests then some
    # teardown tests in sequence.
    {
        seq =&gt; [
            { seq =&gt; 't/startup/*.t' },
            { par =&gt; ['t/a/*.t','t/b/*.t','t/c/*.t'], }
            { seq =&gt; 't/shutdown/*.t' },
        ],
    },
</pre>
<p><i>Rules resolution</i></p>
<ul> <li>By default, all tests are eligible to be run in parallel. Specifying any of your own rules removes this one.</li> <li>&quot;First match wins&quot;. The first rule that matches a test will be the one that applies.</li> <li>Any test which does not match a rule will be run in sequence at the end of the run.</li> <li>The existence of a rule does not imply selecting a test. You must still specify the tests to run.</li> <li>Specifying a rule to allow tests to run in parallel does not make the run in parallel. You still need specify the number of parallel &quot;jobs&quot; in your Harness object.</li>
</ul>
<p><i>Glob-style pattern matching for rules</i></p>
<p>We implement our own glob-style pattern matching. Here are the patterns it supports:</p>

<pre>    ** is any number of characters, including /, within a pathname
    * is zero or more characters within a filename/directory name
    ? is exactly one character within a filename/directory name
    {foo,bar,baz} is any of foo, bar or baz.
    \ is an escape character
</pre> <h3>Instance Methods</h3>
<p><i>&quot;get_all&quot;</i><i></i></p>
<p>Get a list of all remaining tests.</p>
<p><i>&quot;get_job&quot;</i><i></i></p>
<p>Return the next available job as TAP::Parser::Scheduler::Job object or &quot;undef&quot; if none are available. Returns a TAP::Parser::Scheduler::Spinner if the scheduler still has pending jobs but none are available to run right now.</p>
<p><i>&quot;as_string&quot;</i><i></i></p>
<p>Return a human readable representation of the scheduling tree. For example:</p>

<pre>    my @tests = (qw{
        t/startup/foo.t 
        t/shutdown/foo.t
    
        t/a/foo.t t/b/foo.t t/c/foo.t t/d/foo.t
    });
    my $sched = TAP::Parser::Scheduler-&gt;new(
        tests =&gt; \@tests,
        rules =&gt; {
            seq =&gt; [
                { seq =&gt; 't/startup/*.t' },
                { par =&gt; ['t/a/*.t','t/b/*.t','t/c/*.t'] },
                { seq =&gt; 't/shutdown/*.t' },
            ],
        },
    );
</pre>
<p>Produces:</p>

<pre>    par:
      seq:
        par:
          seq:
            par:
              seq:
                't/startup/foo.t'
            par:
              seq:
                't/a/foo.t'
              seq:
                't/b/foo.t'
              seq:
                't/c/foo.t'
            par:
              seq:
                't/shutdown/foo.t'
        't/d/foo.t'
</pre>
