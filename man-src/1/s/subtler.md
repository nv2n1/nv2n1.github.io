---
title: "subtler(1)"
name: "subtler"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subtler/"
description: "subtler – a commandline interface for subtle"
---

<p><b>subtler</b> - a commandline interface for subtle</p> <h2>SYNOPSIS</h2>
<pre><code>subtler [GENERIC|MODIFIER] GROUP ACTION [ARG1] [ARG2]</code></pre><h2>DESCRIPTION</h2>
<p><b>subtler</b> is a commandline tool, that allows interacting with a <b>EWMH/NetWM</b> compatible window manager and especially with subtle(1) from a shell.</p>
<p>The arguments of <b>subtler</b> are quite complex and allow a variety of spellings and different number of arguments. Most of the commands require at least one argument and return output of following format:</p>  <h2>INPUT</h2>
<ul> <li><b>DISPLAY</b> :&lt;display number&gt;</li> <li><b>ID</b> &lt;number&gt;</li> <li><b>GEOMETRY</b> &lt;x&gt;x&lt;y&gt;+&lt;width&gt;+&lt;height&gt;</li> <li><b>NAME</b> &lt;string|number&gt;</li> <li><b>DATA</b> &lt;string|number&gt;</li> <li><b>PATTERN</b> <br/> Matching works either via plaintext, <a href="/docs/linux/man/7-regex/">regex</a>(7), id or window id if applicable. If a pattern matches more than once ALL matches are used.</li>
</ul>
<dl> 
 
<dd>If the <b>PATTERN</b> is - subtler will read from stdin.</dd> 
 

</dl> <h2>OUTPUT</h2>
<ul> <li><b>Client listing</b> &lt;window id&gt; &lt;visibility&gt; &lt;view id&gt; &lt;geometry&gt; &lt;gravity&gt; &lt;flags&gt; &lt;instance name&gt; (&lt;class name&gt;)</li> <li><b>Gravity listing</b> &lt;gravity id&gt; &lt;geometry&gt;</li> <li><b>Screen listing</b> &lt;screen id&gt; &lt;geometry&gt;</li> <li><b>Tag listing</b> &lt;tag name&gt;</li> <li><b>Tray listing</b> &lt;window id&gt; &lt;instance name&gt; (&lt;class name&gt;)</li> <li><b>View listing</b> &lt;window id&gt; &lt;visibility&gt; &lt;view id&gt; &lt;view name&gt;</li>
</ul>
<dl> 
 

</dl> <h2>FIELDS</h2>
<ul> <li>&lt;window id&gt; Numeric (hex) id (e.g. 0xa00009)</li> <li>&lt;visibility&gt; - = not visible, * = visible</li> <li>&lt;view id&gt; Numeric id (e.g. 5)</li> <li>&lt;geometry&gt; x x y + width + height</li> <li>&lt;flags&gt; - = not set, + = fullscreen, ^ = float, * = stick, ~ = resize, = = zaphod, ! = fixed</li> <li>&lt;instance name&gt; Window instance/resource name</li> <li>&lt;class name&gt; Window class name</li> <li>&lt;gravity id&gt; Numeric id of gravity (e.g. 2)</li> <li>&lt;screen id&gt; Numeric id of a screen (e.g. 1)</li> <li>&lt;tag name&gt; Name of a tag (e.g. terms)</li>
</ul>
<dl> 
 

</dl>  <h2>GENERIC</h2>
<ul> <li><b>-d</b>, <b>--display</b>=DISPLAY <br/> Connect to DISPLAY (default: :0)</li> <li><b>-h</b>, <b>--help</b> <br/> Show this help and exit</li> <li><b>-V</b>, <b>--version</b> <br/> Show version info and exit</li> <li><b>-p</b>, <b>--proc</b> <br/> This creates a ruby proc from the given argument and yields the result of the group to it as parameter <i>param</i>.</li>
</ul>
<dl> 
 
<dd><i>Examples</i>:</dd> 
 
<dd>subtler -cl -p &quot;puts param.name&quot; <br/> subtler -cC -p &quot;param.gravity = { terms: :left }&quot;</dd> 
 

