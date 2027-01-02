---
title: "supysonic-cli(1)"
name: "supysonic-cli"
section: "1"
letter: "s"
url: "/docs/linux/man/1-supysonic-cli/"
description: "supysonic-cli – Supysonic management command line interface"
---

<p>supysonic-cli – Supysonic management command line interface</p> <h2>SYNOPSIS</h2>
<p>supysonic-cli --help</p><p>supysonic-cli user [options]</p><p>supysonic-cli folder [options]</p><h2>DESCRIPTION</h2>
<p>Supysonic is a Python implementation of the Subsonic server API. Current supported features are:</p> <ul> <li>browsing (by folders or tags)</li> <li>streaming of various audio file formats</li> <li>transcoding</li> <li>user or random playlists</li> <li>cover arts (as image files in the same folder as music files)</li> <li>starred tracks/albums and ratings</li> <li>Last.FM scrobbling</li> <li>Jukebox mode</li>
</ul><p>The &quot;Subsonic API&quot; is a set of adhoc standards to browse, stream or download a music collection over HTTP.</p>
<p>The command-line interface is an interface allowing administration operations without the use of the web interface.</p> <h2>SUBCOMMANDS</h2>
<p>supysonic-cli has two different subcommands:</p> <dl> 
<dt><b>user</b> [<i>options</i>]</dt> 
<dd>User management commands</dd> 
<dt><b>folder</b> [<i>options</i>]</dt> 
<dd>Folder management commands</dd>
</dl><p>For more details on the <b>user</b> and <b>folder</b> subcommands, see the <b>subsonic-cli-user (1)</b>, <b>subsonic-cli-folder (1)</b> manual pages.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows the help and exits. At top level it only lists the subcommands. To display the help of a specific subcommand, add the <b>--help</b> flag <i>after</i> the said subcommand name.</dd>
</dl><h2>BUGS</h2>
<p>Bugs can be reported to your distribution's bug tracker or upstream at <i>https://github.com/spl0k/supysonic/issues</i>.</p> <h2>SEE ALSO</h2>
<p><b>supysonic-cli-user (1)</b>, <b>supysonic-cli-folder (1)</b>, <b>supysonic-server (1)</b>, <b>supysonic-daemon (1)</b></p> <h2>AUTHOR</h2>
<p>Louis-Philippe Véronneau, Alban Féron</p> <h2>COPYRIGHT</h2>
<p>2013-2023, Alban Féron</p>
