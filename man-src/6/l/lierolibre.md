---
title: "lierolibre(6)"
name: "lierolibre"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lierolibre/"
description: "lierolibre – script to launch lierolibre"
---

<p>lierolibre – script to launch lierolibre</p>

 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lierolibre</code></td> <td>[<i>inputfile </i>[<i>inputdir </i>[<i>outputfile</i>]]]</td> </tr>
</table><table> <tr> <td><code>lierolibre</code></td> <td>[<b>-f|<b>--file</b></b> <i><b>inputfile</b></i><b>]</b> [<b>-d|<b>--dir</b></b> <i><b>inputdir</b></i><b>]</b> [<b>-w|<b>--write</b></b> <i><b>outputfile</b></i><b>]</b> [<b>-v|<b>--sdlvideo</b></b> <i><b>videodriver</b></i><b>]</b> [<b>-h|<b>--help</b></b><b>]</b>   </td> </tr>
</table><h2>DESCRIPTION</h2>
<p>lierolibre is an old-school earthworm action game. It is a direct fork of Liero.</p>
<dl> 
<dt>Features:</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>2 worms, 40 weapons, great playability, two game modes: Kill'em All and Game of Tag, plus AI-players without true intelligence!</dd> 
<dt>•</dt> 
<dd>Extensions via a hidden F1 menu:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Replays, game controller support, powerlevel palettes</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Fullscreen, x2, x3 and x4 scaling via the F5, F6, F7 and F8 keys</dd>
</dl> 
<p><b>lierolibre</b> is a script which executes the <b>lierolibre</b> binary from the <i>/usr/lib/games/lierolibre</i> directory. The script defaults to using the directory <i>/usr/share/games/lierolibre</i> as the <i>inputfile</i> parameter.</p>

<p>If <i>inputfile</i> points to a directory (which is the default case), <b>lierolibre</b> copies the file <i>liero.cfg</i> from this directory to <i>$HOME/.lierolibre/</i> unless it already exists in this location. <i>liero.cfg</i> is a plain text file which can be modified, go wild! But don't be surprised if the game crahes ;)</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>[<b>-f</b>|<b>--file</b>] <i>inputfile</i></dt> 
<dd>Reads game variables from the given file or directory.  </dd>
<dd>If <i>inputfile</i> points to a directory or a file with an unknown extension, and <i>inputdir</i> is not set, <br/> OR <br/> if <i>inputfile</i> points to a directory and <i>inputdir</i> is set, <br/> the game will try to load the <i>liero.cfg</i> file from <i>$HOME/.lierolibre/</i> first, otherwise it loads it from the directory of <i>inputfile</i>.  </dd></dl>
<dl> 
<dt>[<b>-d</b>|<b>--dir</b>] <i>inputdir</i></dt> 
<dd>Reads the files <i>LIERO.CHR LIERO.SND NAMES.DAT</i> from the given directory. If not set, the game uses the directory of <i>inputfile</i> instead.  </dd> 
<dt>[<b>-w</b>|<b>--write</b>] <i>outputfile</i></dt> 
<dd>Writes all game variables to a plain text file.  </dd> 
<dt><b>-v</b>|<b>--sdlvideo </b><i>videodriver</i></dt> 
<dd>Sets the SDL_VIDEODRIVER environment variable.  </dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Print a brief help overview.  </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>lierolibre mymod/LIERO.EXE</b></p>
<p>Reads game variables from a (potentially) modded EXE file, and reads game data from files in <i>mymod/</i>.</p>
<p><b>lierolibre -f mymod/LIERO.EXE -d /usr/share/games/lierolibre -w mymod_liero.cfg</b></p>
<p>Reads game variables from a (potentially) modded EXE file and writes them to a plain text config file (and starts the game).</p>
<p><b>lierolibre mymod_liero.cfg mydata</b></p>
<p>Reads game variables from a custom plain text config file, and reads the game data from another directory.</p>

 <h2>AUTHORS</h2>
<p>This manual page was written by Martin Erik Werner &lt;martinerikwerner@gmail.com&gt;</p>

 <h2>HISTORY</h2>
<p>Joosa Reikkinen &quot;Mets�nEl�imet&quot; <br/> created the original Liero game and graphics.</p>
<p>Erik Lindroos &quot;Gliptic&quot;, with help from Mario Carbajal &quot;basro&quot; <br/> re-created Liero as OpenLiero, which later became the official version of Liero.</p>
<p>Martin Erik Werner &quot;arand&quot; <br/> created lierolibre as a direct fork from Liero (OpenLiero).</p>
<p>&quot;sea&quot; <br/> created the replacement sounds used in lierolibre.</p>

 <h2>SEE ALSO</h2>
<p><b>lierolibre-extractgfx</b>(6) <b>lierolibre-packgfx</b>(6) <br/> <b>lierolibre-extractsounds</b>(6) <b>lierolibre-packsounds</b>(6) <br/> <b>lierolibre-extractlev</b>(6) <b>lierolibre-packlev</b>(6)</p>