</dl> <h2>MODIFIER</h2>
<ul> <li><b>-r</b>, <b>--reload</b> <br/> Reload subtle</li> <li><b>-R</b>, <b>--restart</b> <br/> Restart subtle</li> <li><b>-q</b>, <b>--quit</b> <br/> Quit subtle</li> <li><b>-C</b>, <b>--current</b> <br/> Select current active window/view instead of passing it via argument.</li>
</ul>
<dl> 
 
<dd><i>Example</i>: subtler -cCf</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>-X</b>, <b>--select</b> <br/> Select a window via pointer instead of passing it via argument.</dd>
<dd><i>Example</i>: subtler -cXf</dd></dl> <h2>GROUPS</h2>
<ul> <li><b>-c</b>, <b>--Client</b> <br/> Use client group</li> <li><b>-g</b>, <b>--Gravity</b> <br/> Use gravity group</li> <li><b>-e</b>, <b>--Screen</b> <br/> Use screen group</li> <li><b>-s</b>, <b>--Sublet</b> <br/> Use sublet group</li> <li><b>-t</b>, <b>--Tag</b> <br/> Use tag group</li> <li><b>-y</b>, <b>--Tray</b> <br/> Use tray group</li> <li><b>-v</b>, <b>--View</b> <br/> Use views group</li>
</ul>
<dl> 
 

</dl> <h2>ACTIONS FOR CLIENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--find</b> =&gt; PATTERN <br/> Find client</dd>
<dd><i>Example</i>: subtler -cf urxvt</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-o</b>, <b>--focus</b> =&gt; PATTERN <br/> Set focus to client</dd>
<dd><i>Example</i>: subtler -co urxvt</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-F</b>, <b>--full</b> =&gt; PATTERN <br/> Toggle full</dd>
<dd><i>Example</i>: subtler -cF urxvt</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-O</b>, <b>--float</b> =&gt; PATTERN <br/> Toggle float</dd>
<dd><i>Example</i>: subtler -cO urxvt</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-S</b>, <b>--stick</b> =&gt; PATTERN <br/> Toggle stick</dd>
<dd><i>Example</i>: subtler -cS urxvt</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-N</b>, <b>--urgent</b> =&gt; PATTERN <br/> Toggle urgent</dd>
<dd><i>Example</i>: subtler -cN urxvt</dd></dl>
<ul> <li><b>-l</b>, <b>--list</b> <br/> List all clients</li> <li><b>-T</b>, <b>--tag</b> =&gt; PATTERN <br/> Add tag to client</li>
</ul>
<dl> 
 
