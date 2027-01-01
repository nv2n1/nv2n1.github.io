---
title: "Test::Inline(3)"
name: "test-inline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-inline/"
description: "Test::Inline – Embed your tests in your code, next to what is being tested"
---

<p>Test::Inline – Embed your tests in your code, next to what is being tested</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>DESCRIPTION</h2>
<p>Embedding tests allows tests to be placed near the code being tested.</p>
<p>This is a nice supplement to the traditional .t files.</p> <h3>How does it work?</h3>
<p>&quot;Test::Inline&quot; lets you write small fragments of general or function-specific testing code, and insert it anywhere you want in your modules, inside a specific tagged POD segment, like the following.</p>

<pre>  =begin testing
  
  # This code assumes we have a cpuinfo file
  ok( -f /proc/cpuinfo, 'Host has a standard /proc/cpuinfo file' );
  
  =end testing
  
  =begin testing label
  
  # Test generation of the &lt;label&gt; HTML tag
  is( My::HTML-&gt;label('foo'),        '&lt;label&gt;foo&lt;/label&gt;',           '-&gt;label(simple) works' );
  is( My::HTML-&gt;label('bar', 'foo'), '&lt;label for=&quot;bar&quot;&gt;foo&lt;/label&gt;', '-&gt;label(for) works'    );
  
  =end testing
</pre>
<p>You can add as many, or as few, of these chunks of tests as you wish. The key condition when writing them is that they should be logically independent of each other. Each chunk of testing code should not die or crash if it is run before or after another chunk.</p>
<p>Using inline2test or another test compiler, you can then transform these chunks in a test script, or an entire tree of modules into a complete set of standard Test::More-based test scripts.</p>
<p>These test scripts can then be executed as normal.</p> <h3>What is Test::Inline good for?</h3>
<p>&quot;Test::Inline&quot; is incredibly useful for doing ad-hoc unit testing.</p>
<p>In any large groups of modules, you can add testing code here, there and everywhere, anywhere you want. The next time the test compiler is run, a new test script will just appear.</p>
<p>This also makes it great for testing assumptions you normally wouldn't bother to write run-time code to test. It ensures that your assumptions about the way Perl does some operation, or about the state of the host, are confirmed at install-time.</p>
<p>If your assumption is ever wrong, it gets picked up at install-time and based on the test failures, you can correct your assumption.</p>
<p>It's also extremely useful for systematically testing self-contained code.</p>
<p>That is, any code which can be independent tested without the need for external systems such as databases, and that has no side-effects on external systems.</p>
<p>All of this code, written by multiple people, can then have one single set of test files generated. You can check all the bits and pieces of a large API, or anything you like, in fine detail.</p>
<p>Test::Inline also introduces the concept of unit-tested documentation.</p>
<p>Not only can your code be tested, but if you have a FAQ or some other pure documentation module, you can validate that the documentation is correct for the version of the module installed.</p>
<p>If the module ever changes to break the documentation, you can catch it and correct the documentation.</p> <h3>What is Test::Inline bad for?</h3>
<p>&quot;Test::Inline&quot; is <b>not</b> a complete testing solution, and there are several types of testing you probably DON'T want to use it for.</p>
<ul> <li>Static testing across the entire codebase</li> <li>Functional testing</li> <li>Tests with side-effects such as those that might change a testing database</li>
</ul> <h3>Getting Started</h3>
<p>Because Test::Inline creates test scripts with file names that <b>don't</b> start with a number (for ordering purposes), the first step is to create your normal test scripts using file names in the CPAN style of <i>01_compile.t</i>, <i>02_main.t</i>, <i>03_foobar.t</i>, and so on.</p>
<p>You can then add your testing fragments wherever you like throughout your code, and use the <i>inline2test</i> script to generate the test scripts for the inline tests. By default the test scripts will be named after the packages/classes that the test fragments are found in.</p>
<p>Tests for Class::Name will end up in the file &quot;class_name.t&quot;.</p>
<p>These test files sit quite happily alongside your number test scripts.</p>
<p>When you run the test suite as you normally would, the inline scripts will be run after the numbered tests.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $Tests = Test::Inline-&gt;new(
      verbose  =&gt; 1,
      readonly =&gt; 1,
      output   =&gt; 'auto',
      manifest =&gt; 'auto/manifest',
  );
