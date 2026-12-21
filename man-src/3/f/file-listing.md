---
title: "File::Listing(3)"
name: "file-listing"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-listing/"
description: "File::Listing – Parse directory listing"
---

<p>File::Listing – Parse directory listing</p> <h2>VERSION</h2>
<p>version 6.16</p> <h2>SYNOPSIS</h2>
<pre><code> use File::Listing qw(parse_dir);
 $ENV{LANG} = "C";  # dates in non-English locales not supported
 foreach my $file (parse_dir(`ls -l`)) {
     my ($name, $type, $size, $mtime, $mode) = @$file;
     next if $type ne 'f'; # plain file
     #...
 }
 
 # directory listing can also be read from a file
 open my $listing, "zcat ls-lR.gz|";
 $dir = parse_dir($listing, '+0000');</code></pre><h2>DESCRIPTION</h2>
<p>This module exports a single function called &quot;parse_dir&quot;, which can be used to parse directory listings.</p> <h2>FUNCTIONS</h2> <h3>parse_dir</h3>
<pre> my $dir = parse_dir( $listing );
 my $dir = parse_dir( $listing, $time_zone );
 my $dir = parse_dir( $listing, $time_zone, $type );
 my $dir = parse_dir( $listing, $time_zone, $type, $error );
 my @files = parse_dir( $listing );
 my @files = parse_dir( $listing, $time_zone );
 my @files = parse_dir( $listing, $time_zone, $type );
 my @files = parse_dir( $listing, $time_zone, $type, $error );
</pre>
<p>The first parameter ($listing) is the directory listing to parse. It can be a scalar, a reference to an array of directory lines or a glob representing a filehandle to read the directory listing from.</p>
<p>The second parameter ($time_zone) is the time zone to use when parsing time stamps in the listing. If this value is undefined, then the local time zone is assumed.</p>
<p>The third parameter ($type) is the type of listing to assume. Currently supported formats are 'unix', 'apache' and 'dosftp'. The default value is 'unix'. Ideally, the listing type should be determined automatically.</p>
<p>The fourth parameter ($error) specifies how unparseable lines should be treated. Values can be 'ignore', 'warn' or a code reference. Warn means that the perl <b>warn()</b> function will be called. If a code reference is passed, then this routine will be called and the return value from it will be incorporated in the listing. The default is 'ignore'.</p>
<p>Only the first parameter is mandatory.</p>

<pre> # list context
 foreach my $file (parse_dir($listing)) {
     my($name, $type, $size, $mtime, $mode) = @$file;
 }
 
 # scalar context
 my $dir = parse_dir($listing);
 foreach my $file (@$dir) {
     my($name, $type, $size, $mtime, $mode) = @$file;
 }
</pre>
<p>The return value from <b>parse_dir()</b> is a list of directory entries. In a scalar context the return value is a reference to the list. The directory entries are represented by an array consisting of:</p>
<dl> 
<dt>name</dt> 
<dd>The name of the file.</dd> 
<dt>type</dt> 
<dd>One of: &quot;f&quot; file, &quot;d&quot; directory, &quot;l&quot; symlink, &quot;?&quot; unknown.</dd> 
<dt>size</dt> 
<dd>The size of the file.</dd> 
<dt>time</dt> 
<dd>The number of seconds since January 1, 1970.</dd> 
<dt>mode</dt> 
<dd>Bitmask a la the mode returned by &quot;stat&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>File::Listing::Ftpcopy</dt> 
<dd>Provides the same interface but uses XS and the parser implementation from &quot;ftpcopy&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Original author: Gisle Aas</p>
<p>Current maintainer: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Adam Kennedy</p>
<p>Adam Sjogren</p>
<p>Alex Kapranoff</p>
<p>Alexey Tourbin</p>
<p>Andreas J. Koenig</p>
<p>Bill Mann</p>
<p>Bron Gondwana</p>
<p>DAVIDRW</p>
<p>Daniel Hedlund</p>
<p>David E. Wheeler</p>
<p>David Steinbrunner</p>
<p>Erik Esterer</p>
<p>FWILES</p>
<p>Father Chrysostomos</p>
<p>Gavin Peters</p>
<p>Graeme Thompson</p>
<p>Grant Street Group</p>
<p>Hans-H. Froehlich</p>
<p>Ian Kilgore</p>
<p>Jacob J</p>
<p>Mark Stosberg</p>
<p>Mike Schilli</p>
<p>Ondrej Hanak</p>
<p>Peter John Acklam</p>
<p>Peter Rabbitson</p>
<p>Robert Stone</p>
<p>Rolf Grossmann</p>
<p>Sean M. Burke</p>
<p>Simon Legner</p>
<p>Slaven Rezic</p>
<p>Spiros Denaxas</p>
<p>Steve Hay</p>
<p>Todd Lipcon</p>
<p>Tom Hukins</p>
<p>Tony Finch</p>
<p>Toru Yamaguchi</p>
<p>Ville Skyttä</p>
<p>Yuri Karaban</p>
<p>Zefram</p>
<p>amire80</p>
<p>jefflee</p>
<p>john9art</p>
<p>mschilli</p>
<p>murphy</p>
<p>phrstbrn</p>
<p>ruff</p>
<p>sasao</p>
<p>uid39246</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1996-2022 by Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
