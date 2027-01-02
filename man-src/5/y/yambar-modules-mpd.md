---
title: "yambar-modules-mpd(5)"
name: "yambar-modules-mpd"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-mpd/"
description: "mpd – This module provides MPD status such as currently playing artist/album/song"
---

<p>mpd – This module provides MPD status such as currently playing artist/album/song</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>state</td> <td>string</td> <td>One of <b>offline</b>, <b>stopped</b>, <b>paused</b> or <b>playing</b></td> </tr> <tr> <td>repeat</td> <td>bool</td> <td>True if the <b>repeat</b> flag is set</td> </tr> <tr> <td>random</td> <td>bool</td> <td>True if the <b>random</b> flag is set</td> </tr> <tr> <td>consume</td> <td>bool</td> <td>True if the <b>consume</b> flag is set</td> </tr> <tr> <td>volume</td> <td>range</td> <td>Volume of MPD in percentage</td> </tr> <tr> <td>album</td> <td>string</td> <td>Currently playing album (also valid in <b>paused</b> state)</td> </tr> <tr> <td>artist</td> <td>string</td> <td>Artist of currently playing song (also valid in <b>paused</b> state)</td> </tr> <tr> <td>title</td> <td>string</td> <td>Title of currently playing song (also valid in <b>paused</b> state)</td> </tr> <tr> <td>file</td> <td>string</td> <td>Filename or URL of currently playing song (also valid in <b>paused</b> state)</td> </tr> <tr> <td>pos</td> <td>string</td> <td><b>%M:%S</b>-formatted string describing the song's current position (also see <i>elapsed</i>)</td> </tr> <tr> <td>end</td> <td>string</td> <td><b>%M:%S</b>-formatted string describing the song's total length (also see <i>duration</i>)</td> </tr> <tr> <td>elapsed</td> <td>realtime</td> <td>Position in currently playing song, in milliseconds. Can be used with a <i>progress-bar</i> particle.</td> </tr> <tr> <td>duration</td> <td>int</td> <td>Length of currently playing song, in milliseconds</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>host</td> <td>string</td> <td>yes</td> <td>Hostname/IP/unix-socket to connect to</td> </tr> <tr> <td>port</td> <td>int</td> <td>no</td> <td>TCP port to connect to</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - mpd:
        host: /run/mpd/socket
        content:
          string: {text: &quot;{artist} - {album} - {title} ({end})&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
