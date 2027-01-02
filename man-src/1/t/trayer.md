---
title: "trayer(1)"
name: "trayer"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trayer/"
description: "trayer – a lightweight GTK2-based systray for UNIX desktop"
---

<p> trayer – a lightweight GTK2-based systray for UNIX desktop</p> <h2>SYNOPSIS</h2>
<pre><code>trayer [--edge left|right|top|bottom|none] [--align left|right|center] [--margin &lt;size&gt;] [--widthtype request|pixel|percent ] [--width &lt;size&gt;] [--heighttype &lt;pixel&gt;] [--height &lt;size&gt;] [--SetDockType true|false] [--SetPartialStrut true|false] [--transparent true|false] [--alpha &lt;value&gt;] [--tint &lt;color&gt;] [--distance &lt;length&gt;] [--distancefrom left|right|top|bottom|none] [--expand true|false] [--padding &lt;size&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>trayer is small program designed to provide systray functionality present in <b>GNOME</b> / <b>KDE</b> desktop environments for window managers which doesn't support that function. It's similar to other applications such as <b>peksystray</b> and <b>docker</b>.</p>
<p>trayer code was extracted from fbpanel application, you can find more about it on it's homepage: <i>http://fbpanel.sourceforge.net/</i></p>
<p>You can find new versions of trayer and support on FVWM-Crystal project homepage: <i>http://fvwm-crystal.berlios.de/</i></p>
<p>trayer-srg was forked from trayer in January 2010 to add some fancy features and clean up code. It contains all changes from above versions as far as known. Code of trayer-srg can be found on github: <i>http://github.com/sargon/trayer-srg</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>prints help message and exits</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version and exits</dd> 
<dt><b>--edge</b> <i>&lt;edge&gt;</i></dt> 
<dd>Use <i>EDGE</i> for orientation. Possible values for <i>EDGE</i> are <b>left,</b> <b>right,</b> <b>top,</b> <b>bottom</b> or <b>none.</b> The default value is <b>bottom.</b></dd> 
<dt><b>--align</b> <i>&lt;alignment&gt;</i></dt> 
<dd>Orientation of docked icons inside the trayer panel. Possible values are <b>left,</b> <b>center,</b> <b>right,</b> or <b>none.</b> The default value is <b>center.</b></dd> 
<dt><b>--margin</b> <i>&lt;size&gt;</i></dt> 
<dd>Length of margin in pixels. The default value is <b>0.</b></dd> 
<dt><b>--distance</b> <i>&lt;length&gt;</i></dt> 
<dd>Distance between trayer's window and screen edge (in pixels). When set to 0 the option has no effect. The default value is <b>0.</b></dd> 
<dt><b>--distancefrom</b> <i>&lt;edge&gt;</i></dt> 
<dd>Specifies which edge to calculate distance from, see <b>--edge.</b> The default value is <b>top.</b> <br/> When <b>--distance</b> is 0 this option has no effect.</dd> 
<dt><b>--widthtype</b><b> </b><i>request</i><b>|</b><i>pixel</i><b>|</b><i>percent</i><b>|</b><i>none</i><b></b></dt> 
<dd>Determine how width is calculated.</dd>
</dl> <dl> 
<dt><i>request</i></dt> 
<dd>Follow application icons' size, so trayer may shrink or expand dynamically.  </dd> 
<dt><i>pixel</i></dt> 
<dd>Set a fixed size, given with <b>--width</b> option in pixels.  </dd> 
<dt><i>percent</i></dt> 
<dd>Set a fixed size, given with <b>--width</b> option in percentage of a length of screen edge.  </dd> 
<dt><i>none</i></dt> 
 
<dt>The default value is <b>percent</b>.</dt> 

</dl> <dl> 
<dt><b>--width</b> <i>&lt;size&gt;</i></dt> 
<dd>Width of a panel. When <b>--widthtype=request</b> this option has no effect. The default value is <b>100.</b></dd> 
<dt><b>--heighttype</b> <i>request</i>|<i>pixel</i>|<i>percent</i>|<i>none</i></dt> 
<dd>Determine how height is calculated.</dd>
</dl> <dl> 
<dt><i>request</i></dt> 
<dd>Follow application icons' size, so trayer may shrink or expand dynamically.  </dd> 
<dt><i>pixel</i></dt> 
<dd>Set a fixed size, given with <b>--height</b> option in pixels.  </dd> 
<dt><i>percent</i></dt> 
<dd>Set a fixed size, given with <b>--height</b> option in percentage of a length of screen edge.  </dd> 
<dt><i>none</i></dt> 
 
<dt>The default value is <b>pixel</b>.</dt> 

</dl> <dl> 
<dt><b>--height</b> <i>&lt;size&gt;</i></dt> 
<dd>Height of trayer's window. When <b>--heigthtype=request</b> this option has no effect. The default value is <b>26.</b></dd> 
<dt><b>--SetDockType</b> <i>true</i>|<i>false</i></dt> 
<dd>Identify panel window type as dock. The default value is <b>true.</b></dd> 
<dt><b>--SetPartialStrut</b> <i>true</i>|<i>false</i></dt> 
<dd>Reserve panel space so that it will not be covered by maximized windows. The default value is <b>false.</b></dd> 
<dt><b>--transparent</b> <i>true</i>|<i>false</i></dt> 
<dd>Use transparency. The default value is <b>false.</b></dd> 
<dt><b>--tint</b> <i>&lt;color&gt;</i></dt> 
<dd>Color used to &quot;tint&quot; transparent background. Color is given as a 24-bit C hexadecimal integer, for example: 0xff0000 is red, 0xff8800 is orange and 0x00ff00 is green. The default value is <b>0xFFFFFFFF.</b></dd> 
<dt><b>--alpha</b> <i>&lt;value&gt;</i></dt> 
<dd>Percentage of transparency (0 - nontransparent, 255 - fully transparent). <i>value</i> should be a value between 0 and 255. The default value is <b>127.</b></dd> 
<dt><b>--expand</b> <i>true</i>|<i>false</i></dt> 
<dd>Specifies if trayer can accommodate extra space or not. The default value is <b>true.</b></dd> 
<dt><b> --padding</b> <i>&lt;size&gt;</i></dt> 
<dd>Number of extra pixel space between trayer's window frame and docked icons. The default value is <b>0.</b></dd> 
<dt><b>--monitor<i></i></b><i></i><i>&lt;monitor&gt;</i><i></i></dt> 
<dd>Define the monitor on which you like trayer to appear. Number of zero to number of monitors minus one, or the string &quot;primary&quot; are valid. The default value is <b>0.</b></dd>
</dl> <h2>EXAMPLES</h2>
<p>Place trayer to the top right edge of the screen and prevent other fullsize windows to overlay it:</p>
 <pre>  trayer trayer --edge top --align right --SetDockType true \
      --SetPartialStrut true --expand true --transparent true</pre> <h2>BUGS</h2>
<p>Report bugs to the issue tracker: <i>https://github.com/sargon/trayer-srg/issues</i></p> <h2>CONTRIBUTORS</h2>
<p>The following people are or have been involved in the development of trayer:</p>

<dl> 
<dt>Maciej Delmanowski &lt;harnir@users.berlios.de&gt;</dt> 
 
<dt>Anatoly Asviyan &lt;aanatoly@users.sf.net&gt;</dt> 
<dd>fbpanel</dd> 
<dt>Rafal Bisingier &lt;ravbc@man.poznan.pl&gt;</dt> 
<dd>conversion of configuration using ~/.fbpanel/* files to commandline options</dd> 
<dt>Grzegorz Niewêg³owski &lt;hoppke@dobremiasto.net&gt;</dt> 
<dd>code extraction from fbpanel</dd> 
<dt>Thomas Rydzynski</dt> 
<dd>added new option 'distance'</dd> 
<dt>Keegan Carruthers-Smith &lt;keegan.csmith@gmail.com&gt;</dt> 
<dd>fix align</dd> 
<dt>Yury Akudovich</dt> 
<dd>added new option distancefrom option</dd> 
<dt>Jens Peter Secher &lt;jps@debian.org&gt;</dt> 
<dd>various (debian trayer fork)</dd> 
<dt>Daniel Ehlers &lt;danielehlers@mindeye.net&gt;</dt> 
<dd>multi monitor support, code cleanup and current maintainer.</dd> 
<dt>Stu Black</dt> 
<dd>help closing a problem with wrong values in _NET_WM_STRUT_PARTIAL</dd> 
<dt>Michael Weber</dt> 
<dd>fix build problems, improvements cmdline parameter handling</dd> 
<dt>Johannes Bittner</dt> 
<dd>primary switch for monitor selection</dd> 
<dt>Vladimir Murzin &lt;murzin.v@gmail.com&gt;</dt> 
<dd>fixing transparency startup problem</dd> 
<dt>Corey Richardson &lt;corey@octayn.net&gt;</dt> 
<dd>Found some default value fuckup</dd> 
<dt>Constantine Verutin</dt> 
<dd>React on changes in monitor setup.</dd> 
<dt>Robbie Harwood</dt> 
<dd>Fixup build</dd> 
<dt>Omar Sandoval</dt> 
<dd>Fixups  </dd>
</dl> <h2>AUTHOR</h2><p> This man page is written by Daniel Ehlers.</p>
