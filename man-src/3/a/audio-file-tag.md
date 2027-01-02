---
title: "Audio::File::Tag(3)"
name: "audio-file-tag"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-file-tag/"
description: "Audio::File::Tag – abstracts the tag of an audio file"
---

<p>Audio::File::Tag – abstracts the tag of an audio file</p> <h2>DESCRIPTION</h2>
<p>Audio::File::Tag is the base class for other file format independent tag classes like Audio::File::Flac::Tag or Audio::File::Ogg::Tag. You shouldn't use this class yourself except if you're writing your own file format dependent subclass.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. Creates a new Audio::File::Tag object. You shouldn't use this method yourself. It is called by the filetype-dependant subclasses of Audio::File::Type automatically.</p> <h3>init</h3>
<p>Initializes the object. It's called by the constructor and empty by default. It's ought to be overwritten by subclasses.</p> <h3>title</h3>
<p>Using <b>title()</b> you can get or set the tags title field. If called without any argument it'll return the current content of the title field. If you call <b>title()</b> with an scalar argument it will set the title field to what the argument contains. The methods <b>artist()</b>, <b>album()</b>, <b>comment()</b>, <b>genre()</b>, <b>year()</b>, <b>track()</b>, <b>disc()</b> and <b>total()</b> are called in the same way.</p> <h3>artist</h3>
<p>Set/get the artist field in the files tag.</p> <h3>album</h3>
<p>Set/get the album field in the files tag.</p> <h3>comment</h3>
<p>Set/get the comment field in the files tag.</p> <h3>genre</h3>
<p>Set/get the genre field in the files tag.</p> <h3>year</h3>
<p>Set/get the year field in the files tag.</p> <h3>track</h3>
<p>Set/get the track field in the files tag.</p> <h3>disc</h3>
<p>Set/get the disc field in the files tag.</p> <h3>total</h3>
<p>Set/get the total number of tracks.</p> <h3>all</h3>
<p>Set/get all tags. To set the tags pass a hash reference with the names of the tags as keys and the tag values as hash values. Returns a hash reference if no argument is specified.</p> <h3>is_empty</h3>
<p>Returns whether all tag fields are empty or not.</p> <h3>save</h3>
<p>Saves the changed tag information. Not yet implemented.</p> <h2>TODO</h2>
<dl> 
<dt>Implement writing tags</dt> 

</dl> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;flora@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) Florian Ragwitz</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
