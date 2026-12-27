---
title: "Test2::Tools::Spec(3)"
name: "test2-tools-spec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-spec/"
description: "Test2::Tools::Spec – RSPEC implementation on top of Test2::Workflow"
---

<p>Test2::Tools::Spec – RSPEC implementation on top of Test2::Workflow</p> <h2>DESCRIPTION</h2>
<p>This uses Test2::Workflow to implement an RSPEC variant. This variant supports isolation and/or concurrency via forking or threads.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Bundle::Extended;
    use Test2::Tools::Spec;
    describe foo =&gt; sub {
        before_all  once =&gt; sub { ... };
        before_each many =&gt; sub { ... };
        after_all  once =&gt; sub { ... };
        after_each many =&gt; sub { ... };
        case condition_a =&gt; sub { ... };
        case condition_b =&gt; sub { ... };
        tests foo =&gt; sub { ... };
        tests bar =&gt; sub { ... };
    };
    done_testing;</code></pre><h2>EXPORTS</h2>
<p>All of these use the same argument pattern. The first argument must always be a name for the block. The last argument must always be a code reference. Optionally a configuration hash can be inserted between the name and the code reference.</p>

<pre>    FUNCTION &quot;name&quot; =&gt; sub { ... };
    FUNCTION &quot;name&quot; =&gt; {...}, sub { ... };
</pre>
<dl> 
<dt>NAME</dt> 
<dd>The first argument to a Test2::Tools::Spec function MUST be a name. The name does not need to be unique.</dd> 
<dt>PARAMS</dt> 
<dd>This argument is optional. If present this should be a hashref. <p>Here are the valid keys for the hashref:</p> </dd>
</dl> <dl> 
<dt>flat =&gt; $bool</dt> 
<dd>If this is set to true then the block will not render as a subtest, instead the events will be inline with the parent subtest (or main test).</dd> 
<dt>async =&gt; $bool</dt> 
<dd>Set this to true to mark a block as being capable of running concurrently with other test blocks. This does not mean the block WILL be run concurrently, just that it can be.</dd> 
<dt>iso =&gt; $bool</dt> 
<dd>Set this to true if the block MUST be run in isolation. If this is true then the block will run in its own forked process. <p>These tests will be skipped on any platform that does not have true forking, or working/enabled threads.</p> <p>Threads will ONLY be used if the T2_WORKFLOW_USE_THREADS env var is set. Thread tests are only run if the T2_DO_THREAD_TESTS env var is set.</p> </dd> 
<dt>todo =&gt; $reason</dt> 
<dd>Use this to mark an entire block as TODO.</dd> 
<dt>skip =&gt; $reason</dt> 
<dd>Use this to prevent a block from running at all.</dd>
</dl> 
<dl> 
<dt>CODEREF</dt> 
<dd>This argument is required. This should be a code reference that will run some assertions.</dd>
</dl> <h3>ESSENTIALS</h3>
<dl> 
<dt>tests NAME =&gt; sub { ... }</dt> 
 
<dt>tests NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>tests($NAME, \%PARAMS, \&amp;CODE)</dt> 
 
<dt>it NAME =&gt; sub { ... }</dt> 
 
