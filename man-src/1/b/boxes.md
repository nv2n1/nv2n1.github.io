---

title: "boxes(1)"
name: "boxes"
section: "1"
letter: "b"
url: "/docs/linux/man/1-boxes/"
description: "boxes – text mode box and comment drawing filter"
---

<p>boxes – text mode box and comment drawing filter</p> <h2>SYNOPSIS</h2>
<pre><code>boxes [options] [infile [outfile]]</code></pre><h2>DESCRIPTION</h2>
<p><i>Boxes</i> is a text filter which can draw any kind of box around its input text. Box design choices range from simple boxes to complex ASCII art. A box can also be removed and repaired, even if it has been badly damaged by editing of the text inside. Since boxes may be open on any side, <i>boxes</i> can also be used to create regional comments in any programming language. New box designs can be added and shared by appending to a configuration file.</p>
<p><i>boxes</i> is a command line tool, but also integrates with any text editor that supports filters. The <i>boxes</i> website has examples on how to configure editor integration for various text editors: <br/> &lt;URL:https://boxes.thomasjensen.com/editors.html&gt;</p> <h2>OPTIONS</h2>
<p>Options offered by <i>boxes</i> are the following:</p>
<dl> 
<dt><b>-a</b> <i>format</i>, <b>--align</b>=<i>format</i></dt> 
<dd>Alignment/positioning of text inside box. This option takes a format string argument which is read from left to right. The format string may not contain whitespace and must consist of one or more of the following components: <p><i>h<i>x</i></i> <i>- horizontal alignment of the input text block inside a box. Possible values</i> <i>for</i> <i>x</i> are <i>l</i> (ell, for left alignment), <i>c</i> (center), or <i>r</i> (right). This does not affect the justification of text lines within the input text block (use the <i>j</i> argument instead). <br/> <i>v<i>x</i></i> <i>- vertical alignment of the input text block inside a box. Possible values</i> <i>for</i> <i>x</i> are <i>t</i> (for top alignment), <i>c</i> (center), or <i>b</i> (bottom). <br/> <i>j<i>x</i></i> <i>- justification of lines within the input text block. Possible values for</i> <i>x</i> are <i>l</i> (ell, for left justification), <i>c</i> (center), or <i>r</i> (right). This does not affect the alignment of the input text block itself within the box. Use the <i>h</i> and <i>v</i> arguments for input text block positioning.</p> <p>Short hand notations (can be combined with the above arguments): <br/> <i>l</i> (ell) - short for <i>h<i>l</i><i>v</i><i>c</i><i>j</i><i>l</i></i> <br/> <i>c</i> - short for <i>h<i>c</i><i>v</i><i>c</i><i>j</i><i>c</i></i> <br/> <i>r</i> - short for <i>h<i>r</i><i>v</i><i>c</i><i>j</i><i>r</i></i></p> <p>The default for <b>-a</b> is <i>h<i>l</i><i>v</i><i>t.</i></i></p> </dd> 
<dt><b>-c</b> <i>string</i>, <b>--create</b>=<i>string</i></dt> 
<dd>Command line design definition for simple cases. The argument of this option is the definition for the &quot;west&quot; (W) shape. The defined shape must consist of exactly one line, i.e. no multi-line shapes are allowed. The <b>-c</b> option is intended as a shortcut for those cases where simple regional comments are to be created, which only need a certain character or sequence of characters to be placed in front of every line. In such cases, it is much more convenient to simply specify <b>-c</b> than to do a complete design definition in one's config file, where the only shape defined is the west shape. <br/> This option implies a <b>-d</b> and does not access the config file. <b>-c</b> may of course be used in conjunction with any of the other options. By default, <b>-c</b> is not specified.</dd> 
<dt><b>--color</b>, <b>--no-color</b></dt> 
<dd>Printing of color codes. Box designs and the text inside a box may contain ANSI color codes, sometimes called &quot;escape sequences&quot;. In this way, boxes and text can be colored. <br/> Whether these escape sequences are printed by <i>boxes</i> is normally determined by the terminal capabilities (default). Using <b>--color</b>, <i>boxes</i> can be told to always output escape sequences even if it thinks the terminal may not understand them. Using <b>--no-color</b>, escape sequences will never be printed. <p>Of course, even with <b>--color<b>,</b></b> <b>a box will only appear colored if it is already defined with colors. In case</b> <b>you want to auto-color some text that isn't yet, take a look at</b> <i>lolcat<b>.</b></i> <br/> These options consider all escape sequences to be color codes. Any other escape sequences present will be printed or removed along with the color codes.</p> </dd> 
<dt><b>-d</b> <i>string</i>, <b>--design</b>=<i>string</i></dt> 
<dd>Design selection. The one argument of this option is the name of the design to use, which may either be a design's primary name or any of its alias names.</dd> 
<dt><b>-e</b> <i>eol</i>, <b>--eol</b>=<i>eol</i></dt> 
<dd>Override line terminator. <i>eol</i> can be <i>CR<i>,</i></i> <i>LF<i>, or</i></i> <i>CRLF<i>.</i></i> <i>The default is to use the system-specific line terminator, which means</i> <i>CRLF</i> on Windows, and <i>LF</i> otherwise. This option should only be used in an emergency, because normally the system-specific line terminator will be just fine. This option is considered experimental, and may go away in a future version of <i>boxes<i>.</i></i> <i>Let us know in &lt;URL:https://github.com/ascii-boxes/boxes/issues/60&gt; if you</i> <i>think we should keep it.</i></dd> 
<dt><b>-f</b> <i>string</i>, <b>--config</b>=<i>string</i></dt> 
<dd>Use alternate config file. The one argument of this option is the name of a valid <i>boxes</i> config file. The argument of <b>-f</b> can also be a directory which contains a configuration file. More information on this topic below in the CONFIGURATION FILE section.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>-i</b> <i>string</i>, <b>--indent</b>=<i>string</i></dt> 
<dd>Indentation mode. Possible arguments are <i>text</i> (indent text inside of box), <i>box</i> (indent box, not text inside of box), or <i>none</i> (throw away indentation). Arguments may be abbreviated. The default is <i>box<i>.</i></i></dd> 
<dt><b>-k</b> <i>bool</i>, <b>--kill-blank</b>, <b>--no-kill-blank</b></dt> 
<dd>Kill leading/trailing blank lines on removal. The value of <i>bool</i> is either <i>true</i> or <i>false<b>.</b></i> <b>This option only takes effect in connection with</b> <b>-r<b>.</b></b> <b>If set to</b> <i>true<b>,</b></i> <b>leading and trailing blank lines will be removed from the</b> <b>output. If set to</b> <i>false<b>,</b></i> <b>the entire content of the former box is returned.</b> <b>The default is</b> <i>false<b>,</b></i> <b>if both the top and the bottom part of the box are open, as is the case with</b> <b>most regional comments. If the box's design defines a top part or a bottom</b> <b>part, the default is</b> <i>true<b>.</b></i></dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List designs. Produces a listing of all available box designs in the config file, along with a sample box and information about its creator. Also checks the syntax of the entire config file. If used in conjunction with <b>-d<b>,</b></b> <b>displays detailed information about the specified design.</b></dd> 
<dt><b>-m</b>, <b>--mend</b></dt> 
<dd>Mend box. This removes a (potentially broken) box as with <b>-r<b>,</b></b> <b>and redraws it afterwards. The mended box is drawn according to the</b> <b>options given. This may be important to know when it comes to restoring</b> <b>padding, indentation, etc. for the mended box. Implies</b> <b>-k</b> <i>false<b>.</b></i></dd> 
<dt><b>-n</b> <i>encoding</i>, <b>--encoding</b>=<i>encoding</i></dt> 
<dd>Character encoding. Overrides the character encoding of the input and output text. Choose from the list shown by <i>iconv -l</i>. If an invalid character encoding is specified here, <i>UTF-8</i> is used as a fallback. The default is to use the system encoding, which is normally the best course of action. So don't specify this option unless you have to.</dd> 
<dt><b>-p</b> <i>string</i>, <b>--padding</b>=<i>string</i></dt> 
<dd>Padding. Specify padding in spaces around the input text block for all sides of the box. The argument string may not contain whitespace and must consist of a combination of the following characters, each followed by a number indicating the padding in spaces: <p><i>a</i> - (all) give padding for all sides at once <br/> <i>h</i> - (horiz) give padding for both horizontal sides <br/> <i>v</i> - (vertical) give padding for both vertical sides <br/> <i>b</i> - (bottom) give padding for bottom (south) side <br/> <i>l</i> - (left) give padding for left (west) side <br/> <i>t</i> - (top) give padding for top (north) side <br/> <i>r</i> - (right) give padding for right (east) side</p> <p>Example: <b>-p</b> <i>a<i>4</i><i>t</i><i>2</i></i> <i>would define the padding to be 4 characters on all sides, except for the</i> <i>top of the box, where the input text block will be only 2 lines away from</i> <i>the box.</i> <br/> The default for this option is determined by the box design used. If the design does not specify anything, no default padding is used.</p> </dd> 
<dt><b>-q</b> <i>query</i>, <b>--tag-query</b>=<i>query</i></dt> 
<dd>Query designs by tag. In contrast to <b>-l<i>,</i></b> <i>this will only print the matching design names. This option is normally used</i> <i>stand-alone; if used in combination with other options, behavior is undefined.</i> <i>The</i> <i>query</i> argument is a comma-separated list of tags which can be present on a design in order to match. A tag may optionally be prefixed with <i>+</i> in order to require that it be present, or with <i>-</i> in order to exclude designs which have that tag. Each tag can only occur once per query. The special query <i>(all)</i> matches all box designs, even if they don't have any tags. <br/> This option is intended for use by scripts. Alias names are printed below their primary design name, and postfixed with <i>(alias)<i>.</i></i> <br/> Example: <i>boxes -q programming,-comment</i></dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>Remove an existing box. Which design to use is detected automatically. In order to save time or in case the detection does not decide correctly, combine with <b>-d</b> to specify the design.</dd> 
<dt><b>-s</b> <i>width</i><b>x</b><i>height</i>, <b>--size</b>=<i>width</i><b>x</b><i>height</i></dt> 
<dd>Box size. This option specifies the desired box size in units of columns (for width) and lines (for height). If only a single number is given as argument, this number specifies the desired box width. A single number prefixed by 'x' specifies only the box height. The actual resulting box size may vary depending on the individual shape sizes of the chosen design. Also, other command line options may influence the box size (such as <b>-p<i>).</i></b> <br/> By default, the smallest possible box is created around the text.</dd> 
<dt><b>-t</b> <i>tabopts</i>, <b>--tabs</b>=<i>tabopts</i></dt> 
<dd>Tab handling. This option controls how tab characters in the input text are handled. The <i>tabopts</i> must always begin with a positive integer number indicating the distance between tab stops, sometimes called &quot;spaces per tab&quot;. <br/> Immediately following the tab distance, an optional character can be appended, telling <i>boxes</i> how to treat the leading tabs. The following options are available: <p><b>e</b> - expand tabs into spaces <br/> <b>k</b> - keep tabs as close to what they were as possible <br/> <b>u</b> - unexpand tabs. This makes <i>boxes</i> turn as many spaces as possible into tabs.</p> <p>The <b>-t</b> <i>string</i> can be just a number. In that case, <b>e</b> is assumed for tab handling. The factory default for the <b>-t</b> option is simply 8, which is just such a case. <br/> For example, you could specify <b>-t <i>4u</i></b> <i>in order to have your leading tabs unexpanded. In the box content, tabs are</i> <i>always converted into spaces. The tab distance in this example is 4.</i></p> </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print out current version number.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p><i>Boxes</i> will look for the configuration file in several places, some of which are given by the XDG specification.</p>
<dl> 
<dt><b>1.</b> <i>-f</i> option [file or dir]</dt> 
<dd>When a configuration file is specified on the command line, we will use that. The <b>-f</b> option can also specify a directory. Any location specified via <b>-f</b> must exist, or <i>boxes</i> will terminate with an error.</dd> 
<dt><b>2.</b> <i>BOXES</i> environment variable [file or dir]</dt> 
<dd>If no config file is specified on the command line, <i>boxes</i> will check for the BOXES environment variable, which may contain a filename or directory to use. Any location specified via the BOXES environment variable must exist, or <i>boxes</i> will terminate with an error.</dd> 
<dt><b>3.</b> <i>$HOME</i> [dir]</dt> 
 
