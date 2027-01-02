---
title: "Audio::File::Type(3)"
name: "audio-file-type"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-file-type/"
description: "Audio::File::Type – represents an audio filetype"
---

<p>Audio::File::Type – represents an audio filetype</p> <h2>DESCRIPTION</h2>
<p>An instance of an object inherited from Audio::File::Type is returned by the constructor of Audio::File. This object currently provides access to the audio files information like its audio properties (bitrate, sample rate, number of channels, ...) and the data stored in the files tag, but also providing access to the raw audio data and other information should be easy to be implemented.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. In fact you don't need to use it. Please use Audio::File which will call the appropriate constructor corresponding to the files type.</p> <h3>init</h3>
<p>This method will be called by the constructor. It's empty by default and should be overwritten by inheriting subclasses to initialize themselfes.</p> <h3>name</h3>
<p>Returns the name of the audio file.</p> <h3>is_readable</h3>
<p>Checks whether the file is readable or not. At the moment it's only used by the constructor, but it will be more useful with later versions of Audio::File.</p> <h3>is_writeable</h3>
<p>Checks whether the file is writeable or not. At the moment you'll probably don't need to call this method, but it'll be more useful as soon as changing the audio file is implemented.</p> <h3>tag</h3>
<p>Returns a reference to the files tag object. See the documentation of Audio::File::Tag to learn about what the tag object does.</p> <h3>audio_properties</h3>
<p>Returns a reference to the files audio properties object. See the documentation of Audio::File::AudioProperties to get information about what the audio properties object does.</p> <h3>save</h3>
<p>Saves the audio file. This is not yet implemented but it should remember me to do it at some time.. :-)</p> <h3>type</h3>
<p>Returns the files type.</p> <h2>TODO</h2>
<dl> 
<dt>implement changing the file</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Audio::File, Audio::File::Tag, Audio::File::AudioProperties</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;flora@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 Florian Ragwitz</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
