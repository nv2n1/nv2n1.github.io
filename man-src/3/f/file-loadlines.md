---
title: "File::LoadLines(3)"
name: "file-loadlines"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-loadlines/"
description: "File::LoadLines – Load lines from files and network"
---

<p>File::LoadLines – Load lines from files and network</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::LoadLines;
    my @lines = loadlines("mydata.txt");
    use File::LoadLines qw(loadblob);
    my $img = loadblob("https://img.shields.io/badge/Language-Perl-blue");</code></pre><h2>DESCRIPTION</h2>
<p>File::LoadLines provides an easy way to load the contents of a text file into an array of lines. It is intended for small to moderate size files like config files that are often produced by weird tools (and users).</p>
<p>It will transparently fetch data from the network if the provided file name is a URL.</p>
<p>File::LoadLines automatically handles ASCII, Latin-1 and UTF-8 text. When the file has a BOM, it handles UTF-8, UTF-16 LE and BE, and UTF-32 LE and BE.</p>
<p>Recognized line terminators are NL (Unix, Linux), CRLF (DOS, Windows) and CR (Mac)</p>
<p>Function <b>loadblob()</b>, exported on depand, fetches the content and returns it without processing, equivalent to File::Slurp and ilk.</p> <h2>EXPORT</h2>
<p>By default the function <b>loadlines()</b> is exported.</p> <h2>FUNCTIONS</h2> <h3>loadlines</h3>
<pre>    @lines = loadlines(&quot;mydata.txt&quot;);
    @lines = loadlines(&quot;mydata.txt&quot;, $options);
</pre>
<p>The file is opened, read, decoded and split into lines that are returned in the result array. Line terminators are removed.</p>
<p>In scalar context, returns an array reference.</p>
<p>The first argument may be the name of a file, an opened file handle, or a reference to a string that contains the data. The name of a file on disk may start with &quot;file://&quot;, this is ignored. If the name starts with &quot;http:&quot; or &quot;https:&quot; the data will be retrieved using LWP. Data URLs &lt;https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/Data_URLs&gt; like &quot;data:text/plain;base64,SGVsbG8sIFdvcmxkIQ==&quot; are also supported.</p>
<p>The second argument can be used to influence the behaviour. It is a hash reference of option settings.</p>
<p>Note that <b>loadlines()</b> is a <i>slurper</i>, it reads the whole file into memory and, for splitting, requires temporarily memory for twice the size of the file.</p>
<dl> 
<dt>split</dt> 
<dd>Enabled by default. <p>The data is split into lines and returned as an array (in list context) or as an array reference (in scalar context).</p> <p>If set to zero, the data is not split into lines but returned as a single string.</p> </dd> 
<dt>chomp</dt> 
<dd>Enabled by default. <p>Line terminators are removed from the resultant lines.</p> <p>If set to zero, the line terminators are not removed.</p> </dd> 
<dt>encoding</dt> 
<dd>If specified, <b>loadlines()</b> will use this encoding to decode the file data if it cannot automatically detect the encoding. <p>If you pass an options hash, File::LoadLines will set &quot;encoding&quot; to the encoding it detected and used for this file data.</p> </dd> 
<dt>blob</dt> 
<dd>If specified, the data read is not touched but returned exactly as read. <p>&quot;blob&quot; overrules &quot;split&quot; and &quot;chomp&quot;.</p> </dd> 
<dt>fail</dt> 
<dd>If specified, it should be either &quot;hard&quot; or &quot;soft&quot;. <p>If &quot;hard&quot;, read errors are signalled using croak exceptions. This is the default.</p> <p>If set to &quot;soft&quot;, <b>loadlines()</b> will return an empty result and set the error message in the options hash with key &quot;error&quot;.</p> </dd>
</dl> <h3>loadblob</h3>
<pre>    use File::LoadLines qw(loadblob);
    $rawdata = loadblob(&quot;raw.dat&quot;);
    $rawdata = loadblob(&quot;raw.dat&quot;, $options);
</pre>
<p>This is equivalent to calling <b>loadlines()</b> with &quot;blob=&gt;1&quot; in the options.</p> <h2>SEE ALSO</h2>
<p>There are currently no other modules that handle BOM detection and line splitting.</p>
<p>I have a faint hope that future versions of Perl and Raku will deal with this transparently, but I fear the worst.</p> <h2>HINTS</h2>
<p>When you have raw file data (e.g. from a zip), you can use <b>loadlines()</b> to decode and unpack:</p>

<pre>    open( my $data, '&lt;', \$contents );
    $lines = loadlines( $data, $options );
</pre>
<p>There is no hard requirement on LWP. If you want to use transparent fetching of data over the network please make sure LWP::UserAgent is available.</p> <h2>AUTHOR</h2>
<p>Johan Vromans, &quot;&lt;JV at cpan.org&gt;&quot;</p> <h2>SUPPORT AND DOCUMENTATION</h2>
<p>Development of this module takes place on GitHub: https://github.com/sciurius/perl-File-LoadLines.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc File::LoadLines
</pre>
<p>Please report any bugs or feature requests using the issue tracker on GitHub.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2018,2020,2024 Johan Vromans, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
