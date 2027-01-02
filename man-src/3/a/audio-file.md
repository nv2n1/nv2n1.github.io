---
title: "Audio::File(3)"
name: "audio-file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-file/"
description: "Audio::File – Audio file abstraction library"
---

<p>Audio::File – Audio file abstraction library</p> <h2>SYNOPSIS</h2>
<pre><code>  use Audio::File;
  my $file = Audio::File-&gt;new( "foo.bar" );
  print "The ". $file-&gt;type() ."-file ". $file-&gt;name
                ." is ". int $file-&gt;audio_properties-&gt;length() ." seconds long.\n";
  print "It's interpreted by ". $file-&gt;tag-&gt;artist()
                ." and called ". $file-&gt;tag-&gt;title() ".\n";</code></pre><h2>DESCRIPTION</h2>
<p>Audio::File abstracts a single audio file, independent of its format. Using this module you can access a files meta-info like title, album, etc. as well as the file's audio properties like its length and bitrate.</p>
<p>Currently only the formats flac, ogg vorbis and mp3 are supported, but support for other formats may be easily added.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $file = Audio::File-&gt;new( &quot;foobar.flac&quot; );
</pre>
<p>Constructor. It takes the filename of the your audio file as its only argument and returns an instance of Audio::File::${Type} if the corresponding file type is supported. The file type will be determined using the file extension. Currently flac, ogg and mp3 are supported but new formats may be added easily by creating a Audio::File::${Type} that inherits from Audio::File::Type, which is the base class for all file type classes.</p>
<p>The methods and behaviour of the returned are documented in Audio::File::Type.</p> <h2>TODO</h2>
<ul> <li>Add possibility to change file and its tags.</li> <li>better (easier) interface?</li> <li>user shouldn't be forced to use Audio::File if he only wants the files tag or audio properties.</li> <li>Add possibility to access raw audio data (Audio::File::Data) <p>That could be done via Audio::Data or equivalent.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Audio::File::Type, Audio::File::Tag, Audio::File::AudioProperties</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;flora@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 Florian Ragwitz</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
