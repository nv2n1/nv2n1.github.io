---

title: "byobu-ulevel(1)"
name: "byobu-ulevel"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byobu-ulevel/"
description: "byobu-ulevel – helper script for notification level indicators"
---

<p><b>byobu-ulevel </b> - helper script for notification level indicators</p>
 <h2>DESCRIPTION</h2>
<p><b>byobu-ulevel</b> is a helper script that can be used to create history graphs with UTF8 characters</p>
 <h2>USAGE</h2>
<p><b>byobu-ulevel </b> [options] -c &lt;current_num&gt;</p>
<p><b>byobu-ulevel </b> [options] &lt;current_num&gt;</p>
<p><b>byobu-ulevel </b> &lt;current_num&gt;</p>
 <h2>OPTIONS</h2><p> -a : Accessibility mode: only output ASCII. (Also enabled if variable '$a11y_variable' set). <br/> -b : Display current value as space if zero, rather than lowest 'value' of theme. <br/> -c &lt;num&gt; : Current value of your indicator. <br/> -d : Enable debug output. <br/> -e &lt;int&gt; : Number of decimal places to use for accessibility mode (default=$default_decimal_places). <br/> -h : Show this help. <br/> -i : Invert colour scheme (rating themes only). <br/> -l : List available themes. If '-t' also specified, show all values for specified theme. <br/> -m &lt;num&gt; : Minimum value (default=$min_default). <br/> -n : Suppress output of newline character. <br/> -p : Permissive mode - if current value out of bounds, set it to the nearest bound (min or max). <br/> -q : Suppress messages (requires '-t'). <br/> -r : Reverse 'direction' of display (rating theme only). <br/> -t &lt;theme&gt; : Name of theme (default=$theme_default). <br/> -u &lt;chars&gt; : Specify a user theme (2 or more values). <br/> -w &lt;int&gt; : Width of rating theme (default=$width_default). <br/> -x &lt;num&gt; : Maximum value (default=$max_default).</p>
 <h2>EXAMPLES</h2>
<p>Display character representing 27% using default theme. <br/> byobu-ulevel 27</p>
<p>As above. <br/> byobu-ulevel -c 27</p>
<p>Example showing floating-point and negative values. <br/> byobu-ulevel -c 1.100001 -m -5.00234 -x 2.71828 -t dice_6</p>
<p>Use accessibility mode to display a percentage value (rounded to nearest percentage) <br/> byobu-ulevel -m -22.613 -x 5.00212 -c 0.10203 -a -e 0</p>
<p>Display value using a &quot;rating theme&quot; (displayed left-to-right). <br/> byobu-ulevel -c 83 -t stars_2</p>
<p>Display right-to-left inverted &quot;rating theme&quot;. <br/> byobu-ulevel -c 60 -t diamonds_2 -ri</p>
<p>Display all glyphs in 'solid_numbers_a_10' theme. <br/> byobu-ulevel -l -t solid_numbers_a_10</p>
<p>Display a user-specified rating theme 10 glyphs wide. <br/> byobu-ulevel -c 666.321 -m -273.15 -x 1370 -u &quot;· ☢&quot; -w 10</p>
<p>A multi-element user theme (this prints 'e'). <br/> byobu-ulevel -c 50 -u &quot;a b c d e f g h i j&quot;</p>
 <h2>NOTES</h2>
<p>Arguments of type &quot;&lt;int&gt;&quot; denote an integer value, whereas arguments of type &quot;&lt;num&gt;&quot; denotes either an integer or a floating-point number.</p>
<p>The final '_&lt;number&gt;' in a theme name denotes the number of glyphs in it.</p>
<p>&quot;Rating themes&quot; are those with only 2 values.</p>
<p>The &lt;chars&gt; argument to '-u' must contain space-delimited characters.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1)</p>

<dl> 
<dt><i>https://byobu.org</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>This utility was written by James Hunt &lt;james.hunt@canonical.com&gt;, and this manpage was written by Dustin Kirkland &lt;kirkland@byobu.org&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>The complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i> on Debian/Ubuntu systems, or in <i>/usr/share/doc/fedora-release-*/GPL</i> on Fedora systems, or on the web at <i>http://www.gnu.org/licenses/gpl.txt</i>.</p>
