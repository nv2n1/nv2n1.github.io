---
title: "dMagnetic(6)"
name: "dmagnetic"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dmagnetic/"
description: "dMagnetic – A Magnetic Scrolls Interpreter"
---

<p><code>dMagnetic</code> – A Magnetic Scrolls Interpreter</p> <h2>INTRODUCTION</h2>
<p>You wake up on a sunny August morning with birds singing, and the air fresh and clear. However, your joints are stiff and you have not woken up in your bedroom as you would have expected. Trying to recall what happened the night before, you manage to piece together a few brief glimpses to give the following account...</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-mag</code> <var>MAGFILE.mag</var>] [<code>-gfx</code> <var>GFXFILE.gfx</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-msdosdir</code> <var>DIRECTORY/</var>] [<code>-vmode</code> <var>high_ansi2</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-tworsc</code> <var>DIRECTORY/TWO.RSC</var>] [<code>-vmode</code> <var>high_ansi</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-d64</code> <var>DIRECTORY/FILE1.d64,DIRECTORY/FILE2.d64</var>] [<code>-vmode</code> <var>sixel</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-amstradcpc</code> <var>DIRECTORY/FILE1.DSK,DIRECTORY/FILE2.DSK</var>] [<code>-vmode</code> <var>utf</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-spectrum</code> <var>DIRECTORY/DISKIMAGE.DSK</var>] [<code>-vmode</code> <var>none</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-archimedes</code> <var>DIRECTORY/DISKIMAGE.adf</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-atarixl</code> <var>DIRECTORY/FILE1.ATR,DIRECTORY/FILE2.ATR</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-appleii</code> <var>1.NIB,2.2MG,3.WOZ</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vrows</code> <var>ROWS</var>] [<code>-vcols</code> <var>COLUMNS</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>none</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>monochrome</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>low_ansi</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>low_ansi2</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>high_ansi</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>high_ansi2</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>utf</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>sixel</var>] [<code>-sres</code> <var>1024x768</var>] [<code>-sforce</code>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-valign</code> <var>left</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-savegames</code> <var>advanced</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-savegames</code> <var>classic</var>] <br/> </td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-vlog</code> <var>LOGFILE</var>] [<code>-vecho</code>]</td> </tr>
</table><table> <tr> <td><code>dMagnetic</code></td> <td>[<code>-help</code>] [<code>-helpini</code>] [<code>-nodoc</code>] [<code>-v</code>] [<code>-bsd</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dMagnetic</code> is an interpreter for classic text adventure games, or interactive fiction, such as &quot;The Pawn&quot; and &quot;The Guild of Thieves&quot;. The following games are being supported:</p>
<dl> 
<dt>The Pawn</dt> <dd style="width: auto;"> </dd> 
<dt>The Guild of Thieves</dt> <dd style="width: auto;"> </dd> 
<dt>Jinxter</dt> <dd style="width: auto;"> </dd> 
<dt>Fish!</dt> <dd style="width: auto;"> </dd> 
<dt>Myth</dt> <dd style="width: auto;"> </dd> 
<dt>Corruption</dt> <dd style="width: auto;"> </dd> 
<dt>Wonderland</dt> <dd style="width: auto;"> </dd>
</dl> <h2>GAME BINARIES</h2>
<p>Currently, binaries in the .mag and .gfx format from the magnetic scrolls memorial at https://msmemorial.if-legends.org/memorial.php are being supported. Once downloaded, their position has to be made available to <code>dMagnetic</code> by editing dMagnetic.ini first. <br/> Other possibilities are loading the games from original releases, such as</p>
<dl> 
<dt>the MS-DOS binaries</dt> <dd style="width: auto;"> </dd> 
<dt>the Magnetic Windows Resource Files</dt> <dd style="width: auto;"> </dd> 
<dt>the Commodore C64 images in the d64 format</dt> <dd style="width: auto;"> </dd> 
<dt>Amstrad CPC and Spectrum128 images in the DSK format</dt> <dd style="width: auto;"> </dd> 
<dt>Acorn Archimedes images in the ADF/ADL (aka ADFS) format</dt> <dd style="width: auto;"> </dd> 
<dt>AtariXL/Atari800 images in the ATR format</dt> <dd style="width: auto;"> </dd> 
<dt>Apple II images in the 2MG, NIB or WOZ format</dt> <dd style="width: auto;"> </dd>
</dl> <h2>STARTING THE GAME</h2>
<p>Once the game(s) have been downloaded, the .mag and .gfx files can be provided via</p>
<p><code>dMagnetic</code> -mag pawn.mag -gfx pawn.gfx</p>
<p>Alternatively, binaries from the MSDOS version of &quot;The Pawn&quot; or &quot;The Guild of Thieves&quot; can be used. The directory, in which they are, has to be provided via</p>
<p><code>dMagnetic</code> -msdosdir DIRECTORY/ -vmode high_ansi</p>
<p>It is recommended to use the [<code>-vmode</code> <var>high_ansi2</var>] option, since this renders the half-tone images slightly different.</p>
<p>A third option is to use the resource files from &quot;Wonderland&quot; or the magnetic scrolls collection. For this, the location of the file ending with &quot;TWO.RSC&quot; has to be provided.</p>
<p><code>dMagnetic</code> -tworsc DIRECTORY/TWO.RSC -vmode high_ansi <br/> <code>dMagnetic</code> -tworsc DIRECTORY/GTWO.RSC -vmode high_ansi -ega <br/> The names of the other resource files is being calculated from that. With the optional parameter -ega, the EGA versions of the pictures are being shown.</p>
<p>A fourth option is to use D64 image files from the Commodore 64 releases. They come in pairs, since both sides of the floppy disk were occupied. So the parameter requires a list of them, separated by komma:</p>
<p><code>dMagnetic</code> -d64 DIRECTORY/FILE1.d64,DIRECTORY/FILE2.d64 -vmode sixel</p>
<p>A fifth option is to use DSK image files from the Amstrad CPC releases. They come in pairs, since noth sides of the floppy disk were occupied. So the parameter requires a list of them, separated by komma:</p>
<p><code>dMagnetic</code> -amstradcpc DIRECTORY/FILE1.DSK,DIRECTORY/FILE2.DSK -vmode sixel</p>
<p>A sixth option is to use DSK image files from the Spectrum releases. Since this platform did not have the pictures, a single floppy disk was enough:</p>
<p><code>dMagnetic</code> -spectrum DIRECTORY/DISKIMAGE.DSK -vmode none</p>
<p>A seventh option is to use ADF/ADL/ADFS image files from the Acorn Archimedes releases.</p>
<p><code>dMagnetic</code> -archimedes DIRECTORY/DISKIMAGE.ADF</p>
<p>An eigth option is to use ATR image files from the AtariXL/Atari800 releases. Those come in pairs.</p>
<p><code>dMagnetic</code> -atarixl DIRECTORY/FILE1.ATR,DIRECTORY/FILE2.ATR</p>
<p>An ninth option is to use image files from the Apple II releases. <code>dMagnetic</code> can handle NIB, 2MG and WOZ. For this platform, up to three disks were used, so three floppy images are required.</p>
<p><code>dMagnetic</code> -appleii 1.NIB,2.NIB,3.NIB <br/> <code>dMagnetic</code> -appleii 1.2MG,2.2MG,3.2MG <br/> <code>dMagnetic</code> -appleii 1.WOZ,2.WOZ,3.WOZ</p>
<p>It is also possible to edit the dMagnetic.ini file and start a specific game, by using one of</p>
<p><code>dMagnetic</code> -ini dMagnetic.ini pawn <br/> <code>dMagnetic</code> -ini dMagnetic.ini guild <br/> <code>dMagnetic</code> -ini dMagnetic.ini jinxter <br/> <code>dMagnetic</code> -ini dMagnetic.ini corruption <br/> <code>dMagnetic</code> -ini dMagnetic.ini fish <br/> <code>dMagnetic</code> -ini dMagnetic.ini myth <br/> <code>dMagnetic</code> -ini dMagnetic.ini wonderland</p>
<p>When you see the prompt, the game is ready to accept your commands. For example EXAMINE CLOTHES. Or GO EAST. Or ASK KRONOS ABOUT THE WRISTBAND.</p> <h2>LEAVING THE GAME</h2>
<p>Type in &quot;QUIT&quot;. Duh!</p> <h2>SAVING/LOADING PROGRESS</h2>
<p>The game can be saved at any type by typing SAVE, and loaded by typing LOAD. Followed by a filename.</p>
<p>SAVE myprogress1.sav <br/> LOAD myprogress1.sav</p> <h2>TEXT ALIGNMENT</h2>
<p>Changing the alignment of the output text can be done with the .ini file or the commandline. <br/> <code>dMagnetic</code> <code>-valign</code> <var>left</var> <br/> <code>dMagnetic</code> <code>-valign</code> <var>block</var> <br/> <code>dMagnetic</code> <code>-valign</code> <var>right</var></p> <h2>GRAPHIC MODES</h2>
<p><code>dMagnetic</code> has been developed with ANSI-consoles in mind. To select a video output that best suits your needs, please try one of the following</p>
<p><code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>none</var>] <br/> <code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>monochrome</var>] <br/> <code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>monochrome_inv</var>] <br/> <code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>low_ansi</var>] <br/> <code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>low_ansi2</var>] <br/> <code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>high_ansi</var>] <br/> <code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>high_ansi2</var>] <br/> <code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>utf</var>]</p>
<p>To change the number of rows/columns to render the images, use</p>
<p><code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vcols</code> <var>COLUMNS</var>] <br/> <code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vrows</code> <var>ROWS</var>]</p>
<p>Sixels are a signalling mode for some terminal emulators (like mlterm, or xterm -ti vt340 , for example), that offer the possibility of drawing high resolution images. It can be selected with</p>
<p><code>dMagnetic</code> [<code>-ini</code> <var>ini-file</var>] [GAME] [<code>-vmode</code> <var>sixel</var>] [<code>-sres</code> <var>1024x768</var>] [<code>-sforce</code>]</p>
<p>where the -sres option offers a way to scale the images. The maximum allowed width is 4096 pixels. Instead of automatically using a matching aspect ratio, the -sforce option can be used to force the resolution.</p> <h2>GRAPHICS IN WONDERLAND AND THE MAGNETIC SCROLLS COLLECTION</h2>
<p>Before you can see the beautiful graphics in &quot;Wonderland&quot;, or from the Magnetic Scrolls Collection, you have to type in &quot;graphics&quot; to enable them.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>[<code>-bsd</code>] <br/> Shows the license.</p>
<p>[<code>--help</code>] <br/> Shows the detailed help.</p>
<p>[<code>--helpini</code>] <br/> Shows an example for a working dMagnetic.ini file.</p>
<p>[<code>-nodoc</code>] <br/> Allows playing without the original documentation.</p>
<p>[<code>-mag</code> <var>MAGFILE.mag</var>] [<code>-gfx</code> <var>GFXFILE.gfx</var>] <br/> [<code>-msdosdir</code> <var>DIRECTORY/</var>] <br/> [<code>-tworsc</code> <var>DIRECTORY/TWO.RSC</var>] <br/> [<code>-d64</code> <var>DIRECTORY/FILE1.d64,DIRECTORY/FILE2.d64</var>] <br/> [<code>-amstradcpc</code> <var>DIRECTORY/FILE1.DSK,DIRECTORY/FILE2.DSK</var>] <br/> [<code>-spectrum</code> <var>DIRECTORY/DISKIMAGES.DSK</var>] <br/> [<code>-archimedes</code> <var>DIRECTORY/DISKIMAGES.ADF</var>] <br/> [<code>-atarixl</code> <var>DIRECTORY/FILE1.ATR,DIRECTORY/FILE2.ATR</var>] <br/> [<code>-appleii</code> <var>1.NIB,2.2MG,3.WOZ</var>] <br/> <code>dMagnetic</code> is a Magnetic Scrolls Interpreter. To actually play the games, their binaries have to be provided. Either in the .mag and .gfx format from https://msmemorial.if-legends.org/magnetic.php, as the name of the directory in which the original MS-DOS version can be found, the location and the name of the second resource file TWO.RSC, as D64-images from the Commodore 64 releases, as DSK-images from the Amstrad/Schneider CPC releases, as DSK-images from the Spectrum releases, as ADF/ADL/ADFS images from the Acorn Archimedes releases, as ATR images from the AtariXL/Atari800 releases, or even as NIB/2MG/WOZ images from the Apple II releases.</p>
<p>[<code>-ini</code> <var>dMagnetic.ini pawn</var>] <br/> [<code>-ini</code> <var>dMagnetic.ini guild</var>] <br/> [<code>-ini</code> <var>dMagnetic.ini jinxter</var>] <br/> [<code>-ini</code> <var>dMagnetic.ini corruption</var>] <br/> [<code>-ini</code> <var>dMagnetic.ini fish</var>] <br/> [<code>-ini</code> <var>dMagnetic.ini pawn</var>] <br/> [<code>-ini</code> <var>dMagnetic.ini myth</var>] <br/> [<code>-ini</code> <var>dMagnetic.ini wonderland</var>] <br/> An alternative way to provide the location of the .mag and .gfx, the image files or the directory name, is through a dMagnetic.ini file. See helpini or dMagneticini(5) for an example of a working dMagnetic.ini file. <br/> IT SHOULD BE NOTED that the default location for dMagnetic.ini is in the user's home directory. If the file is located there, &quot;The Pawn&quot;, for example, can be started by typing <br/> <code>dMagnetic</code> pawn</p>
<p>[<code>-rmode</code> <var>pseudo</var>] [<code>-rseed</code> <var>SEED</var>] <br/> [<code>-rmode</code> <var>real</var>] <br/> Certain elements of the game rely on chance. For this, the virtual machine within <code>dMagnetic</code> offers two possibilities: Playing against a &quot;pseudo&quot; random generator, which results in a certain degree of determinism. On the other hand, playing with &quot;real&quot; random values from the operating system, allows for a completely new experience.</p>
<p>[<code>-savegames</code> <var>advanced</var>] <br/> [<code>-savegames</code> <var>classic</var>] <br/> Saving and restoring game states is a major part of playing interactive fiction. <code>dMagnetic</code> is capable of loading the &quot;classic&quot; formats, to allow players to continue their 30 year old game. However, it prefers the &quot;advanced&quot; format, which is more robust.</p>
<p>[<code>-vrows</code> <var>ROWS</var>] <br/> [<code>-vcols</code> <var>COLUMNS</var>] <br/> <code>dMagnetic</code> has been designed with terminal windows as main output in mind. The terminal window has a fixed number of rows and columns to print out text. Its size is limited, but it is used by <code>dMagnetic</code> to render the beautiful BEAUTIFUL pictures as well. To restrict the space in which they are rendered (in glorious ANSI art), those options can be used to set the upper limits.</p>
<p>[<code>-vecho</code>] <br/> When trying to run <code>dMagnetic</code> and redirecting the output into a file, the inputs are missing. This option reprints what was typed in, to allow for a spoilery script.</p>
<p>[<code>-vlog</code> <var>LOGFILE.log</var>] <br/> Sort of a travel journal, this option lets you write the commands that where typed into a file.</p>
<p>[<code>-vmode</code> <var>none</var>] <br/> [<code>-vmode</code> <var>monochrome</var>] <br/> [<code>-vmode</code> <var>low_ansi</var>] <br/> [<code>-vmode</code> <var>low_ansi2</var>] <br/> [<code>-vmode</code> <var>high_ansi</var>] <br/> [<code>-vmode</code> <var>high_ansi2</var>] <br/> [<code>-vmode</code> <var>utf</var>] <br/> [<code>-vmode</code> <var>sixel</var>] [<code>-sres</code> <var>1024x768</var>] [<code>-sforce</code>] <br/> This option allows for selecting a different mode to render the images, should the actual one prove to be unsuitable for the preferred terminal program.</p>
<p>[<code>-version</code>] <br/> Shows the current version of <code>dMagnetic</code></p> <h2>BUGS</h2>
<p>Report bugs to ⟨dettus@dettus.net⟩. Make sure to include DMAGNETIC somewhere in the subject.</p> <h2>AUTHOR</h2>
<p>Written by Thomas Dettbarn</p> <h2>SEE ALSO</h2>
<p>dMagneticini(5)</p>