<dt><b>4.</b> <i>$XDG_CONFIG_HOME/boxes</i> [dir]</dt> 
 
<dt><b>5.</b> <i>$HOME/.config/boxes</i> [dir]</dt> 
 
<dt><b>6.</b> <i>/etc/boxes/boxes-config</i> [file]</dt> 
 
<dt><b>7.</b> <i>/etc/xdg/boxes</i> [dir]</dt> 
 
<dt><b>8.</b> <i>/usr/local/share/boxes</i> [dir]</dt> 
 
<dt><b>9.</b> <i>/usr/share/boxes</i> [dir]</dt> 
<dd>Either one of these last two directory locations might have the same name as the global config file from <b>6</b>. That's fine. It just means that we first look for a file of that name, and then for a directory containing the file.</dd>
</dl>
<p>The XDG environment variable <i>XDG_CONFIG_DIRS</i> is not supported. However, its default value is supported via steps <b>8</b> and <b>9</b> above.</p>
<dl> 
<dt>In the above list, whenever a step is designated with [dir], the following file names will be found, in this order:</dt> 
<dd><b>1.</b> .boxes <br/> <b>2.</b> box-designs <br/> <b>3.</b> boxes-config <br/> <b>4.</b> boxes</dd>
</dl>
<p>As soon as the first valid file is found, we use that and stop the search.</p>
<p>The recommended location for a user-specific configuration file is <i>$HOME/.boxes</i> or <i>$HOME/.config/boxes/.boxes</i>. A global configuration file should be located at <i>/etc/boxes/boxes-config</i>. But all of the other locations are fully supported, too.</p>
<p>The syntax of <i>boxes</i> config files is described on the website at &lt;URL:https://boxes.thomasjensen.com/config-syntax.html&gt;.</p> <h2>EXAMPLES</h2>
<p>Examples on how to invoke <i>boxes</i> may be found on the website at &lt;URL:https://boxes.thomasjensen.com/examples.html&gt;. <br/> Try</p>
<p><i>echo &quot;Good Bye World!&quot; | boxes -d nuke</i></p>
<p><i>Boxes</i> also combines nicely with other tools. Try</p>
<p><i>figlet &quot;boxes . . . !&quot; | lolcat -f | boxes -d unicornthink</i></p> <h2>AVAILABILITY</h2>
<p>The <i>boxes</i> website is &lt;URL:https://boxes.thomasjensen.com/&gt;. It contains a number of examples illustrating this manual page as well as more in-depth documentation.</p> <h2>AUTHOR</h2>
<p><i>Boxes</i> was made by Thomas Jensen and the <i>boxes</i> contributors. It has been lovingly maintained since 1999. <br/> For a full list of contributors, see <br/> &lt;URL:https://boxes.thomasjensen.com/team.html#contributors&gt; <br/> and &lt;URL:https://github.com/ascii-boxes/boxes/graphs/contributors&gt;. <br/> Please refer to the <i>boxes</i> website for the maintainer's current email address.</p> <h2>VERSION</h2>
<p>This is <i>boxes</i> version 2.3.1.</p> <h2>LICENSE</h2>
<p><i>boxes</i> is free software under the terms of the GNU General Public License, version 3. Details in the LICENSE file: &lt;URL:https://raw.githubusercontent.com/ascii-boxes/boxes/v2.3.1/LICENSE&gt;</p> <h2>ENVIRONMENT</h2>
<p><i>Boxes</i> recognizes the following environment variables:</p>
<p>BOXES <br/> Absolute path of the <i>boxes</i> configuration file. If this is specified, it must refer to an existing file or directory.</p>
<p>HOME <br/> The user's home directory.</p>
<dl> 
<dt>XDG_CONFIG_HOME</dt> 
<dd>The root of the configuration file location as per the XDG specification.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>figlet</b>(6), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b>lolcat</b>(6)</p>
