---
title: "Audio::MPD::Common(3)"
name: "audio-mpd-common"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-mpd-common/"
description: "Audio::MPD::Common – common helper classes for mpd"
---

<p>Audio::MPD::Common – common helper classes for mpd</p> <h2>VERSION</h2>
<p>version 2.003</p> <h2>DESCRIPTION</h2>
<p>Depending on whether you're using a POE-aware environment or not, people wanting to tinker with mpd (Music Player Daemon) will use either POE::Component::Client::MPD or Audio::MPD.</p>
<p>But even if the run-cores of those two modules differ completely, they are using the exact same common classes to represent the various mpd states and information.</p>
<p>Therefore, those common classes have been outsourced to Audio::MPD::Common.</p>
<p>This module does not export any methods, but the dist provides the following classes that you can query with perldoc:</p>
<ul> <li>Audio::MPD::Common::Item</li> <li>Audio::MPD::Common::Item::Directory</li> <li>Audio::MPD::Common::Item::Playlist</li> <li>Audio::MPD::Common::Item::Song</li> <li>Audio::MPD::Common::Stats</li> <li>Audio::MPD::Common::Status</li> <li>Audio::MPD::Common::Time</li> <li>Audio::MPD::Common::Types</li>
</ul>
<p>Note that those modules should not be of any use outside the two mpd modules afore-mentioned.</p> <h2>SEE ALSO</h2>
<p>You can look for information on this module at:</p>
<ul> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Audio-MPD-Common&gt;</p> </li> <li>See open / report bugs <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Audio-MPD-Common&gt;</p> </li> <li>Git repository <p>&lt;http://github.com/jquelin/audio-mpd-common.git&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Audio-MPD-Common&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Audio-MPD-Common&gt;</p> </li>
</ul>
<p>You may want to look at the modules really accessing MPD:</p>
<ul> <li>Audio::MPD</li> <li>POE::Component::Client::MPD</li>
</ul> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
