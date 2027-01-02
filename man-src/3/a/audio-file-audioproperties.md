---
title: "Audio::File::AudioProperties(3)"
name: "audio-file-audioproperties"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-file-audioproperties/"
description: "Audio::File::AudioProperties – abstract an audio files audio properties."
---

<p>Audio::File::AudioProperties – abstract an audio files audio properties.</p> <h2>DESCRIPTION</h2>
<p>Audio::File::AudioProperties is the base class for other file format independent audio property classes like Audio::File::Flac::AudioProperties or Audio::File::Ogg::AudioProperties. You should not use this class yourself except if you're writing your own file format dependent subclass.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. Creates new Audio::File::AudioProperties object. You should not use this method yourself. It's called by the filetype-dependant subclasses of Audio::File::Type automatically.</p> <h3>init</h3>
<p>Initializes the object. It's called by the constructor and empty by default. It's ought to be overwritten by subclasses.</p> <h3>length</h3>
<p>Returns the length of the audio file in seconds.</p> <h3>bitrate</h3>
<p>Returns the bitrate of the file.</p> <h3>sample_rate</h3>
<p>Returns the sample rate of the audio file.</p> <h3>channels</h3>
<p>Returns the number of channels the audio file has.</p> <h3>all</h3>
<p>Get all audio properties.</p> <h2>SEE ALSO</h2>
<p>Audio::File, Audio::File::Type, Audio::File::Tag</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;flora@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 Florian Ragwitz</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Library General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