<dd><i>Example</i>: subtler -cT urxvt tag</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>-U</b>, <b>--untag</b> =&gt; PATTERN NAME <br/> Remove tag from client</dd>
<dd><i>Example</i>: subtler -cU urxvt tag</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-G</b>, <b>--tags</b> =&gt; PATTERN <br/> Show client tags</dd>
<dd><i>Example</i>: subtler -cG urxvt</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-Y</b>, <b>--gravity</b> =&gt; PATTERN PATTERN <br/> Set client gravity</dd>
<dd><i>Example</i>: subtler -cY urxvt gravity</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-E</b>, <b>--raise</b> =&gt; PATTERN <br/> Raise client window</dd>
<dd><i>Example</i>: subtler -cE urxvt</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-L</b>, <b>--lower</b> =&gt; PATTERN <br/> Lower client window</dd>
<dd><i>Example</i>: subtler -cL urxvt</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-k</b>, <b>--kill</b> =&gt; PATTERN <br/> Kill client</dd>
<dd><i>Example</i>: subtler -ck urxvt</dd></dl> <h2>ACTIONS FOR GRAVITIES</h2>
<dl> 
<dt>•</dt> 
<dd><b>-a</b>, <b>--add</b> =&gt; NAME GEOMETRY <br/> Create new gravity</dd>
<dd><i>Example</i>: subtler -ga test 0x0+100+100</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--list</b> <br/> List all gravities</dd>
<dd><i>Example</i>: subtler -gl</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--find</b> =&gt; PATTERN <br/> Find a gravity</dd>
<dd><i>Example</i>: subtler -gf center</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-k</b>, <b>--kill</b> =&gt; PATTERN <br/> Kill gravity</dd>
<dd><i>Example</i>: subtler -gk center</dd></dl> <h2>ACTIONS FOR SCREENS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--list</b> <br/> List all screens</dd>
<dd><i>Example</i>: subtler -el</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--find</b> =&gt; ID <br/> Find a screen</dd>
<dd><i>Example</i>: subtler -ef 0</dd></dl> <h2>ACTIONS FOR SUBLETS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--list</b> <br/> List all sublets</dd>
<dd><i>Example</i>: subtler -sl</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--find</b> =&gt; PATTERN <br/> Find sublet</dd>
<dd><i>Example</i>: subtler -sf sublet</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-u</b>, <b>--update</b> <br/> Updates value of sublet</dd>
<dd><i>Example</i>: subtler -su</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-D</b>, <b>--data</b> =&gt; PATTERN DATA <br/> Send data to sublet</dd>
<dd><i>Example</i>: subtler -sD sublet something</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-k</b>, <b>--kill</b> =&gt; PATTERN <br/> Kill sublet</dd>
<dd><i>Example</i>: subtler -sk PATTERN</dd></dl> <h2>ACTIONS FOR TAGS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-a</b>, <b>--add</b> =&gt; NAME <br/> Create new tag</dd>
<dd><i>Example</i>: subtler -ta tag</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--find</b> =&gt; PATTERN <br/> Find all clients/views by tag</dd>
<dd><i>Example</i>: subtler -ta tag</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--list</b> <br/> List all tags</dd>
<dd><i>Example</i>: subtler -tl</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-I</b>, <b>--clients</b> <br/> Show clients with tag</dd>
<dd><i>Example</i>: subtler -tI</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-k</b>, <b>--kill</b> =&gt; PATTERN <br/> Kill tag</dd>
<dd><i>Example</i>: subtler -tk PATTERN</dd></dl> <h2>ACTIONS FOR TRAYS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--find</b> =&gt; PATTERN <br/> Find a tray</dd>
<dd><i>Example</i>: subtler -yf PATTERN</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--list</b> <br/> List all trays</dd>
<dd><i>Example</i>: subtler -yl</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-k</b>, <b>--kill</b> =&gt; PATTERN <br/> Kill tray</dd>
<dd><i>Example</i>: subtler -yk PATTERN</dd></dl> <h2>ACTIONS FOR VIEWS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-a</b>, <b>--add</b> =&gt; NAME <br/> Create new view</dd>
<dd><i>Example</i>: subtler -va NAME</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--find</b> =&gt; PATTERN <br/> Find a view</dd>
<dd><i>Example</i>: subtler -vf PATTERN</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--list</b> <br/> List all views</dd>
<dd><i>Example</i>: subtler -vl</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-T</b>, <b>--tag</b> =&gt; PATTERN NAME <br/> Add tag to view</dd>
<dd><i>Example</i>: subtler -vT terms tag</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-U</b>, <b>--untag</b> =&gt; PATTERN NAME <br/> Remove tag from view</dd>
<dd><i>Example</i>: subtler -vT terms tag</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-G</b>, <b>--tags</b> <br/> Show view tags</dd>
<dd><i>Example</i>: subtler -vG terms</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-I</b>, <b>--clients</b> <br/> Show clients on view</dd>
<dd><i>Example</i>: subtler -vI terms</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>-k</b>, <b>--kill</b> =&gt; PATTERN <br/> Kill view</dd>
<dd><i>Example</i>: subtler -vk terms</dd></dl> <h2>BUGS</h2>
<p>Report bugs at http://subforge.org/projects/subtle/issues <br/> Homepage: http://subtle.subforge.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Christoph Kappel &lt;unexist@subforge.org&gt;</p> <h2>SEE ALSO</h2>
<p>subtle(1), subtlext(1), sur(1), surserver(1)</p>
