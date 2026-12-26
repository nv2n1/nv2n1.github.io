---

title: "gifsicle(1)"
name: "gifsicle"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gifsicle/"
description: "gifsicle – manipulates GIF images and animations"
---

<p>gifsicle – manipulates GIF images and animations</p> <h2>SYNOPSIS</h2>
<pre><code>gifsicle [options, frames, and filenames]...</code></pre><h2>DESCRIPTION</h2>
<p><b>gifsicle</b> creates, edits, manipulates, and prints information about GIF images and animations.</p>
<p><b>Gifsicle</b> normally processes input GIF files according to its command line options and writes the result to the standard output. The <b>-i</b><b></b><b></b> option, for example, tells <b>gifsicle</b> to interlace its inputs:</p>
 <pre><b>gifsicle -i &lt; pic.gif &gt; interlaced-pic.gif</b></pre> <p>By default, <b>gifsicle</b> combines two or more input files into a “flipbook” animation:</p>
 <pre><b>gifsicle pic1.gif pic2.gif pic3.gif &gt; animation.gif</b></pre> <p>Use options like <b>--delay</b>, <b>--loopcount</b>, and <b>--optimize</b> to tune your animations.</p>
<p>To modify GIF files in place, use the <b>--batch</b><b></b><b></b> option. With <b>--batch</b>,<b></b><b></b> <b>gifsicle</b> will modify the files you specify instead of writing a new file to the standard output. To interlace all the GIFs in the current directory, you could say:</p>
 <pre><b>gifsicle --batch -i *.gif</b></pre> <p>New users may want to skip to the Examples section at the end.</p> <h2>CONCEPT INDEX</h2>
<p>Concepts are on the left, relevant <b>gifsicle</b> options are on the right.</p>

<dl> 
<dt>Animations, changing</dt> 
<dd>frame selections, frame changes, etc.</dd> 
<dt>   disposal</dt> 
<dd><b>--disposal</b></dd> 
<dt>   looping</dt> 
<dd><b>--loopcount</b></dd> 
<dt>   portions of</dt> 
<dd>frame selections</dd> 
<dt>   smaller</dt> 
<dd><b>--optimize</b>, <b>--colors</b>, <b>--lossy</b></dd> 
<dt>   speed</dt> 
<dd><b>--delay</b></dd> 
<dt>Bad output</dt> 
<dd><b>--careful</b></dd> 
<dt>Background color</dt> 
<dd><b>--background</b></dd> 
<dt>Colors, changing</dt> 
<dd><b>--change-color</b>, <b>--use-colormap</b>, <b>--dither</b>, <b>--transform-colormap</b></dd> 
<dt>   reducing number</dt> 
<dd><b>--colors</b>, <b>--dither</b>, <b>--gamma</b></dd> 
<dt>Comments</dt> 
<dd><b>--comment</b></dd> 
<dt>Extensions</dt> 
<dd><b>--extension</b>, <b>--app-extension</b>, <b>--extension-info</b></dd> 
<dt>File size</dt> 
<dd><b>--optimize</b>, <b>--unoptimize</b>, <b>--colors</b>, <b>--lossy</b></dd> 
<dt>Image transformations</dt> 
 
<dt>   cropping</dt> 
<dd><b>--crop</b>, <b>--crop-transparency</b></dd> 
<dt>   flipping</dt> 
<dd><b>--flip-*</b></dd> 
<dt>   resizing</dt> 
<dd><b>--resize</b>, <b>--scale</b></dd> 
<dt>   rotating</dt> 
<dd><b>--rotate-*</b></dd> 
<dt>Grayscale</dt> 
<dd><b>--use-colormap</b></dd> 
<dt>Interlacing</dt> 
<dd><b>--interlace</b></dd> 
<dt>Positioning frames</dt> 
<dd><b>--position</b></dd> 
<dt>Screen, logical</dt> 
<dd><b>--logical-screen</b></dd> 
<dt>Selecting frames</dt> 
<dd>frame selections (like <b>'#0'</b>)</dd> 
<dt>Transparency</dt> 
<dd><b>--transparent</b></dd> 
<dt>Warnings</dt> 
<dd><b>--no-warnings</b></dd>
</dl> <h2>COMMAND LINE</h2>
<p><b>gifsicle</b>'s command line consists of GIF input files and options. Most options start with a dash (-) or plus (+); frame selections, a kind of option, start with a number sign (#). Anything else is a GIF input file.</p>
<p><b>gifsicle</b> reads and processes GIF input files in order. If no GIF input file is given, or you give the special filename ‘-’, it reads from the standard input.</p>
<p><b>gifsicle</b> exits with status 0 if there were no errors and status 1 otherwise.</p> <h2>OPTIONS</h2>
<p>Every option has a long form, ‘<b>--long-descriptive-name</b>’. You don't need to type the whole long descriptive name, just enough to make it unambiguous.</p>
<p>Some options also have a short form, ‘<b>-X</b>’. You can combine short options if they don't take arguments: ‘<b>-IIb</b>’ is the same as ‘<b>-I -I -b</b>’. But be careful with options that do take arguments: ‘<b>-cblah</b>’ means ‘<b>-c blah</b>’, not ‘<b>-c -b -l -a -h</b>’.</p>
<p>Many options also have a converse, ‘<b>--no-option</b>’, which turns off the option. You can turn off a short option ‘<b>-X</b>’ by saying ‘<b>+X</b>’ instead.</p> <h3>Mode Options</h3>
<p>Mode options tell <b>gifsicle</b> what kind of output to generate. There can be at most one, and it must precede any GIF inputs.</p>
<dl> 
<dt><b>--merge</b>, <b>-m</b><b></b></dt> 
<dd>Combine all GIF inputs into one file with multiple frames and write that file to the standard output. This is the default mode.</dd> 
<dt><b>--batch</b>, <b>-b</b><b></b></dt> 
<dd>Modify each GIF input in place by reading and writing to the same filename. (GIFs read from the standard input are written to the standard output.)</dd> 
<dt><b>--explode</b>, <b>-e</b><b></b></dt> 
<dd>Create an output GIF for each frame of each input file. The output GIFs are named ‘xxx.000’, ‘xxx.001’, and so on, where ‘xxx’ is the name of the input file (or whatever you specified with ‘<b>--output</b>’) and the numeric extension is the frame number.</dd> 
<dt><b>--explode-by-name</b>, <b>-E</b><b></b></dt> 
<dd>Same as <b>--explode</b>,<b></b><b></b> but write any named frames to files ‘xxx.<i>name</i>’ instead of ‘xxx.<i>frame-number</i>’. Frames are named using the ‘<b>--name</b>’ option.</dd>
</dl> <h3>General Options</h3>
<p>General options control the information <b>gifsicle</b> prints and where it writes its output. The info options and <b>--verbose</b><b></b><b></b> can be turned off with ‘<b>--no-X</b>’.</p>

