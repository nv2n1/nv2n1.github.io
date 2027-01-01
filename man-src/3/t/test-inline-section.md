---
title: "Test::Inline::Section(3)"
name: "test-inline-section"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-inline-section/"
description: "Test::Inline::Section – Implements a section of tests"
---

<p>Test::Inline::Section – Implements a section of tests</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>DESCRIPTION</h2>
<p>This class implements a single section of tests. That is, a section of POD beginning with &quot;=begin test&quot; or &quot;=begin testing&quot;.</p> <h3>Types of Sections</h3>
<p>There are two types of code sections. The first, beginning with &quot;=begin testing ...&quot;, contains a set of tests and other code to be executed at any time (within a set of specifyable constraints). The second, labelled &quot;=begin testing SETUP&quot;, contains code to be executed at the beginning of the test script, before any of the other sections are executed. This allows any needed variables or environment to be set up before the tests are run. You can have more than one setup section, and they will be written to the test file in order of appearance.</p> <h3>Test Section Header Syntax</h3>
<p>Some examples of the different types of test headers are as follows.</p>

<pre>  # Normal anonymous test
  =begin testing
  
  ok( $foo == $bar, 'This is a test' );
  
  =end testing
  
  # A named test. Also provides the number of tests to run.
  # Any test section can specify the number of tests.
  =begin testing my_method 1
  
  ok( $foo-&gt;my_method, '-&gt;my_method returns true' );
  
  =end testing
  
  # A named test with pre-requisites.
  # Note that ONLY named tests can have pre-requisites
  =begin testing this after my_method foo bar other_method Other::Class
  
  ok( $foo-&gt;this, '-&gt;this returns true' );
  
  =end testing
</pre>
<p>The first example shows a normal anonymous test. All anonymous test sections are considered low priority, and we be run, in order of appearance, AFTER all named tests have been run.</p>
<p>Any and all arguments used after &quot;testing&quot; must be in the form of simple space separated words. The first word is considered the &quot;name&quot; of the test. The intended use for these is generally to create one named test section for each function or method, but you can name them as you please. Test names <b>must</b> be unique, and <b>are</b> case sensitive.</p>
<p>After the name, you can provide the word &quot;after&quot; and provide a list of other named tests that must be completed first in order to run this test. This is provided so that when errors are encounted, they are probably the result of this method or set of tests, and not in some other method that this one relies on. It makes debugging a lot easier. The word after is only a keyword when after the test name, so you can use a test name of after as well. The following are both legal</p>

<pre>  =begin testing after after that
  =begin testing this after after
</pre>
<p>The easiest and recommended way of labeling the tests is simple to name all tests after their methods, and put as a pre-requisite any other methods that the method you are testing calls. Test::Inline will take care of writing the tests to the test script in the correct order. Please note you can NOT define circular relationships in the prerequisites, or an error will occur.</p>
<p>If a number is provided as the last value, it will be taken to mean the number of actual tests that will occur during the test section. While preparing to write the test files, the processor will try to use these to try to determine the number of files to write. If ALL test sections to be written to a particular file have a test count, then the script will use the total of these as a basic for providing Test::More with a plan.</p>
<p>If ANY test sections to be written to a file do not have a test count, the test file with use &quot;no_plan&quot;.</p>
<p>Finally, Test::Inline will try to be forgiving in it's parsing of the tests. any missing prerequisites will be ignored. Also, as long as it does not break a prerequisite, all named tests will be attempted to be run in their order of appearance.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $Section = Test::Inline::Section-&gt;new( $pod );
</pre>
<p>The &quot;new&quot; constructor takes a string of POD, which must be a single section of relevant pod ( preferably produced by Test::Inline::ExtractHandler ), and creates a new section object for it.</p>
<p>Returns a new &quot;Test::Inline::Section&quot; object if passed POD in the form &quot;=begin testing ...&quot;. Returns &quot;undef&quot; on error.</p> <h3>parse</h3>
<pre>  my $SectionList = Test::Inline::Section( @elements );
</pre>
<p>Since version 1.50 Test::Inline has been extracting package statements so that as the sections are extracted, we can determine which sections belong to which packages, and separate them accordingly.</p>
<p>The &quot;parse&quot; method takes <b>all</b> of the elements from a file, and returns all of the Sections. By doing it here, we can track the package context and set it in the Sections.</p> <h3>setup</h3>
<pre>  my $run_first = $Section-&gt;setup;
</pre>
<p>The &quot;setup&quot; accessor indicates that this section is a &quot;setup&quot; section, to be run at the beginning of the generated test script.</p>
<p>Returns true if this is a setup section, false otherwise.</p> <h3>example</h3>
<pre>  my $just_compile = $Section-&gt;example;
</pre>
<p>The &quot;example&quot; accessor indicates that this section is an &quot;example&quot; section, to be compile-tested instead of run.</p>
<p>Returns true if this is an example section, false otherwise.</p> <h3>context</h3>
<p>The &quot;context&quot; method returns the package context of the unit test section, or false if the unit test section appeared out of context.</p> <h3>name</h3>
<p>The &quot;name&quot; method returns the name of the test section, or false if the test if anonymous.</p> <h3>tests</h3>
<p>The &quot;tests&quot; method returns the number of Test::Builder-compatible tests that will run within the test section. Returns &quot;undef&quot; if the number of tests is unknown.</p> <h3>begin</h3>
<p>For use mainly in debugging, the &quot;begin&quot; method returns the literal string of the begin line/paragraph.</p> <h3>anonymous</h3>
<pre>  my $is_anonymous = $Section-&gt;anonymous;
</pre>
<p>The &quot;anonymous&quot; method returns true if the test section is an unnamed anonymous section, or false if it is a named section or a setup section.</p> <h3>after</h3>
<pre>  my @names = $Section-&gt;after;
</pre>
<p>The &quot;after&quot; method returns the list of other named tests that this test section says it should be run after.</p>
<p>Returns a list of test name, or the null list &quot;()&quot; if the test does not have to run after any other named tests.</p> <h3>classes</h3>
<pre>  my @classes = $Section-&gt;classes;
</pre>
<p>The &quot;classes&quot; method returns the list of test classes that the test depends on, and should be run before the tests. These values are used to determine the set of class-level dependencies for the entire test file.</p>
<p>Returns a list of class names, or the null list &quot;()&quot; if the test does not have any class-level dependencies.</p> <h3>content</h3>
<pre>  my $code = $Section-&gt;content;
</pre>
<p>The &quot;content&quot; method returns the actual testing code contents of the section, with the leading &quot;=begin&quot; and trailing &quot;=end&quot; removed.</p>
<p>Returns a string containing the code, or the null string &quot;&quot; if the section was empty.</p> <h2>SUPPORT</h2>
<p>See the main SUPPORT section.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
