---
title: "Devel::NYTProf::Data(3)"
name: "devel-nytprof-data"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-nytprof-data/"
description: "Devel::NYTProf::Data – Devel::NYTProf data loading and manipulation"
---

<p>Devel::NYTProf::Data – Devel::NYTProf data loading and manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::NYTProf::Data;
  $profile = Devel::NYTProf::Data-&gt;new( { filename =&gt; 'nytprof.out' } );
  $profile-&gt;dump_profile_data();</code></pre><h2>DESCRIPTION</h2>
<p>Reads a profile data file written by Devel::NYTProf, aggregates the contents, and returns the results as a blessed data structure.</p>
<p>Access to the data should be via methods in this class to avoid breaking encapsulation (and thus breaking your code when the data structures change in future versions).</p>
<p><b>NOTE</b> the documentation is out of date and may not be updated soon. It's also likely that the API will change drastically in future. It's possible, for example, that the data model will switch to use SQLite and the http://metacpan.org/pod/ORLite ORM.</p>
<p>Let me know if you come to depend on a particular API and I'll try to preserve it if practical.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $profile = Devel::NYTProf::Data-&gt;new( );
  $profile = Devel::NYTProf::Data-&gt;new( {
    filename =&gt; 'nytprof.out', # default
    quiet    =&gt; 0,             # default, 1 to silence message
  } );
</pre>
<p>Reads the specified file containing profile data written by Devel::NYTProf, aggregates the contents, and returns the results as a blessed data structure.</p> <h3>dump_profile_data</h3>
<pre>  $profile-&gt;dump_profile_data;
  $profile-&gt;dump_profile_data( {
      filehandle =&gt; \*STDOUT,
      separator  =&gt; &quot;&quot;,
  } );
</pre>
<p>Writes the profile data in a reasonably human friendly format to the specified &quot;filehandle&quot; (default STDOUT).</p>
<p>For non-trivial profiles the output can be very large. As a guide, there'll be at least one line of output for each line of code executed, plus one for each place a subroutine was called from, plus one per subroutine.</p>
<p>The default format is a Data::Dumper style whitespace-indented tree. The types of data present can depend on the options used when profiling.</p>
<p>If &quot;separator&quot; is true then instead of whitespace, each item of data is indented with the <i>path</i> through the structure with &quot;separator&quot; used to separate the elements of the path. This format is especially useful for grep'ing and diff'ing.</p> <h3>normalize_variables</h3>
<pre>  $profile-&gt;normalize_variables;
</pre>
<p>Traverses the profile data structure and normalizes highly variable data, such as the time, in order that the data can more easily be compared. This is mainly of use to the test suite.</p>
<p>The data normalized is:</p>
<ul> <li>profile timing data: set to 0</li> <li>subroutines: timings are set to 0</li> <li>attributes, like basetime, xs_version, etc., are set to 0</li> <li>filenames: path prefixes matching absolute paths in @INC are changed to &quot;/.../&quot;</li> <li>filenames: eval sequence numbers, like &quot;(re_eval 2)&quot; are changed to 0</li>
</ul> <h3>subs_defined_in_file</h3>
<pre>  $subs_defined_hash = $profile-&gt;subs_defined_in_file( $file, $include_lines );
</pre>
<p>Returns a reference to a hash containing information about subroutines defined in a source file. The $file argument can be an integer file id (fid) or a file path.</p>
<p>Returns undef if the profile contains no &quot;sub_subinfo&quot; data for the $file.</p>
<p>The keys of the returned hash are fully qualified subroutine names and the corresponding value is a hash reference containing Devel::NYTProf::SubInfo objects.</p>
<p>If $include_lines is true then the hash also contains integer keys corresponding to the first line of the subroutine. The corresponding value is a reference to an array. The array contains a hash ref for each of the subroutines defined on that line, typically just one.</p> <h3>file_line_range_of_sub</h3>
<pre>  ($file, $fid, $first, $last, $fi) = $profile-&gt;file_line_range_of_sub(&quot;main::foo&quot;);
</pre>
<p>Returns the filename, fid, and first and last line numbers, and fileinfo object for the specified subroutine (which must be fully qualified with a package name).</p>
<p>Returns an empty list if the subroutine name is not in the profile data.</p>
<p>The $fid return is the 'original' fid associated with the file the subroutine was created in.</p>
<p>The $file returned is the source file that defined the subroutine.</p>
<p>Subroutines that are implemented in XS have a line range of 0,0 and a possibly unknown file (if NYTProf couldn't find a good match based on the package name).</p>
<p>Subroutines that were called but only returned via an exception may have a line range of undef,undef if they're xsubs or were defined before NYTProf was enabled.</p> <h3>resolve_fid</h3>
<pre>  $fid = $profile-&gt;resolve_fid( $file );
</pre>
<p>Returns the integer <i>file id</i> that corresponds to $file.</p>
<p>If $file can't be found and $file looks like a positive integer then it's presumed to already be a fid and is returned. This is used to enable other methods to work with fid or file arguments.</p>
<p>If $file can't be found but it uniquely matches the suffix of one of the files then that corresponding fid is returned.</p> <h2>PROFILE DATA STRUTURE</h2>
<p>XXX</p> <h2>LIMITATION</h2>
<p>There's currently no way to merge profile data from multiple files.</p> <h2>SEE ALSO</h2>
<p>Devel::NYTProf</p> <h2>AUTHOR</h2>
<p><b>Adam Kaplan</b>, &quot;&lt;akaplan at nytimes.com&gt;&quot; <b>Tim Bunce</b>, &lt;http://blog.timbunce.org&gt; <b>Steve Peters</b>, &quot;&lt;steve at fisharerojo.org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2008 by Adam Kaplan and The New York Times Company.
 Copyright (C) 2008,2009 by Tim Bunce, Ireland.
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
