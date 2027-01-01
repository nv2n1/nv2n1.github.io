---
title: "Test::Inline::Script(3)"
name: "test-inline-script"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-inline-script/"
description: "Test::Inline::Script – Generate the test file for a single source file"
---

<p>Test::Inline::Script – Generate the test file for a single source file</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>DESCRIPTION</h2>
<p>This class is where the heavy lifting happens to actually generating a test file takes place. Given a source filename, this modules will load it, parse out the relevant bits, put them into order based on the tags, and then merge them into a test file.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $File = Test::Inline::Script-&gt;new( $class, \@sections, $check_count );
</pre>
<p>The &quot;new&quot; constructor takes a class name, set of Section objects and an optional &quot;check_count&quot; flag.</p>
<p>Returns a Test::Inline::Script object on success. Returns &quot;undef&quot; on error.</p> <h3>class</h3>
<p>Returns the class that the test file will test</p> <h3>filename</h3>
<pre>  my $filename = $File-&gt;filename;
</pre>
<p>The &quot;filename&quot; method returns the name of the output file that the tests should be written to. For example, the class &quot;Foo::Bar&quot; would have the filename value &quot;foo_bar.t&quot;.</p> <h3>config</h3>
<pre>  my $config = $File-&gt;config;
</pre>
<p>The &quot;config&quot; method returns the config object for the file, assuming that it has one. If more than one are found, the first will be used, and any additional config sections discarded.</p>
<p>Returns a Test::Inline::Config object on success, or false if the file does not contain a config section.</p> <h3>setup</h3>
<pre>  my @setup = $File-&gt;setup;
</pre>
<p>The &quot;setup&quot; method returns the setup sections from the file, in the same order as in the file.</p>
<p>Returns a list of setup Test::Inline::Section objects, the null array &quot;()&quot; if the file does not contain any setup objects.</p> <h3>sections</h3>
<pre>  my @sections = $File-&gt;sections;
</pre>
<p>The &quot;sections&quot; method returns all normal sections from the file, in the same order as in the file. This may not be the order they will be written to the test file, for that you should see the &quot;sorted&quot; method.</p>
<p>Returns a list of Test::Inline::Section objects, or the null array &quot;()&quot; if the file does not contain any non-setup sections.</p> <h3>sorted</h3>
<p>The &quot;sorted&quot; method returns all normal sections from the file, in an order that satisfies any dependencies in the sections.</p>
<p>Returns a reference to an array of Test::Inline::Section objects, 0 if the file does not contain any non-setup sections, or &quot;undef&quot; on error.</p> <h3>tests</h3>
<p>If the number of tests for all of the sections within the file are known, then the number of tests for the entire file can also be determined.</p>
<p>The &quot;tests&quot; method determines if the number of tests can be known, and if so, calculates and returns the number of tests. Returns false if the number of tests is not known.</p> <h3>merged_content</h3>
<p>The &quot;merged_content&quot; method generates and returns the merged contents of all the sections in the file, including the setup sections at the beginning. The method does not return the entire file, merely the part contained in the sections. For the full file contents, see the &quot;file_content&quot; method.</p>
<p>Returns a string containing the merged section content on success, false if there is no content, despite the existence of sections ( which would have been empty ), or &quot;undef&quot; on error.</p> <h2>SUPPORT</h2>
<p>See the main SUPPORT section.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
