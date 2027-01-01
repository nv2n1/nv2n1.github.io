---

title: "scrot(1)"
name: "scrot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scrot/"
description: "scrot – command line screen capture utility"
---

<p><b>scrot </b>- command line screen capture utility <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>scrot [-bcfhimopuvz] [-a X,Y,W,H] [-C NAME] [-D DISPLAY] [-d SEC] [-e CMD]
      [-k OPT] [-l STYLE] [-M NUM] [-n OPTS] [-q NUM] [-s OPTS] [-t % | WxH]
      [-w NUM] [[-F] FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>scrot</b> (SCReenshOT) is a simple command line screen capture utility, it uses imlib2 to grab and save images.</p>
<p><b>scrot</b> has many useful features:</p> <ul> <li>Support for multiple image formats: JPG, PNG, GIF, and others.</li> <li>The screenshot's quality is configurable.</li> <li>It is possible to capture a specific window or a rectangular area on the screen.</li>
</ul> <p>Because <b>scrot</b> is a command line utility, it can easily be scripted and put to novel uses. For instance, <b>scrot</b> can be used to monitor an X server in absence.</p>
<p><b>scrot</b> is free software under the MIT-feh license.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-a</b>, <b>--autoselect</b> <i>X,Y,W,H</i></b></dt> 
<dd>Non-interactively choose a rectangle starting at position X,Y and of W by H resolution.</dd> 
<dt><b><b>-b</b>, <b>--border</b></b></dt> 
<dd>When selecting a window, grab the WM's border too. Use with <b>-s</b> to raise the focus of the window.</dd> 
<dt><b><b>-C</b>, <b>--class</b> <i>NAME</i></b></dt> 
<dd><i>NAME</i> is a window class name. Associative with <b>-k</b>.</dd> 
<dt><b><b>-c</b>, <b>--count</b></b></dt> 
<dd>Display a countdown when used with <b>-d</b>.</dd> 
<dt><b><b>-D</b>, <b>--display</b> <i>DISPLAY</i></b></dt> 
<dd><i>DISPLAY</i> is the display to use; see <b><a href="/docs/linux/man/7-x/">X</a></b>(7).</dd> 
<dt><b><b>-d</b>, <b>--delay</b> [b]<i>SEC</i></b></dt> 
<dd>Wait <i>SEC</i> seconds before taking a shot. When given the `b` prefix, e.g `<b>-d</b> b8`, the delay will be applied before selection.</dd> 
<dt><b><b>-e</b>, <b>--exec</b> <i>CMD</i></b></dt> 
<dd>Execute <i>CMD</i> on the saved image.</dd> 
<dt><b><b>-F</b>, <b>--file</b> <i>FILE</i></b></dt> 
<dd>Specify the output file. If <i>FILE</i> is &quot;-&quot;, <b>scrot</b> will output the image to stdout. The filename is expanded according to the format specified in SPECIAL STRINGS. The output file may be specified through the <b>-F</b> option, or as a non-option argument.</dd> 
<dt><b><b>-f</b>, <b>--freeze</b></b></dt> 
<dd>Freeze the screen when <b>-s</b> is used.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Display help and exit.</dd> 
<dt><b><b>-i</b>, <b>--ignorekeyboard</b></b></dt> 
<dd>Don't exit for keyboard input. ESC still exits.</dd> 
<dt><b><b>-k</b>, <b>--stack</b>[=<i>OPT</i>]</b></dt> 
<dd>Capture stack/overlapped windows and join them. A running Composite Manager is needed for it to work correctly. <i>OPT</i> is optional join letter: v/h (vertical/horizontal). Default: h</dd> 
<dt><b><b>-l</b>, <b>--line</b> <i>STYLE</i></b></dt> 
<dd><i>STYLE</i> indicates the style of the line when the <b>-s</b> option is used; see SELECTION <i>STYLE</i>.</dd> 
<dt><b><b>-M</b>, <b>--monitor</b> <i>NUM</i></b></dt> 
<dd>Capture Xrandr monitor number <i>NUM</i>.</dd> 
<dt><b><b>-m</b>, <b>--multidisp</b></b></dt> 
<dd>For multiple heads, screenshot all of them in order.</dd> 
<dt><b><b>-o</b>, <b>--overwrite</b></b></dt> 
<dd>By default <b>scrot</b> does not overwrite the output <i>FILE</i>, use this option to enable it.</dd> 
<dt><b><b>-p</b>, <b>--pointer</b></b></dt> 
<dd>Capture the mouse pointer.</dd> 
<dt><b><b>-q</b>, <b>--quality</b> <i>NUM</i></b></dt> 
<dd><i>NUM</i> must be within [1, 100]. A higher value represents better quality image and a lower value represents worse quality image. Effect of this flag depends on the file format, see COMPRESSION QUALITY section. Default: 75.</dd> 
<dt><b><b>-s</b>, <b>--select</b>[=<i>OPTS</i>]</b></dt> 
<dd>Interactively select a window or rectangle with the mouse, use the arrow keys to resize. See the <b>-l</b> and <b>-f</b> options. <i>OPTS</i> it's optional; see SELECTION MODE</dd> 
<dt><b><b>-t</b>, <b>--thumb</b> % | <i>WxH</i></b></dt> 
<dd>Also generate a thumbnail. The argument represents the thumbnail's resolution: if the argument is a single number, it is a percentage of the full size screenshot's resolution; if it is 2 numbers separated by an &quot;x&quot; character, it is a resolution. If one of the resolution's dimensions is 0, it is replaced by a number that maintains the full size screenshot's aspect ratio. Examples: 10, 25, 320x240, 500x200, 100x0, 0x480.</dd> 
<dt><b><b>-u</b>, <b>--focused</b>, <b>--focussed</b></b></dt> 
<dd>Use the currently focused window.</dd> 
<dt><b><b>-v</b>, <b>--version</b></b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b><b>-w</b>, <b>--window</b> WID</b></dt> 
<dd>Window identifier to capture. WID must be a valid identifier (see <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1)).</dd> 
<dt><b><b>-Z</b>, <b>--compression</b> LVL</b></dt> 
<dd>Compression level to use, LVL must be within [0, 9]. Higher level compression provides lower file size at the cost of slower encoding/saving speed. Effect of this flag depends on the file format, see COMPRESSION QUALITY section. Default: 7.</dd> 
<dt><b><b>-z</b>, <b>--silent</b></b></dt> 
<dd>Prevent beeping.</dd> 
<dt><b><b>--format</b> FMT</b></dt> 
<dd>Specify the output file format. E.g &quot;<b>--format</b> png&quot;. If no format is specified, <b>scrot</b> will use the file extension to determine the format. If filename does not have an extension either, then PNG will be used as fallback.</dd> 
<dt><b><b>--list-options</b>[=<i>OPT</i>]</b></dt> 
<dd>List all program options. If argument is &quot;tsv&quot; it outputs a TAB separated list intended for scripts. Default is &quot;human&quot;. Note that the tsv format is not stable and may change in the future.</dd>
</dl> <h2>SPECIAL STRINGS</h2>
<p><b>-e</b>, <b>-F</b> and <i>FILE</i> parameters can take format specifiers that are expanded by <b>scrot</b> when encountered. There are two types of format specifier: Characters preceded by a '%' are interpreted by <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). The second kind are internal to <b>scrot</b> and are prefixed by '$'. The following specifiers are recognised by <b>scrot</b>:</p>