<dl> 
<dt><b>--info</b>, <b>-I</b><b></b></dt> 
<dd>Print a human-readable description of each input GIF to the standard output, or whatever file you specify with <b>-o</b>.<b></b><b></b> This option suppresses normal output, and cannot be combined with mode options like <b>--batch</b>.<b></b><b></b> If you give two <b>--info</b><b></b><b></b> or <b>-I</b><b></b><b></b> options, however, information is printed to standard error, and normal output takes place as usual.  </dd> 
<dt><b>--color-info</b>, <b>--cinfo</b><b></b></dt> 
<dd>Like <b>--info</b>,<b></b><b></b> but also print information about input files' colormaps.  </dd> 
<dt><b>--extension-info</b>, <b>--xinfo</b><b></b></dt> 
<dd>Like <b>--info</b>,<b></b><b></b> but also print any unrecognized GIF extensions in a <b><a href="/docs/linux/man/1-hexdump/">hexdump</a></b>(1)-like format.  </dd> 
<dt><b>--size-info</b>, <b>--sinfo</b><b></b></dt> 
<dd>Like <b>--info</b>,<b></b><b></b> but also print information about compressed image sizes.  </dd> 
<dt><b>--help</b>, <b>-h</b><b></b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><i><b>-o </b><i>file</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--output </b><i>file</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Send output to <i>file</i>. The special filename ‘-’ means the standard output.  </dd> 
<dt><b>--verbose</b>, <b>-V</b><b></b></dt> 
<dd>Print progress information (files read and written) to standard error.  </dd> 
<dt><b>--no-warnings</b>, <b>-w</b><b></b></dt> 
<dd>Suppress all warning messages.  </dd> 
<dt><b>--no-ignore-errors</b><b></b><b></b></dt> 
<dd>Exit with status 1 when encountering a very erroneous GIF. Default is to muddle on.  </dd> 
<dt><b>--version</b><b></b><b></b></dt> 
<dd>Print the version number and some short non-warranty information and exit.  </dd> 
<dt><b>--careful</b><b></b><b></b></dt> 
<dd>Write slightly larger GIFs that avoid bugs in some other GIF implementations. Some Java and Internet Explorer versions cannot display the correct, minimal GIFs that Gifsicle produces. Use the <b>--careful</b><b></b><b></b> option if you are having problems with a particular image.  </dd> 
<dt><b>--conserve-memory</b><b></b><b></b></dt> 
<dd>Conserve memory usage at the expense of processing time. This may be useful if you are processing large GIFs on a computer without very much memory. Or say <b>--no-conserve-memory</b>.<b></b><b></b>  </dd> 
<dt><b>--nextfile</b><b></b><b></b></dt> 
<dd>Allow input files to contain multiple concatenated GIF images. If a filename appears multiple times on the command line, <b>gifsicle</b> will read a new image from the file each time. This option can help scripts avoid the need for temporary files. For example, to create an animated GIF with three frames with different delays, you might run &quot;<b>gifsicle</b> <b>--nextfile -d10 - -d20 - -d30 - &gt; out.gif</b>&quot; and write the three GIF images, in sequence, to <b>gifsicle</b>'s standard input.  </dd> 
<dt><b>--multifile</b><b></b><b></b></dt> 
<dd>Like <b>--nextfile</b>,<b></b><b></b> but read <i>as many GIF images as possible</i> from each file. This option is intended for scripts. For example, to merge an unknown number of GIF images into a single animation, run &quot;<b>gifsicle</b> <b>--multifile - &gt; out.gif</b>&quot; and write the GIF images, in sequence, to <b>gifsicle</b>'s standard input. Any frame selections apply only to the last file in the concatenation.</dd>
</dl> <h3>Frame Selections</h3>
<p>A frame selection tells <b>gifsicle</b> which frames to use from the current input file. They are useful only for animations, as non-animated GIFs only have one frame. Here are the acceptable forms for frame specifications.</p>

