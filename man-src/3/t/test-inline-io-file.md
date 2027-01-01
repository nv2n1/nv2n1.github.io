---
title: "Test::Inline::IO::File(3)"
name: "test-inline-io-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-inline-io-file/"
description: "Test::Inline::IO::File – Test::Inline Local Filesystem IO Handler"
---

<p>Test::Inline::IO::File – Test::Inline Local Filesystem IO Handler</p> <h2>VERSION</h2>
<p>version 2.214</p> <h2>DESCRIPTION</h2>
<p><b>Test::Inline::IO::File</b> is the default IO handler for Test::Inline.</p>
<p>Test::Inline 2.0 was conceived in an enterprise setting, and retains the flexibilty, power, and bulk that this created, although for most users the power and complexity that is available is largely hidden away under multiple layers of sensible defaults.</p>
<p>The intent with the &quot;InputHandler&quot; and &quot;OutputHandle&quot; parameters is to allow Test::Inline to be able to pull source data from anywhere, and write the resulting test scripts to anywhere.</p>
<p>Until a more powerful pure-OO file-system API comes along, this module serves as a minimalist implementation of the subset of functionality that Test::Inline needs in order to work.</p>
<p>An alternative IO Handler class need not subclass this one (although it is recommended), merely implement the same interface, taking whatever alternative arguments to the &quot;new&quot; constructor that it wishes.</p>
<p>All methods in this class are provided with unix-style paths, and should do the translating to the underlying filesystem themselves if required.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  # Simplified usage
  $io_handler = Test::Inline::IO::File-&gt;new( $path );
  
  # Full key/value usage
  $io_handler = Test::Inline::IO::File-&gt;new(
          path     =&gt; $path,
          readonly =&gt; 1,
  );
</pre>
<p>The &quot;new&quot; constructor takes a root path on the local filesystem and returns a new &quot;Test::Inline::IO::File&quot; object to that location.</p> <h3>exists_file $file</h3>
<p>The &quot;exists_file&quot; method checks to see if a particular file currently exists in the input handler.</p>
<p>Returns true if it exists, or false if not.</p> <h3>exists_dir $dir</h3>
<p>The &quot;exists_dir&quot; method checks to see if a particular directory currently exists in the input handler.</p>
<p>Returns true if it exists, or false if not.</p> <h3>read $file</h3>
<p>The &quot;read&quot; method reads in the entire contents of a single file, returning it as a reference to a SCALAR. It also localises the newlines as it does this, so files from different operating systems should read as you expect.</p>
<p>Returns a SCALAR reference, or &quot;undef&quot; on error.</p> <h3>write $file, $content</h3>
<p>The &quot;write&quot; method writes a string to a file in one hit, creating it and it's path if needed.</p> <h3>class_file $class</h3>
<p>Assuming your input FileHandler is pointing at the root directory of a lib path (meaning that My::Module will be located at My/Module.pm within it) the &quot;class_file&quot; method will take a class name, and check to see if the file for that class exists in the FileHandler.</p>
<p>Returns a reference to an ARRAY containing the filename if it exists, or &quot;undef&quot; on error.</p> <h3>find $class</h3>
<p>The &quot;find&quot; method takes as argument a directory root class, and then scans within the input FileHandler to find all files contained in that class or any other classes under it's namespace.</p>
<p>Returns a reference to an ARRAY containing all the files within the class, or &quot;undef&quot; on error.</p> <h2>TO DO</h2>
<p>- Convert to using FSI::FileSystem objects, once they exist</p> <h2>SUPPORT</h2>
<p>See the main SUPPORT section.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Inline&gt; (or bug-Test-Inline@rt.cpan.org &lt;mailto:bug-Test-Inline@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