<pre>    $$   A literal '$'.
    $a   The system's hostname.
    $F   The output file format.
    $f   The image's path (may be relative, ignored when used in the filename).
    $h   The image's height.
    $m   The thumbnail's path (may be relative, ignored when used in the filename).
    $n   The image's basename (ignored when used in the filename).
    $p   The image's pixel size.
    $s   The image's size in bytes (ignored when used in the filename).
    $t   The image's file format (ignored when used in the filename).
    $w   The image's width.
    $W   The name of the window (only for --select, --focused and --window).
    \n   A literal newline (ignored when used in the filename).
</pre><p>Example:</p>
<pre>    $ scrot '%Y-%m-%d_$wx$h.png' -e 'du -h $f'
</pre><p>This would create a PNG file with a name similar to 2000-10-30_2560x1024.png and show the disk-usage with <b><a href="/docs/linux/man/1-du/">du</a></b>(1).</p><h2>SELECTION MODE</h2>
<p>When using <b>-s</b>, optionally you can indicate the action to perform with the selection area. Some actions allow optional parameters too.</p>

<pre>    capture             Capture the selection area, this action is by default and
                        does not need to be specified.
    hole                Highlight the selected area overshadowing the rest of the capture.
    hide,IMAGE          Hide the selection area by drawing an area of color (or image) over it.
                        Optionally indicate name of the image to use as cover.
                        Image has priority over color.
    blur,AMOUNT         Blurs the selection area.
                        Optionally you can specify the amount of blur.
                        Amount must be within [1, 30]. Default: 18.
