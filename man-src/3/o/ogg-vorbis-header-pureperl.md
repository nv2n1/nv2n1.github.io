---
title: "Ogg::Vorbis::Header::PurePerl(3)"
name: "ogg-vorbis-header-pureperl"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ogg-vorbis-header-pureperl/"
description: "Ogg::Vorbis::Header::PurePerl – access Ogg Vorbis info and comment fields"
---

<p>Ogg::Vorbis::Header::PurePerl – access Ogg Vorbis info and comment fields</p> <h2>SYNOPSIS</h2>
<pre><code>        use Ogg::Vorbis::Header::PurePerl;
        my $ogg = Ogg::Vorbis::Header::PurePerl-&gt;new("song.ogg");
        while (my ($k, $v) = each %{$ogg-&gt;info}) {
                print "$k: $v\n";
        }
        foreach my $com ($ogg-&gt;comment_tags) {
                print "$com: $_\n" foreach $ogg-&gt;comment($com);
        }</code></pre><h2>DESCRIPTION</h2>
<p>This module is intended to be a drop in replacement for Ogg::Vorbis::Header, implemented entirely in Perl. It provides an object-oriented interface to Ogg Vorbis information and comment fields. (NOTE: This module currently supports only read operations).</p>
<p>Unlike Ogg::Vorbis::Header, this module will go ahead and fill in all of the information fields as soon as you construct the object.</p> <h2>CONSTRUCTORS</h2> <h3>&quot;new ($filename)&quot;</h3>
<p>Opens an Ogg Vorbis file, ensuring that it exists and is actually an Ogg Vorbis stream. This method does not actually read any of the information or comment fields, and closes the file immediately.</p> <h2>INSTANCE METHODS</h2> <h3>&quot;info ([$key])&quot;</h3>
<p>Returns a hashref containing information about the Ogg Vorbis file from the file's information header. Hash fields are: version, channels, rate, bitrate_upper, bitrate_nominal, bitrate_lower, bitrate_window, and length. The bitrate_window value is not currently used by the vorbis codec, and will always be -1.</p>
<p>The optional parameter, key, allows you to retrieve a single value from the object's hash. Returns &quot;undef&quot; if the key is not found.</p> <h3>&quot;comment_tags ()&quot;</h3>
<p>Returns an array containing the key values for the comment fields. These values can then be passed to &quot;comment&quot; to retrieve their values.</p> <h3>&quot;comment ($key)&quot;</h3>
<p>Returns an array of comment values associated with the given key.</p> <h3>&quot;add_comments ($key, $value, [$key, $value, ...])&quot;</h3>
<p>Unimplemented.</p> <h3>&quot;edit_comment ($key, $value, [$num])&quot;</h3>
<p>Unimplemented.</p> <h3>&quot;delete_comment ($key, [$num])&quot;</h3>
<p>Unimplemented.</p> <h3>&quot;clear_comments ([@keys])&quot;</h3>
<p>Unimplemented.</p> <h3>&quot;write_vorbis ()&quot;</h3>
<p>Unimplemented.</p> <h3>&quot;path ()&quot;</h3>
<p>Returns the path/filename of the file the object represents.</p> <h2>SEE ALSO</h2>
<p>Ogg::Vorbis::Decoder - module for decoding Ogg Vorbis files. Requires a C compiler.</p>
<p>Ogg::Vorbis::Header - another module for accessing Ogg Vorbis header info.</p>
<p>Ogg::Vorbis - a perl interface to the libvorbisfile &lt;http://www.xiph.org/vorbis/doc/vorbisfile/&gt; library, for decoding and manipulating Vorbis audio streams.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/dsully/perl-ogg-vorbis-header-pureperl&gt;</p> <h2>AUTHOR</h2>
<p>Andrew Molloy &lt;amolloy@kaizolabs.com&gt;</p>
<p>Dan Sully &lt;daniel | at | cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, Andrew Molloy. All Rights Reserved.</p>
<p>Copyright (c) 2005-2009, Dan Sully. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. A copy of this license is included with this module (LICENSE.GPL).</p> <h2>SEE ALSO</h2>
<p>Ogg::Vorbis::Header, Ogg::Vorbis::Decoder</p>
