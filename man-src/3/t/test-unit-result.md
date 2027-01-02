---
title: "Test::Unit::Result(3)"
name: "test-unit-result"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-unit-result/"
description: "Test::Unit::Result – unit testing framework helper class"
---

<p>Test::Unit::Result – unit testing framework helper class</p> <h2>SYNOPSIS</h2>
<pre><code>This class is not intended to be used directly</code></pre><h2>DESCRIPTION</h2>
<p>This class is used by the framework to record the results of tests, which will throw an instance of a subclass of Test::Unit::Exception in case of errors or failures.</p>
<p>To achieve this, this class gets called with a test case as argument. It will call this test case's run method back and catch any exceptions thrown.</p>
<p>It could be argued that Test::Unit::Result is the heart of the PerlUnit framework, since TestCase classes vary, and you can use one of several Test::Unit::TestRunners, but we always gather the results in a Test::Unit::Result object.</p>
<p>This is the quintessential call tree of the communication needed to record the results of a given test:</p>

<pre>    $aTestCase-&gt;run() {
        # creates result
        $aTestResult-&gt;run($aTestCase) {
            # catches exception and records it
            $aTestCase-&gt;run_bare() {
                # runs test method inside eval
                $aTestCase-&gt;run_test() {
                    # calls method $aTestCase-&gt;name()
                    # and propagates exception
                    # method will call Assert::assert()
                    # to cause failure if test fails on
                    # test assertion
                    # it finds this because $aTestCase is-a Assert
                }
            }
        }
    }
</pre>
<p>Note too that, in the presence of Test::Unit::TestSuites, this call tree can get a little more convoluted, but if you bear the above in mind it should be apparent what's going on.</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2000-2002, 2005 the PerlUnit Development Team (see Test::Unit or the <i>AUTHORS</i> file included in this distribution).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<ul> <li>Test::Unit::Assert</li> <li>Test::Unit::TestCase</li> <li>Test::Unit::Exception</li>
</ul>
