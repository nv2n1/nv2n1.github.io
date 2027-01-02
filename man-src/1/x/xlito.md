---
title: "xlito(1)"
name: "xlito"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xlito/"
description: "xlito – Append/Delete/Show a Trailing Option string in a file. (XLoadImageTrailingOptions)"
---

<p>xlito – Append/Delete/Show a Trailing Option string in a file. (XLoadImageTrailingOptions)</p> <h2>SYNOPSIS</h2>
<pre><code>xlito [option] [string] files ...</code></pre><h2>DESCRIPTION</h2>
<p><i>xlito</i> (XLoadImageTrailingOptions) is a utility that provides a file format independent way of marking image files with the appropriate options to display correctly. It does this by appending to a file, a string specified by the user. The string is marked with some magic numbers so that it can be extracted by a program that knows what to look for. Since almost all image files have some sort of image dimension information in the file, the programs that load or manipulate these files generally do not look beyond the point at which they have read the complete image, so trailing information is safely be hidden. If appending this information causes trouble with other utilities, it can simply be deleted.</p>
<p>Appropriate version of <i>xloadimage</i> (ie. <i>xli 1.00</i>) will recognise these trailing options at the end of the image files, and will treat the embedded string as if it were a sequence of command line <i>Image Options</i>. Any <i>Global Options</i> will be ignored, and unlike command line <i>image Options,</i> <i>Trailing Options</i> are never propagated to other images.</p>
<p>Old versions of <i>xloadimage</i> (3.01 or less) can be made forward compatible by using the <i>-x</i> option to pull the trailing options out of the image files, and put them on the command line where <i>xloadimage</i> can see them.</p> <h2>OPTIONS</h2>
<p>The default behavior is to display the trailing option strings (if any) of the files on the argument line. The following options change the behavior of <i>xlito:</i></p>
<dl> 
<dt>-c <i>option_string file_name ...</i></dt> 
<dd>This adds or changes the embedded string to <i>option_string</i>. The string will have to be quoted if it is composed of more than one word.</dd> 
<dt>-d <i>file_name ...</i></dt> 
<dd>Delete any embedded trailing option strings in the given files.</dd> 
<dt>-x <i>file_name ...</i></dt> 
<dd>Process the files and create a command line string suitable for use by <i>xloadimage.</i> Arguments starting with <i>-</i> are echoed, arguments not starting with <i>-</i> are treated as files and any trailing options strings are echoed followed by the file name. The <i>xloadimage</i> option <i>-name</i> is treated correctly.</dd>
</dl> <h2>EXAMPLES</h2>
<p>If fred.gif has the wrong aspect ratio, then it might need viewing with the <i>xloadimage</i> options:</p>
<p>xloadimage -yzoom 130 fred.gif</p>
<p>This option can then be appended to the file by:</p>
<p>xlito -c &quot;-yzoom 130&quot; fred.gif</p>
<p>and from then on some new versions of xloadimage will get the appropriate options from the image file itself. Old versions of <i>xloadimage</i> can be made to work by using:</p>
<p>xloadimage `xlito -x fred.gif`</p>
<p>This can be made transparent by using a script containing something like:</p>
<p>xloadimage `xlito -x $∗`</p>
<p>The script could be called <i>xli</i> for instance.</p>
<p>The options can be deleted with:</p>
<p>xlito -d fred.gif</p> <h2>AUTHOR</h2>
<pre>Graeme Gill
Labtam Australia
graeme@labtam.oz.au</pre> <h2>MAINTAINER</h2>
<pre>smar@reptiles.org</pre> <h2>COMPATIBILITY WITH IMAGE FILES</h2>
<p>Some image files are actually ascii files that are used in other contexts. X Bitmap files are an example. They are formatted as 'C' style #defines and an initialised array of characters, so that they can be included in 'C' source code. Adding trailing options would therefore render the file unusable with a compiler, since it will get a syntax error on the railing option string and the magic numbers. The solution to this is that xlito will ignore a certain amount (a few hundred bytes) after the trailing options, and uses a padding of 20 bytes before the trailing options. These two areas will be maintained when changing an existing trailing option. In the case of an X bitmap then, the solution is to edit the file and place the embedded string in some 'C' comments:</p>
<p>eg: say the file starts as: <br/> #define tt_width 4 <br/> #define tt_height 4 <br/> static char tt_bits[] = { <br/> 0x08, 0x02, 0x04, 0x01};</p>
<p>and you add a trailing options: <br/> #define tt_width 4 <br/> #define tt_height 4 <br/> static char tt_bits[] = { <br/> 0x08, 0x02, 0x04, 0x01}; <br/> 01234567890123456789XXX xloadimage trailing options XXX0007&quot;-smooth&quot;0007XXX <br/> xloadimage trailing options XXX</p>
<p>Then the trailing options can be commented out: <br/> #define tt_width 4 <br/> #define tt_height 4 <br/> static char tt_bits[] = { <br/> 0x08, 0x02, 0x04, 0x01}; <br/> /∗234567890123456789XXX xloadimage trailing options XXX0007&quot;-smooth&quot;0007XXX <br/> xloadimage trailing options XXX ∗/</p> <h2>BUGS</h2>
<p>xlito doesn't cope with compressed files. A files will need uncompressing, the options added, and then compressing again.</p>