<dt>it NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>it($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>This defines a test block. Test blocks are essentially subtests. All test blocks will be run, and are expected to produce events. Test blocks can run multiple times if the case() function is also used. <p>it() is an alias to tests().</p> <p>These ARE NOT inherited by nested describe blocks.</p> </dd> 
<dt>case NAME =&gt; sub { ... }</dt> 
 
<dt>case NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>case($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>This lets you specify multiple conditions in which the test blocks should be run. Every test block within the same group (&quot;describe&quot;) will be run once per case. <p>These ARE NOT inherited by nested describe blocks, but nested describe blocks will be executed once per case.</p> </dd> 
<dt>before_each NAME =&gt; sub { ... }</dt> 
 
<dt>before_each NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>before_each($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Specify a codeblock that should be run multiple times, once before each tests() block is run. These will run AFTER case() blocks but before tests() blocks. <p>These ARE inherited by nested describe blocks.</p> </dd> 
<dt>before_case NAME =&gt; sub { ... }</dt> 
 
<dt>before_case NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>before_case($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Same as before_each(), except these blocks run BEFORE case() blocks. <p>These ARE NOT inherited by nested describe blocks.</p> </dd> 
<dt>before_all NAME =&gt; sub { ... }</dt> 
 
<dt>before_all NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>before_all($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Specify a codeblock that should be run once, before all the test blocks run. <p>These ARE NOT inherited by nested describe blocks.</p> </dd> 
<dt>around_each NAME =&gt; sub { ... }</dt> 
 
<dt>around_each NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>around_each($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Specify a codeblock that should wrap around each test block. These blocks are run AFTER case blocks, but before test blocks.  <pre>    around_each wrapit =&gt; sub {
        my $cont = shift;
        local %ENV = ( ... );
        $cont-&gt;();
        ...
    };
    </pre> <p>The first argument to the codeblock will be a callback that MUST be called somewhere inside the sub in order for nested items to run.</p> <p>These ARE inherited by nested describe blocks.</p> </dd> 
<dt>around_case NAME =&gt; sub { ... }</dt> 
 
<dt>around_case NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>around_case($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Same as &quot;around_each&quot; except these run BEFORE case blocks. <p>These ARE NOT inherited by nested describe blocks.</p> </dd> 
<dt>around_all NAME =&gt; sub { ... }</dt> 
 
<dt>around_all NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>around_all($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Same as &quot;around_each&quot; except that it only runs once to wrap ALL test blocks. <p>These ARE NOT inherited by nested describe blocks.</p> </dd> 
<dt>after_each NAME =&gt; sub { ... }</dt> 
 
<dt>after_each NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>after_each($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Same as &quot;before_each&quot; except it runs right after each test block. <p>These ARE inherited by nested describe blocks.</p> </dd> 
<dt>after_case NAME =&gt; sub { ... }</dt> 
 
<dt>after_case NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>after_case($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Same as &quot;after_each&quot; except it runs right after the case block, and before the test block. <p>These ARE NOT inherited by nested describe blocks.</p> </dd> 
<dt>after_all NAME =&gt; sub { ... }</dt> 
 
<dt>after_all NAME =&gt; \%params, sub { ... }</dt> 
 
<dt>after_all($NAME, \%PARAMS, \&amp;CODE)</dt> 
<dd>Same as &quot;before_all&quot; except it runs after all test blocks have been run. <p>These ARE NOT inherited by nested describe blocks.</p> </dd>
</dl> <h3>SHORTCUTS</h3>
<p>These are shortcuts. Each of these is the same as tests() except some parameters are added for you.</p>
<p>These are NOT exported by default/.</p>
<dl> 
<dt>mini NAME =&gt; sub { ... }</dt> 
<dd>Same as:  <pre>    tests NAME =&gt; { flat =&gt; 1 }, sub { ... }
    </pre> </dd> 
<dt>iso NAME =&gt; sub { ... }</dt> 
<dd>Same as:  <pre>    tests NAME =&gt; { iso =&gt; 1 }, sub { ... }
    </pre> </dd> 
<dt>miso NAME =&gt; sub { ... }</dt> 
<dd>Same as:  <pre>    tests NAME =&gt; { mini =&gt; 1, iso =&gt; 1 }, sub { ... }
    </pre> </dd> 
<dt>async NAME =&gt; sub { ... }</dt> 
<dd>Same as:  <pre>    tests NAME =&gt; { async =&gt; 1 }, sub { ... }
    </pre> <p><b>Note:</b> This conflicts with the async() exported from threads. Don't import both.</p> </dd> 
<dt>masync NAME =&gt; sub { ... }</dt> 
<dd>Same as:  <pre>    tests NAME =&gt; { minit =&gt; 1, async =&gt; 1 }, sub { ... }
    </pre> </dd>
</dl> <h3>CUSTOM ATTRIBUTE DEFAULTS</h3>
<p>Sometimes you want to apply default attributes to all tests() or case() blocks. This can be done, and is lexical to your describe or package root!</p>

<pre>    use Test2::Bundle::Extended;
    use Test2::Tools::Spec ':ALL';
    # All 'tests' blocks after this declaration will have C&lt;&lt;iso =&gt; 1&gt;&gt; by default
    spec_defaults tests =&gt; (iso =&gt; 1);
    tests foo =&gt; sub { ... }; # isolated
    tests foo, {iso =&gt; 0}, sub { ... }; # Not isolated
    spec_defaults tests =&gt; (iso =&gt; 0); # Turn it off again
</pre>
<p>Defaults are inherited by nested describe blocks. You can also override the defaults for the scope of the describe:</p>

<pre>    spec_defaults tests =&gt; (iso =&gt; 1);
    describe foo =&gt; sub {
        spec_defaults tests =&gt; (async =&gt; 1); # Scoped to this describe and any child describes
        tests bar =&gt; sub { ... }; # both iso and async
    };
    tests baz =&gt; sub { ... }; # Just iso, no async.
</pre>
<p>You can apply defaults to any type of blocks:</p>

<pre>    spec_defaults case =&gt; (iso =&gt; 1); # All cases are 'iso';
</pre>
<p>Defaults are not inherited when a builder's return is captured.</p>

<pre>    spec_defaults tests =&gt; (iso =&gt; 1);
    # Note we are not calling this in void context, that is the key here.
    my $d = describe foo =&gt; {
        tests bar =&gt; sub { ... }; # Not iso
    };
</pre> <h2>EXECUTION ORDER</h2>
<p>As each function is encountered it executes, just like any other function. The describe() function will immediately execute the codeblock it is given. All other functions will stash their codeblocks to be run later. When done_testing() is run the workflow will be compiled, at which point all other blocks will run.</p>
<p>Here is an overview of the order in which blocks get called once compiled (at done_testing()).</p>

<pre>    before_all
        for-each-case {
            before_case
                case
            after_case
            # AND/OR nested describes
            before_each
                tests
            after_each
        }
    after_all
</pre> <h2>SOURCE</h2>
<p>The source code repository for Test2-Workflow can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
