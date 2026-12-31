---

title: "sm(1)"
name: "sm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sm/"
description: "sm – Displays a short text fullscreen"
---

<p>sm – Displays a short text fullscreen</p> <h2>SYNOPSIS</h2>
<pre><code>sm [ OPTIONS ] [ text | - ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Screen Message</b> will display a given multi-line message as large as possible, fullscreen and black on white. You can specify the text either when launching sm, or edit it while the program is running.</p>
<p>After a short timeout, the text entry and the quit button will disappear, leaving nothing on the screen but the entered text. To continue entering text, just start typing or (left-)click anywhere on the screen.</p>
<p>To clear the displayed text, press Escape.</p>
<p>To invert the colors of the text and the background, press Ctrl-I.</p>
<p>To quit the program, press Ctrl-Q, or Escape twice, or click the &quot;Quit&quot;-button.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>[ <i>text</i> | <b>-</b> ]</dt> 
<dd>Text to display at start up. Defaults to &quot;:-)&quot;. If &quot;<b>-</b>&quot; is passed to sm, it will read the text to display from the standard input, see <b>REMOTE CONTROLLING SM</b>.</dd> 
<dt><b>-f, --foreground=</b><i>colordesc</i></dt> 
<dd>Define a different color to use for the foreground of the text to display than black. The text string can be in any of the forms accepted by XParseColor; these include name for a color from rgb.txt, such as DarkSlateGray, or a hex specification such as #3050b2 or #35b.</dd> 
<dt><b>-b, --background=</b><i>colordesc</i></dt> 
<dd>Define a different color to use for the background of the text to display than white. For possible values, see above.</dd> 
<dt><b>-i, --invert</b></dt> 
<dd>Switch the roles for foreground and background colors. Useful if you prefer white-on-black.</dd> 
<dt><b>-n, --font=</b><i>fontspec</i></dt> 
<dd>Define a different font to use than the default sans-serif font of your system. The fontspec be the complete name for a truetype font (like &quot;DejaVu Sans&quot; or &quot;Bitstream Vera Serif&quot;) or just a short font family specification (&quot;serif&quot;, &quot;sans-serif&quot;).</dd> 
<dt><b>-r, --rotate=</b><i>rotation</i></dt> 
<dd>Rotates the display by rotation*90 degrees counter-clock-wise. So -r 1 rotates the display to the left, and -r 2 puts it upside down.</dd> 
<dt><b>-a, --align=</b><i>alignment</i></dt> 
<dd>Aligns the text centered (-a 0), left (-a 1) or right (-a 2).</dd> 
<dt><b>--</b></dt> 
<dd>(Double dash) End option parsing. This is used to be able to actually hand over text that starts of with an dash.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>This option will give you a short usage message summarizing the recognized options and quits.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>This prints the project name together with its version number quits.  </dd>
</dl> <h2>REMOTE CONTROLLING SM</h2>
<p>If sm is called with <b>-</b> as a command line argument, it will read the text to be shown from the standard input. It will read the input until it reaches the end of the file, or the form feed character <b>\f</b>, and show the input read so far at once. Newline characters at the beginning or the end are ignored. The input is assumed to be UTF-8 encoded (see <b><a href="/docs/linux/man/7-utf8/">utf8</a></b>(7)).</p>
<p>This can be used to create automatic displays of changing data or similar tricks. For example, the following command will create a simple digital watch:</p>
<p><b>(while sleep 1; do date +%T; printf \\f; done) | sm -</b></p>

 <h2>AUTHOR</h2>
<p>This manual page was written by Joachim Breitner &lt;mail@joachim-breitner.de&gt; and updated by Gerfried Fuchs &lt;rhonda@deb.at&gt; to reflect additions for commandline option handling.</p>