</pre><p>In modes 'hole' and 'hide' the color of the area is indicated by 'color' property of the line style and the opacity of the color (or image) is indicated by property 'opacity', SELECTION <i>STYLE</i></p><p>If the 'hide' mode uses an image that does not have an alpha channel, the opacity parameter will be ignored and it will be drawn fully opaque.</p>
<p>Examples:</p>

<pre>    $ scrot --select=hide
    $ scrot -shole --line color=&quot;Dark Salmon&quot;,opacity=200
    $ scrot -sblur,10
    $ scrot -shide,stamp.png --line opacity=120
</pre> <h2>SELECTION STYLE</h2>
<p>When using <b>-s</b>, you can indicate the style of the line with <b>-l</b>.</p>
<p><b>-l</b> takes a comma-separated list of specifiers as argument:</p>

<pre>    style=STYLE     STYLE is either &quot;solid&quot; or &quot;dash&quot; without quotes.
    width=NUM       NUM is a pixel count within [1, 8].
    color=&quot;COLOR&quot;   Color is a hexadecimal HTML color code or the name of
                    a color. HTML color codes are composed of a pound
                    sign '#' followed by a sequence of 3 2-digit
                    hexadecimal numbers which represent red, green, and
                    blue respectively. Examples: #FF0000 (red), #E0FFFF
                    (light cyan), #000000 (black).
    opacity=NUM     NUM is within [0, 255]. 255 means 100% opaque, 0 means
                    100% transparent. For the opacity of the line, this is only
                    effective if the compositor supports _NET_WM_WINDOW_OPACITY.
    mode=MODE       MODE can be &quot;auto&quot;, &quot;edge&quot; or &quot;classic&quot; without quotes.
                    edge is the new selection, classic uses the old one.
                    &quot;auto&quot; uses &quot;edge&quot; if -f flag isn't active, &quot;classic&quot;
                    otherwise. &quot;edge&quot; ignores the style specifier, &quot;classic&quot;
                    ignores the opacity specifier.
</pre><p>Without the <b>-l</b> option, a default style is used:</p>
<pre>    mode=auto,style=solid,opacity=100
</pre><p>The default width is automatically derived from the display DPI.</p><p>Example:</p>

<pre>    $ scrot -l style=dash,width=3,color=&quot;red&quot; -s
</pre> <h2>COMPRESSION QUALITY</h2>
<p>For lossless formats (e.g PNG), the quality options is ignored. For lossy formats where the quality and compression are tied together (e.g JPEG), compression will be ignored. And for image formats where quality and compression can be independently set (e.g WebP, JXL), both flags are respected.</p> <h2>EXAMPLES</h2>
<p>Following are a couple examples of using <b>scrot</b> with other utilities.</p>
<p>Copying screenshot to clipboard using <b><a href="/docs/linux/man/1-xclip/">xclip</a></b>(1):</p>

<pre>  $ scrot - | xclip -selection clipboard -target image/png
</pre><p>Taking a screenshot and optimizing its size with <b><a href="/docs/linux/man/1-optipng/">optipng</a></b>(1):</p>
<pre>  $ scrot -e 'optipng -o4 $f'
</pre><p>Selecting a window by PID with <b>xdo</b>(1):</p>
<pre>  $ scrot -w $(xdo id -p PID)
</pre><p>Taking a screenshot and annotating it with <b><a href="/docs/linux/man/1-imagemagick/">ImageMagick</a></b>(1):</p>
<pre>  $ scrot - | magick - -pointsize 64 -gravity North -annotate +16+16 'hello, world!' out.png
</pre> <h2>AUTHOR</h2>
<p><b>scrot</b> was originally developed by Tom Gilbert.</p>
<p>Currently, source code is maintained by volunteers. Newer versions are available at https://github.com/resurrecting-open-source-projects/<b>scrot</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-imagemagick/">ImageMagick</a></b>(1) <b><a href="/docs/linux/man/1-optipng/">optipng</a></b>(1) <b><a href="/docs/linux/man/1-xclip/">xclip</a></b>(1) <b>xdo</b>(1) <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1)</p>