</pre>
<p>The &quot;new&quot; constructor creates a new test generation framework. Once the constructor has been used to create the generator, the &quot;add_class&quot; method can be used to specify classes, or class heirachies, to generate tests for.</p>
<p><b>verbose</b> - The &quot;verbose&quot; option causes the generator to write state and debugging information to STDOUT as it runs.</p>
<p><b>manifest</b> - The &quot;manifest&quot; option, if provided, will cause a manifest file to be created and written to disk. The manifest file contains a list of all the test files generated, but listed in the preferred order they should be processed to best satisfy the class-level dependency of the tests.</p>
<p><b>check_count</b> - The &quot;check_count&quot; value controls how strictly the test script will watch the number of tests that have been executed.</p>
<p>When set to false, the script does no count checking other than the standard total count for scripts (where all section counts are known)</p>
<p>When set to 1 (the default), &quot;Test::Inline&quot; does smart count checking, doing section-by-section checking for known-count sections <b>only</b> when the total for the entire script is not known.</p>
<p>When set to 2 or higher, &quot;Test::Inline&quot; does full count checking, doing section-by-section checking for every section with a known number of tests.</p>
<p><b>file_content</b> - The &quot;file_content&quot; option should be provided as a CODE reference, which will be passed as arguments the &quot;Test::Inline&quot; object, and a single Test::Inline::Script object, and should return a string containing the contents of the resulting test file. This will be written to the &quot;OutputHandler&quot;.</p>
<p><b>output</b> - The &quot;output&quot; option provides the location of the directory where the tests will be written to. It should both already exist, and be writable. If using a custom &quot;OutputHandler&quot;, the value of &quot;output&quot; should refer to the location <b>within the OutputHandler</b> that the files will be written to.</p>
<p><b>readonly</b> - The &quot;readonly&quot; option, if provided, indicates that any generated test files should be created (or set when updated) with read-only permissions, to prevent accidentally adding to or editing the test scripts directly (instead of via the classes).</p>
<p>This option is currently disabled by default, by may be enabled by default in a future release, so if you do NOT want your tests being created as read-only, you should explicitly set this option to false.</p>
<p><b>InputHandler</b> - The &quot;InputHandler&quot; option, if provided, supplies an alternative &quot;FileHandler&quot; from which source modules are retrieved.</p>
<p><b>OuputHandler</b> - The &quot;OutputHandler&quot; option, if provided, supplies an alternative &quot;FileHandler&quot; to which the resulting test scripts are written.</p>
<p>Returns a new &quot;Test::Inline&quot; object on success.</p>
<p>Returns &quot;undef&quot; if there is a problem with one of the options.</p> <h3>exception</h3>
<p>The &quot;exception&quot; method returns a flag which indicates whether error will be returned via exceptions.</p> <h3>InputHandler</h3>
<p>The &quot;InputHandler&quot; method returns the file handler object that will be used to find and load the source code.</p> <h3>ExtractHandler</h3>
<p>The &quot;ExtractHandler&quot; accessor returns the object that will be used to extract the test sections from the source code.</p> <h3>ContentHandler</h3>
<p>The &quot;ContentHandler&quot; accessor return the script content generation handler.</p> <h3>OutputHandler</h3>
<p>The &quot;OutputHandler&quot; accessor returns the file handler object that the generated test scripts will be written to.</p> <h3>add $file, $directory, \$source, $Handle</h3>
<p>The &quot;add&quot; method is a parameter-sensitive method for adding something to the build schedule.</p>
<p>It takes as argument a file path, a directory path, a reference to a SCALAR containing perl code, or an IO::Handle (or subclass) object. It will retrieve code from the parameter as appropriate, parse it, and create zero or more Test::Inline::Script objects representing the test scripts that will be generated for that source code.</p>
<p>Returns the number of test scripts added, which could be zero, or &quot;undef&quot; on error.</p> <h3>add_class</h3>
<pre>  $Tests-&gt;add_class( 'Foo::Bar' );
  $Tests-&gt;add_class( 'Foo::Bar', recursive =&gt; 1 );
</pre>
<p>The &quot;add_class&quot; method adds a class to the list of those to have their tests generated. Optionally, the &quot;recursive&quot; option can be provided to add not just the class you provide, but all classes below it as well.</p>
<p>Returns the number of classes found with inline tests, and added, including 0 if no classes with tests are found. Returns &quot;undef&quot; if an error occurs while adding the class or it's children.</p> <h3>add_all</h3>
<p>The &quot;add_all&quot; method will search the &quot;InputHandler&quot; for all *.pm files, and add them to the generation set.</p>
<p>Returns the total number of test scripts added, which may be zero, or &quot;undef&quot; on error.</p> <h3>classes</h3>
<p>The &quot;classes&quot; method returns a list of the names of all the classes that have been added to the &quot;Test::Inline&quot; object, or the null list &quot;()&quot; if nothing has been added.</p> <h3>class</h3>
<p>For a given class name, fetches the Test::Inline::Script object for that class, if it has been added to the &quot;Test::Inline&quot; object. Returns &quot;undef&quot; if the class has not been added to the &quot;Test::Inline&quot; object.</p> <h3>filenames</h3>
<p>For all of the classes added, the &quot;filenames&quot; method generates a map of the filenames that the test files for the various classes should be written to.</p>
<p>Returns a reference to a hash with the classes as keys, and filenames as values.</p>
<p>Returns 0 if there are no files to write.</p>
<p>Returns &quot;undef&quot; on error.</p> <h3>schedule</h3>
<p>While the &quot;filenames&quot; method generates a map of the files for the various classes, the &quot;schedule&quot; returns the list of file names in the order in which they should actually be executed.</p>
<p>Returns a reference to an array containing the file names as strings.</p>
<p>Returns 0 if there are no files to write.</p>
<p>Returns &quot;undef&quot; on error.</p> <h3>manifest</h3>
<p>The &quot;manifest&quot; generates the contents of the manifest file, if it is both wanted and needed.</p>
<p>Returns the contents of the manifest file as a normal string, false if it is either not wanted or needed, or &quot;undef&quot; on error.</p> <h3>save</h3>
<pre>  $Tests-&gt;save;
</pre>
<p>The &quot;save&quot; method generates the test files for all classes, and saves them to the &quot;output&quot; directory.</p>
<p>Returns the number of test files generated. Returns &quot;undef&quot; on error.</p> <h2>TO DO</h2>
<p>- Add support for &quot;example&quot; sections</p>
<p>- Add support for &quot;=for&quot; sections</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thank you to Phase N (&lt;http://phase-n.com/&gt;) for permitting the open sourcing and release of this distribution.</p> <h2>BUGS</h2>
<p>The &quot;Extended =begin&quot; syntax used for non-trivial sections is not formalised as part of the POD spec yet, although it is on the track to being included.</p>
<p>While simple '=begin testing' sections are fine and will pass POD testing, extended begin sections may cause POD errors.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Kennedy &lt;adam@ali.as&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