<dl> 
<dt><b>#</b><i>num</i></dt> 
<dd>Select frame <i>num</i>. (The first frame is ‘<b>#0</b>’. Negative numbers count backwards from the last frame, which is ‘<b>#-1</b>’.)</dd> 
<dt><b>#</b><i>num1</i><b>-</b><i>num2</i></dt> 
<dd>Select frames <i>num1</i> through <i>num2</i>.</dd> 
<dt><b>#</b><i>num1</i><b>-</b></dt> 
<dd>Select frames <i>num1</i> through the last frame.</dd> 
<dt><b>#</b><i>name</i></dt> 
<dd>Select the frame named <i>name</i>.</dd>
</dl>
<p>The ‘#’ character has special meaning for many shells, so you generally need to quote it.</p>
<p>For example,</p> <pre><b>gifsicle happy.gif &quot;#0&quot;</b></pre><p>uses the first frame from happy.gif;</p><pre><b>gifsicle happy.gif &quot;#0-2&quot;</b></pre><p>uses its first three frames; and</p><pre><b>gifsicle happy.gif &quot;#-1-0&quot;</b></pre><p>uses its frames in reverse order (starting from frame #-1 -- the last frame -- and ending at frame #0 -- the first).</p><p>The action performed with the selected frames depends on the current mode. In merge mode, only the selected frames are merged into the output GIF. In batch mode, only the selected frames are modified; other frames remain unchanged. In explode mode, only the selected frames are exploded into output GIFs.</p> <h3>Frame Change Options</h3>
<p>Frame change options insert new frames into an animation or replace or delete frames that already exist. Some things -- for example, changing one frame in an animation -- are difficult to express with frame selections, but easy with frame changes.</p>
<dl> 
<dt><i><b>--delete </b><i>frames</i></i><i> [</i><i><i>frames</i></i><i>...]</i><i><i></i></i></dt> 
<dd>Delete <i>frames</i> from the input GIF.</dd> 
<dt><i><b>--insert-before </b><i>frame other-GIFs</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Insert <i>other-GIFs</i> before <i>frame</i> in the input GIF.</dd> 
<dt><i><b>--append </b><i>other-GIFs</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Append <i>other-GIFs</i> to the input GIF.</dd> 
<dt><i><b>--replace </b><i>frames other-GIFs</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Replace <i>frames</i> from the input GIF with <i>other-GIFs</i>.</dd> 
<dt><b>--done</b></dt> 
<dd>Complete the current set of frame changes.</dd>
</dl>
<p>The <i>frames</i> arguments are frame selections (see above). These arguments always refer to frames from the <i>original</i> input GIF. So, if ‘a.gif’ has 3 frames and ‘b.gif’ has one, this command</p> <pre><b>gifsicle a.gif --delete &quot;#0&quot; --replace &quot;#2&quot; b.gif</b></pre><p>will produce an output animation with 2 frames: ‘a.gif’ frame 1, then ‘b.gif’.</p><p>The <i>other-GIFs</i> arguments are any number of GIF input files and frame selections. These images are combined in merge mode and added to the input GIF. The <i>other-GIFs</i> last until the next frame change option, so this command replaces the first frame of ‘in.gif’ with the merge of ‘a.gif’ and ‘b.gif’:</p> <pre><b>gifsicle -b in.gif --replace &quot;#0&quot; a.gif b.gif</b></pre> <p>This command, however, replaces the first frame of ‘in.gif’ with ‘a.gif’ and then processes ‘b.gif’ separately:</p> <pre><b>gifsicle -b in.gif --replace &quot;#0&quot; a.gif --done b.gif</b></pre> <p>Warning: You shouldn't use both frame selections and frame changes on the same input GIF.</p> <h3>Image Options</h3>
<p>Image options modify input images -- by changing their interlacing, transparency, and cropping, for example. Image options have three forms: ‘<b>--X</b>’, ‘<b>--no-X</b>’, and ‘<b>--same-X</b>’. The ‘<b>--X</b>’ form selects a value for the feature, the ‘<b>--no-X</b>’ form turns off the feature, and the ‘<b>--same-X</b>’ form means that the feature's value is copied from each input. The default is always ‘<b>--same-X</b>’. For example, <b>--background=</b>&quot;#0000FF&quot;<b></b><b></b> sets the background color to blue, <b>--no-background</b><b></b><b></b> turns the background color off (by setting it to 0), and <b>--same-background</b><b></b><b></b> uses input images' existing background colors. You can give each option multiple times; for example,</p> <pre><b>gifsicle -b -O2 -i a.gif --same-interlace b.gif c.gif</b></pre><p>will make ‘a.gif’ interlaced, but leave ‘b.gif’ and ‘c.gif’ interlaced only if they were already.</p>
<dl> 
<dt><i><b>-B </b><i>color</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--background </b><i>color</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the output GIF's background to <i>color</i>. The argument can have the same forms as in the <b>--transparent</b><b></b><b></b> option below.  </dd> 
<dt><i><b>--crop </b><i>x1</i></i><i>,</i><i><i>y1</i></i><i>-</i><i><i>x2</i>,<i>y2</i></i></dt> 
 
<dt><i><b>--crop </b><i>x1</i></i><i>,</i><i><i>y1</i></i><i>+</i><i><i>width</i>x<i>height</i></i></dt> 
<dd>Crop the following input frames to a smaller rectangular area. The top-left corner of this rectangle is (<i>x1</i>,<i>y1</i>); you can give either the lower-right corner, (<i>x2</i>,<i>y2</i>), or the width and height of the rectangle. In the <i>x1</i>,<i>y1</i>+<i>width</i>x<i>height</i> form, <i>width</i> and <i>height</i> can be zero or negative. A zero dimension means the cropping area goes to the edge of the image; a negative dimension brings the cropping area that many pixels back from the image edge. For example, <b>--crop</b> 2,2+-2x-2<b></b><b></b> will shave 2 pixels off each side of the input image. Cropping happens before any rotation, flipping, resizing, or positioning.  </dd> 
<dt><b>--crop-transparency</b><b></b><b></b></dt> 
<dd>Crop any transparent borders off the following input frames. This happens after any cropping due to the <b>--crop</b><b></b><b></b> option. It works on the raw input images; for example, any transparency options have not yet been applied.  </dd> 
<dt><b>--flip-horizontal</b><b></b><b></b></dt> 
 
<dt><b>--flip-vertical</b><b></b><b></b></dt> 
<dd>Flip the following frames horizontally or vertically.  </dd> 
<dt><b>-i</b><b></b><b></b></dt> 
 
<dt><b>--interlace</b><b></b><b></b></dt> 
<dd>Turn interlacing on.  </dd> 
<dt><i><b>-S </b><i>width</i></i><i>x</i><i><i>height</i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--logical-screen </b><i>width</i></i><i>x</i><i><i>height</i></i><i></i><i><i></i></i></dt> 
<dd>Set the output logical screen to <i>width</i>x<i>height</i>. <b>--no-logical-screen</b><b></b><b></b> sets the output logical screen large enough to include all output frames, while <b>--same-logical-screen</b><b></b><b></b> sets the output logical screen large enough to include all input logical screens. <b>--screen</b><b></b><b></b> is a synonym for <b>--logical-screen</b>.<b></b><b></b>  </dd> 
<dt><i><b>-p </b><i>x</i>,<i>y</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--position </b><i>x</i>,<i>y</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the following frames' positions to (<i>x</i>,<i>y</i>). <b>--no-position</b><b></b><b></b> means <b>--position</b> 0,0.<b></b><b></b> Normally, <i><b>--position </b><i>x</i>,<i>y</i></i><i></i><i><i></i></i><i></i><i><i></i></i> <i>places every succeeding frame exactly at </i><i>x</i>,<i>y</i>. However, if an entire animation is input, <i>x</i>,<i>y</i> is treated as the position for the animation.  </dd> 
<dt><b>--rotate-90</b><b></b><b></b></dt> 
 
<dt><b>--rotate-180</b><b></b><b></b></dt> 
 
<dt><b>--rotate-270</b><b></b><b></b></dt> 
<dd>Rotate the following frames by 90, 180, or 270 degrees. <b>--no-rotate</b><b></b><b></b> turns off any rotation.  </dd> 
<dt><i><b>-t </b><i>color</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--transparent </b><i>color</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Make <i>color</i> transparent in the following frames. <i>Color</i> can be a colormap index (0-255), a hexadecimal color specification (like &quot;#FF00FF&quot; for magenta), or slash- or comma-separated red, green and blue values (each between 0 and 255).</dd>
</dl> <h3>Extension Options</h3>
<p>Extension options add non-visual information to the output GIF. This includes names, comments, and generic extensions.</p>

<dl> 
<dt><i><b>--app-extension </b><i>app-name</i></i><i> </i><i><i>extension</i></i><i></i><i><i></i></i></dt> 
<dd>Add an application extension named <i>app-name</i> and with the value <i>extension</i> to the output GIF. <b>--no-app-extensions</b><b></b><b></b> removes application extensions from the input images.  </dd> 
<dt><i><b>-c </b><i>text</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--comment </b><i>text</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Add a comment, <i>text</i>, to the output GIF. The comment will be placed before the next frame in the stream. <b>--no-comments</b><b></b><b></b> removes comments from the input images.  </dd> 
<dt><i><b>--extension </b><i>number</i></i><i> </i><i><i>extension</i></i><i></i><i><i></i></i></dt> 
<dd>Add an extension numbered <i>number</i> and with the value <i>extension</i> to the output GIF. <i>Number</i> can be in decimal, octal, hex, or it can be a single character like ‘n’, whose ASCII value is used. <b>--no-extensions</b><b></b><b></b> (or <b>+x</b>)<b></b><b></b> removes extensions from the input images.  </dd> 
<dt><i><b>-n </b><i>text</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--name </b><i>text</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the next frame's name to <i>text</i>. This name is stored as an extension in the output GIF (extension number 0xCE, followed by the characters of the frame name). <b>--no-names</b><b></b><b></b> removes name extensions from the input images.</dd>
</dl> <h3>Animation Options</h3>
<p>Animation options apply to GIF animations, or to individual frames in GIF animations. As with image options, most animation options have three forms, ‘<b>--X</b>’, ‘<b>--no-X</b>’, and ‘<b>--same-X</b>’, and you can give animation options multiple times; for example,</p> <pre><b>gifsicle -b a.gif -d50 &quot;#0&quot; &quot;#1&quot; -d100 &quot;#2&quot; &quot;#3&quot;</b></pre><p>sets the delays of frames 0 and 1 to 50, and frames 2 and 3 to 100.</p>
<dl> 
<dt><i><b>-d </b><i>time</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--delay </b><i>time</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the delay between frames to <i>time</i> in hundredths of a second.  </dd> 
<dt><i><b>-D </b><i>method</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--disposal </b><i>method</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the disposal method for the following frames to <i>method</i>. A frame's disposal method determines how a viewer should remove the frame when it's time to display the next. <i>Method</i> can be a number between 0 and 7 (although only 0 through 3 are generally meaningful), or one of these names: <b>none</b> (leave the frame visible for future frames to build upon), <b>asis</b> (same as &quot;none&quot;), <b>background</b> (or <b>bg</b>) (replace the frame with the background), or <b>previous</b> (replace the frame with the area from the previous displayed frame). <b>--no-disposal</b><b></b><b></b> means <b>--disposal</b>=<b>none</b>.<b></b>  </dd> 
<dt><b>-l</b>[<i>count</i>]<b></b><b></b></dt> 
 
<dt><b>--loopcount</b>[=<i>count</i>]<b></b><b></b></dt> 
<dd>Set the Netscape loop extension to <i>count</i>. <i>Count</i> is an integer, or <b>forever</b> to loop endlessly. If you supply a <b>--loopcount</b><b></b><b></b> option without specifying <i>count</i>, Gifsicle will use <b>forever</b>. <b>--no-loopcount</b><b></b><b></b> (the default) turns off looping. <p>Set the loop count to one less than the number of times you want the animation to run. An animation with <b>--no-loopcount</b><b></b><b></b> will show every frame once; <b>--loopcount</b>=1<b></b><b></b> will loop once, thus showing every frame twice; and so forth. Note that <b>--loopcount</b>=0<b></b><b></b> is equivalent to <b>--loopcount</b>=forever,<b></b><b></b> not <b>--no-loopcount</b>.<b></b><b></b></p>  </dd> 
<dt><b>-O</b>[<i>level</i>]<b></b><b></b></dt> 
 
<dt><b>--optimize</b>[=<i>level</i>]<b></b><b></b></dt> 
<dd>Attempt to shrink the file sizes of GIF animations. <i>Level</i> determines how much optimization is done; higher levels take longer, but may have better results. There are currently three levels:  </dd>
</dl> <dl> 
<dt><b>-O1</b><b></b><b></b></dt> 
<dd>Store only the changed portion of each image. This is the default.</dd> 
<dt><b>-O2</b><b></b><b></b></dt> 
<dd>Store only the changed portion of each image, and use transparency.</dd> 
<dt><b>-O3</b><b></b><b></b></dt> 
<dd>Try several optimization methods (usually slower, sometimes better results).  </dd>
</dl>
<p>Other optimization flags provide finer-grained control.</p>

<dl> 
<dt><b>-Okeep-empty</b><b></b><b></b></dt> 
<dd>Preserve empty transparent frames (they are dropped by default).  </dd>
</dl>
<p>You may also be interested in other options for shrinking GIFs, such as <b>-k</b>,<b></b><b></b> <b>--lossy</b>,<b></b><b></b> and <b>--no-extensions</b>.<b></b><b></b> Note that <b>-O</b><b></b><b></b> does not guarantee to shrink file size, and in rare cases, even <b>-O3</b><b></b><b></b> may actually enlarge file size.</p> 
<dl> 
<dt><i><b>-U </b><i></i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--unoptimize </b><i></i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Unoptimize GIF animations into an easy-to-edit form. <p>GIF animations are often optimized (see <b>--optimize</b>)<b></b><b></b> to make them smaller and faster to load, which unfortunately makes them difficult to edit. <b>--unoptimize</b><b></b><b></b> changes optimized input GIFs into unoptimized GIFs, where each frame is a faithful representation of what a user would see at that point in the animation.</p> </dd>
</dl><h3>Image Transformation Options</h3>
<p>Image transformation options apply to entire GIFs as they are read or written. They can be turned off with ‘<b>--no-option</b>’.</p>

<dl> 
<dt><i><b>--resize </b><i>width</i></i><i>x</i><i><i>height</i></i><i></i><i><i></i></i></dt> 
<dd>Resize the output GIF to the given <i>width</i> and <i>height</i>. If <i>width</i> or <i>height</i> is an underscore ‘_’, that dimension is chosen so that the aspect ratio remains unchanged. Resizing happens after all input frames have been combined and before optimization. Resizing uses logical screen dimensions; if the input stream has an unusual logical screen (many GIF displayers ignore logical screens), you may want to provide <b>--no-logical-screen</b><b></b><b></b> (or <b>+S</b>)<b></b><b></b> to reset it so <b>gifsicle</b> uses image dimensions instead. See also <b>--resize-method</b>.<b></b><b></b>  </dd> 
<dt><i><b>--resize-width </b><i>width</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--resize-height </b><i>height</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Resize to a given width or height, preserving aspect ratio. Equivalent to <i><b>--resize </b><i>width</i></i><i>x_</i><i><i></i></i><i></i><i><i></i></i> <i>or</i> <i><b>--resize </b><i></i></i><i>_x</i><i><i>height</i></i><i>.</i><i><i></i></i>  </dd> 
<dt><i><b>--resize-fit </b><i>width</i></i><i>x</i><i><i>height</i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--resize-touch </b><i>width</i></i><i>x</i><i><i>height</i></i><i></i><i><i></i></i></dt> 
<dd>Resize the output GIF to fit a rectangle with dimensions <i>width</i>x<i>height</i>. The aspect ratio remains unchanged. The <b>--resize-fit</b><b></b><b></b> option only shrinks the image -- no resize is performed if the GIF already fits within the rectangle. The <b>--resize-touch</b><b></b><b></b> option may shrink or grow the image; the output GIF will have width <i>width</i>, height <i>height</i>, or both. Either <i>width</i> or <i>height</i> may be an underscore ‘_’, which leaves that dimension unconstrained.  </dd> 
<dt><i><b>--resize-fit-width </b><i>width</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--resize-fit-height </b><i>height</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--resize-touch-width </b><i>width</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--resize-touch-height </b><i>height</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Like <i><b>--resize-fit </b><i></i></i><i></i><i><i></i></i><i></i><i><i></i></i> <i>and</i> <b>--resize-touch</b>,<b></b><b></b> but constrains only one dimension.  </dd> 
<dt><i><b>--resize-geometry </b><i>geometry</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Resize to a geometry specification as used in ImageMagick and GraphicsMagick. <i>Geometry</i> should match ‘<i>width</i>x<i>height</i>[%][!][^][&lt;][&gt;]’, where <i>width</i> and <i>height</i> are integers (or underscores, ‘_’, which leaves that dimension unconstrained). The suffixes mean:</dd>
</dl> <dl> 
<dt><b>%</b><b></b><b></b></dt> 
<dd>Treat the dimensions as percentages of the current size.</dd> 
<dt><b>!</b><b></b><b></b></dt> 
<dd>Resize to given dimensions ignoring original aspect ratio.</dd> 
<dt><b>&lt;</b><b></b><b></b></dt> 
<dd>Resize only if the image is smaller than the specified size.</dd> 
<dt><b>&gt;</b><b></b><b></b></dt> 
<dd>Resize only if the image is larger than the specified size.</dd> 
<dt><b>^</b><b></b><b></b></dt> 
<dd>Dimensions are treated as minimum rather than maximum values.</dd>
</dl> 
<dl> 
<dt><i><b>--scale </b><i>Xfactor</i></i><i>[x</i><i><i>Yfactor</i></i><i>]</i><i><i></i></i></dt> 
<dd>Scale the output GIF's width and height by <i>Xfactor</i> and <i>Yfactor</i>. If <i>Yfactor</i> is not given, it defaults to <i>Xfactor</i>. Scaling happens after all input frames have been combined and before optimization.  </dd> 
<dt><i><b>--resize-method </b><i>method</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the method used to resize images. The ‘sample’ method runs very quickly, but when shrinking images, it produces noisy results. The ‘mix’ method is somewhat slower, but produces better-looking results. The default method is currently ‘mix’.</dd>
</dl> 
<p>Details: The resize methods differ most when shrinking images. The ‘sample’ method is a point sampler: each pixel position in the output image maps to exactly one pixel position in the input. When shrinking, full rows and columns from the input are dropped. The other methods use all input pixels, which generally produces better-looking images. The ‘box’ method, a box sampler, is faster than the more complex filters and produces somewhat sharper results, but there will be anomalies when shrinking images by a small amount in one dimension. (Some output pixels will correspond to exactly 1 input row or column, while others will correspond to exactly 2 input rows or columns.) The ‘mix’ method is a full bilinear interpolator. This is slower and produces somewhat blurrier results, but avoids anomalies.</p>

<p>Gifsicle also supports more complex resamplers, including Catmull-Rom cubic resampling (‘catrom’), the Mitchell-Netravali filter (‘mitchell’), a 2-lobed Lanczos filter (‘lanczos2’), and a 3-lobed Lanczos filter (‘lanczos3’). These filters are slower still, but can give sharper, better results.</p> 
<dl> 
<dt><i><b>--resize-colors </b><i>n</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Allow Gifsicle to add intermediate colors when resizing images. Normally, Gifsicle's resize algorithms use input images' color palettes without changes. When shrinking images with very few colors (e.g., pure black-and-white images), adding intermediate colors can improve the results. Example: <i><b>--resize-colors </b><i>64</i></i><i></i><i><i></i></i><i></i><i><i></i></i> <i>allows Gifsicle to add intermediate colors for images that have fewer</i> <i>than 64 input colors.</i></dd>
</dl> <h3>Color Options</h3>
<p>Color options apply to entire GIFs as they are read or written. They can be turned off with ‘<b>--no-option</b>’.</p>

<dl> 
<dt><i><b>-k </b><i>num</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><i><b>--colors </b><i>num</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Reduce the number of distinct colors in each output GIF to <i>num</i> or less. <i>Num</i> must be between 2 and 256. This can be used to shrink output GIFs or eliminate any local color tables. <p>Normally, an adaptive group of colors is chosen from the existing color table. You can affect this process with the <b>--color-method</b><b></b><b></b> option or by giving your own colormap with <b>--use-colormap</b>.<b></b><b></b> Gifsicle may need to add an additional color (making <i>num</i>+1 in all) if there is transparency in the image.</p>  </dd> 
<dt><i><b>--color-method </b><i>method</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Determine how a smaller colormap is chosen. ‘<b>diversity</b>’, the default, is <b><a href="/docs/linux/man/1-xv/">xv</a></b>(1)'s diversity algorithm, which uses a strict subset of the existing colors and generally produces good results. ‘<b>blend-diversity</b>’ is a modification of this: some color values are blended from groups of existing colors. ‘<b>median-cut</b>’ is the median cut algorithm described by Heckbert. <b>--method</b><b></b><b></b> is a synonym for <b>--color-method</b>.<b></b><b></b>  </dd> 
<dt><i><b>-f </b><i></i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
 
<dt><b>--dither</b>[=<i>method</i>]<b></b><b></b></dt> 
<dd>When <b>--dither</b><b></b><b></b> is on and the colormap is changed, combinations of colors are used to approximate missing colors. This looks better, but makes bigger files and can cause animation artifacts, so it is off by default. <p>Specify a dithering method with the optional <i>method</i> argument. The default method, ‘<b>floyd-steinberg</b>’, uses Floyd-Steinberg error diffusion. This usually looks best, but can cause animation artifacts, because dithering choices will vary from frame to frame. The ‘<b>atkinson</b>’ method uses Atkinson error diffusion, which is a variant of Floyd-Steinberg. It offers a more localized dithering pattern, which can be useful for images with large areas of solid color. Gifsicle also supports ordered dithering methods that avoid animation artifacts. The ‘<b>ro64</b>’ method uses a large, random-looking pattern and generally produces good results. The ‘<b>o3</b>’, ‘<b>o4</b>’, and ‘<b>o8</b>’ methods use smaller, more regular patterns. The ‘<b>ordered</b>’ method chooses a good ordered dithering algorithm. For special effects, try the halftone methods ‘<b>halftone</b>’, ‘<b>squarehalftone</b>’, and ‘<b>diagonal</b>’.</p> <p>Some methods take optional parameters using commas. The halftone methods take a cell size and a color limit: ‘<b>halftone,10,3</b>’ creates 10-pixel wide halftone cells where each cell uses up to 3 colors.</p>  </dd> 
<dt><i><b>--gamma </b><i>gamma</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Set the color space/gamma correction to <i>gamma</i>, which can be a real number, ‘<b>srgb</b>’ (the default), or ‘<b>oklab</b>’. Roughly speaking, higher numbers exaggerate shadows and lower numbers exaggerate highlights. The default color space is standard sRGB, which usually works well. (Its effects are similar to <b>--gamma</b>=2.2.) Gifsicle uses gamma correction when choosing a color palette (<b>--colors</b>), when dithering (<b>--dither</b>), and when computing color errors during lossy compression (<b>--lossy</b>).  </dd> 
<dt><b>--lossy</b>[=<i>lossiness</i>]<b></b><b></b></dt> 
<dd>Alter image colors to shrink output file size at the cost of artifacts and noise. <i>Lossiness</i> determines how many artifacts are allowed; higher values can result in smaller file sizes, but cause more artifacts. The default <i>lossiness</i> is 20. <p>Gifsicle uses the color space set by <b>--gamma</b> to evaluate artifacts. If unsatisfied with the operation of <b>--lossy</b>, try another color space, such as <b>--gamma</b>=1.</p>  </dd> 
<dt><i><b>--change-color </b><i>color1</i></i><i> </i><i><i>color2</i></i><i></i><i><i></i></i></dt> 
<dd>Change <i>color1</i> to <i>color2</i> in the following input GIFs. (The <i>color</i> arguments have the same forms as in the <b>-t</b><b></b><b></b> option.) Change multiple colors by giving the option multiple times. Color changes don't interfere with one another, so you can safely swap two colors with <b>‘<b>--change-color</b></b><i><b> color1 color2</b></i><b><b> --change-color</b></b><i><b> color2 color1</b></i><b><b></b>’.</b> They all take effect as an input GIF is read. <b>--no-change-color</b><b></b><b></b> cancels all color changes.  </dd> 
<dt><i><b>--transform-colormap </b><i>command</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd><i>Command</i> should be a shell command that reads from standard input and writes to standard output. Each colormap in the output GIF is translated into text colormap format (see <b>--use-colormap</b><b></b><b></b> below) and piped to the command. The output that command generates (which should also be in text colormap format) will replace the input colormap. The replacement doesn't consider color matching, so pixels that used color slot <i>n</i> in the input will still use color slot <i>n</i> in the output.  </dd> 
<dt><i><b>--use-colormap </b><i>colormap</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Change the image to use <i>colormap</i>. Each pixel in the image is changed to the closest match in <i>colormap</i> (or, if <b>--dither</b><b></b><b></b> is on, to a dithered combination of colors in <i>colormap</i>). <i>Colormap</i> can be <b>web</b> for the 216-color “Web-safe palette”; <b>gray</b> for grayscale; <b>bw</b> for black-and-white; or the name of a file. That file should either be a text file (the format is described below) or a GIF file, whose global colormap will be used. If <b>--colors=<i>N</i></b><i></i><b><i></i></b><i></i><b><i></i></b><i></i> <i>is also given, an</i> <i>N</i>-sized subset of <i>colormap</i> will be used. <p>Text colormap files use this format:</p>  </dd>
</dl> <pre>; each non-comment line represents one color, &quot;red green blue&quot;
; each component should be between 0 and 255
0 0 0            ; like this
255 255 255
; or use web hex notation
#ffffff          ; like this</pre> <dl> 
<dt><i><b>--use-exact-colormap </b><i>colormap</i></i><i></i><i><i></i></i><i></i><i><i></i></i></dt> 
<dd>Same as <b>--use-colormap,</b><b></b><b></b> but the output GIF will use <i>colormap</i> as is, rather than reordering it and dropping unused colors.</dd>
</dl> <h2>EXAMPLES</h2>
<p>First, let's create an animation, ‘anim.gif’:</p>
 <pre><b>gifsicle a.gif b.gif c.gif d.gif &gt; anim.gif</b></pre> <p>This animation will move very quickly: since we didn't specify a delay, a browser will cycle through the frames as fast as it can. Let's slow it down and pause .5 seconds between frames, using the <b>--delay</b><b></b><b></b> option.</p>
 <pre><b>gifsicle --delay 50 a.gif b.gif c.gif d.gif &gt; anim.gif</b></pre> <p>If we also want the GIF to loop three times, we can use <b>--loopcount</b>:<b></b><b></b></p>
 <pre><b>gifsicle -d 50 --loop=3 a.gif b.gif c.gif d.gif &gt; anim.gif</b></pre> <p>(Rather than type <b>--delay</b><b></b><b></b> again, we used its short form, <b>-d</b>.<b></b><b></b> Many options have short forms; you can see them by running ‘<b>gifsicle --help</b>’. We also abbreviated <b>--loopcount</b><b></b><b></b> to <b>--loop</b>,<b></b><b></b> which is OK since no other option starts with ‘loop’.)</p>
<p>To explode ‘anim.gif’ into its component frames:</p>
 <pre><b>gifsicle --explode anim.gif</b>
<b>ls anim.gif*</b>
anim.gif  anim.gif.000  anim.gif.001  anim.gif.002  anim.gif.003</pre> <p>To optimize ‘anim.gif’:</p>
 <pre><b>gifsicle -b -O2 anim.gif</b></pre> <p>To change the second frame of ‘anim.gif’ to ‘x.gif’:</p>
 <pre><b>gifsicle -b --unoptimize -O2 anim.gif --replace &quot;#1&quot; x.gif</b></pre> <p><b>--unoptimize</b><b></b><b></b> is used since ‘anim.gif’ was optimized in the last step. Editing individual frames in optimized GIFs is dangerous without <b>--unoptimize</b>;<b></b><b></b> frames following the changed frame could be corrupted by the change. Of course, this might be what you want.</p>
<p>Note that <b>--unoptimize</b><b></b><b></b> and <b>--optimize</b><b></b><b></b> can be on simultaneously. <b>--unoptimize</b><b></b><b></b> affects <i>input</i> GIF files, while <b>--optimize</b><b></b><b></b> affects <i>output</i> GIF files.</p>
<p>To print information about the first and fourth frames of ‘anim.gif’:</p>
 <pre><b>gifsicle -I &quot;#0&quot; &quot;#3&quot; &lt; anim.gif</b></pre> <p>To make black the transparent color in all the GIFs in the current directory, and also print information about each:</p>
 <pre><b>gifsicle -bII --trans &quot;#000000&quot; *.gif</b></pre> <p>Giving <b>-I</b><b></b><b></b> twice forces normal output to occur. With only one <b>-I</b>,<b></b><b></b> the GIFs would not be modified.</p>
<p>To change ‘anim.gif’ to use a 64-color subset of the Web-safe palette:</p>
 <pre><b>gifsicle -b --colors=64 --use-col=web anim.gif</b></pre> <p>To make a dithered black-and-white version of ‘anim.gif’:</p>
 <pre><b>gifsicle --dither --use-col=bw anim.gif &gt; anim-bw.gif</b></pre> <p>To overlay one GIF atop another -- producing a one-frame output GIF that looks like the superposition of the two inputs -- use <b>gifsicle</b> twice:</p>
 <pre><b>gifsicle bottom.gif top.gif | gifsicle -U &quot;#1&quot; &gt; result.gif</b></pre> <h2>BUGS</h2>
<p>Some optimized output GIFs may appear incorrectly on some GIF implementations (for example, Java's); see the <b>--careful</b><b></b><b></b> option.</p>
<p>Please email suggestions, additions, patches and bugs to ekohler@gmail.com.</p> <h2>SEE ALSO</h2>
<p>For a tutorial on GIF images and animations, you might try some of the resources listed on-line at webreference.com: <br/> http://www.webreference.com/authoring/graphics/animation.html</p> <h2>AUTHORS</h2>
<p>Eddie Kohler &lt;ekohler@gmail.com&gt; <br/> http://www.read.seas.harvard.edu/~kohler/ <br/> He wrote it.</p>
<p>Anne Dudfield &lt;annied@frii.com&gt; <br/> http://www.frii.com/~annied/ <br/> She named it.</p>
<p>Hans Dinsen-Hansen &lt;dino@danbbs.dk&gt; <br/> http://www.danbbs.dk/~dino/ <br/> Adaptive tree method for GIF writing.</p>
<p>Kornel Lesin´ski <br/> <b>--lossy</b><b></b><b></b> option.</p>
<p>http://www.lcdf.org/gifsicle/ <br/> The <b>gifsicle</b> home page.</p>
