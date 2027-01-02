---
title: "Fennec::Manual::CustomFennec(3)"
name: "fennec-manual-customfennec"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fennec-manual-customfennec/"
description: "Fennec::Manual::CustomFennec – Customizing Fennec for you project."
---

<p>Fennec::Manual::CustomFennec – Customizing Fennec for you project.</p> <h2>DESCRIPTION</h2>
<p>Fennec automatically loads several utilities for you. In addition it assumes you want to use Test::Builder. Subclassing Fennec will let you specify exactly what utilities you want, and what collector to use. This way you can use your subclass in each test file instead of copying &quot;use Fennec ( YOUR CONFIG OPTIONS )&quot; into each file.</p> <h2>FENNEC SUBCLASS</h2>
<p>You can subclass Fennec and override the defaults sub to your specification. The defaults sub should return a list of Fennec import argument key-pairs.</p>
<p>My/Fennec.pm <br/> use strict; <br/> use warnings;</p>

<pre>    use base 'Fennec';
    sub defaults {
        my $class = shift;
        my %params = $class-&gt;SUPER::defaults;
        # Add a new autoloading utility with import arguments.
        push @{ $params-&gt;{utils} } =&gt; 'My::Util';
        $params-&gt;{'My::Util'} = [ 'util' =&gt; 'args' ];
        # Default number of concurrent procs for the test to use.
        $params-&gt;{parallel} = 3;
        return %params;
    }
    sub after_import {
        my $class = shift;
        my ($info) = @_;
        # $info is a hashref with the importer, runner, and importer meta
        # object, and some other fun things.
        # Example of adding cases to any Fennec test that uses this subclass:
        # The first arg to add case should be an array matching the return of
        # caller. The idea is to give us the start and end line, as well as
        # file name where the case is defined. normally the exports from
        # Test::Workflow provide that for you, but at this low-level we need to
        # provide it ourselfs. Since we define the subs here, we give current
        # line/file. Use the importer for package name.
        $info-&gt;{layer}-&gt;add_case([$info-&gt;{importer}, __FILE__, __LINE__], case_a =&gt; sub { $main::CASE_A = 1 });
        $info-&gt;{layer}-&gt;add_case([$info-&gt;{importer}, __FILE__, __LINE__], case_b =&gt; sub { $main::CASE_B = 1 });
    }
    1;
</pre> <h2>CUSTOM COLLECTOR</h2>
<p>The collector is responsible for 2 jobs: 1) In the parent process it is responsible for gathering all test results from the child processes. 2) In the child processes it is responsible for sending results to the parent process.</p>
<p>If TAP is not your thing, or you want to use Fennec with existing tests that do not use Test::Builder, you can create a custom collector to work for you.</p>
<p>Documentation for a custom Collector can be found in the Fennec::Collector POD.</p> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Chad Granum</p>
<p>Fennec is free software; Standard perl license (GPL and Artistic).</p>
<p>Fennec is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
