---
title: "polybar(5)"
name: "polybar"
section: "5"
letter: "p"
url: "/docs/linux/man/5-polybar/"
description: "polybar – configuration file for polybar(1)"
---

<p>polybar – configuration file for polybar(1)</p> <h2>DESCRIPTION</h2>
<p>The polybar configuration file defines the behavior and look of polybar. It uses a variant of the INI &lt;https://en.wikipedia.org/wiki/INI_file&gt; file format. The exact syntax is described below but first a small snippet to get familiar with the syntax:</p> 
<pre>[section_name]
; A comment
# Another comment
background = #ff992a
width = 90%
monitor = HDMI-0
screenchange-reload = false
; Use double quotes if you want to keep the surrounding space.
text = &quot; Some text &quot;
</pre>
<p>When started <b>polybar</b> will search for the config file in one of several places in the following order:</p> <ul> <li>If the <b>-c</b> or <b>--config</b> command line argument is specified, it will use the path given there.</li> <li><b>$XDG_CONFIG_HOME/polybar/config</b></li> <li><b>$XDG_CONFIG_HOME/polybar/config.ini</b></li> <li><b>$HOME/.config/polybar/config</b></li> <li><b>$HOME/.config/polybar/config.ini</b></li> <li><b>$XDG_CONFIG_DIRS/polybar/config.ini</b></li> <li><b>/etc/xdg/polybar/config.ini</b> (only if <b>XDG_CONFIG_DIRS</b> is not set)</li> <li><b>/etc/polybar/config.ini</b></li>
</ul><h2>SYNTAX</h2>
<p>The entire config is line-based so everything is constrained to a single line. This means there are no multiline values or other multiline constructs (except for sections). Each line has one of four types:</p> <ul> <li>Empty</li> <li>Comment</li> <li>Section Header</li> <li>Key</li>
</ul><p>Spaces at the beginning and end of each line will be ignored.</p>
<p><b>Note:</b></p> <p>In this context &quot;spaces&quot; include the regular space character as well as the tab character and any other character for which <b><a href="/docs/linux/man/3-isspace/">isspace</a>(3)</b> returns <b>true</b> (e.g. <b>\r</b>).</p><p>Any line that doesn't fit into one of these four types is a syntax error.</p>
<p><b>Note:</b></p> <p>It is recommended that <i>section header</i> names and <i>key</i> names only use alphanumeric characters as well as dashes (<b>-</b>), underscores (<b>_</b>) and forward slashes (<b>/</b>).</p><p>In practice all characters are allowed except for spaces and any of these: <b>&quot;'=;#[](){}:.$\%</b></p>
<h3>Section Headers</h3>
<p>Sections are used to group config options together. For example each module is defined in its own section.</p>
<p>A section is defined by placing the name of the section in square brackets (<b>[</b> and <b>]</b>). For example:</p> 
<pre>[module/wm]
</pre>
<p>This declares a section with the name <b>module/wm</b> and all keys defined after this line will belong to that section until a new section is declared.</p>
<p><b>Warning:</b></p> <p>The first non-empty and non-comment line in the main config file must be a section header. It cannot be a key because that key would not belong to any section.</p><p><b>Note:</b></p> <p>The following section names are reserved and cannot be used inside the config: <b>self</b>, <b>root</b>, and <b>BAR</b>.</p><h3>Keys</h3>
<p>Keys are defined by assigning a value to a name like this:</p> 
<pre>name = value
</pre>
<p>This assigns <b>value</b> to the key <b>name</b> in whatever section this line is in. Key names need to be unique per section. If the value is enclosed by double-quotes (<b>&quot;</b>), the quotes will be ignored. So the following still assigns <b>value</b> to <b>name</b>:</p> 
<pre>name = &quot;value&quot;
</pre>
<p>Spaces around the equal sign are ignored, the following are all equivalent:</p> 
<pre>name=value
name = value
name =      value
</pre>
<p>Because spaces at the beginning and end of the line are also ignored, if you want your value to begin and/or end with a space, the value needs to be enclosed in double-quotes:</p> 
<pre>name = &quot; value &quot;
</pre>
<p>Here the value of the <b>name</b> key has a leading and trailing whitespace.</p>
<p>To treat characters with special meaning as literal characters, you need to prepend them with the backslash (<b>\</b>) escape character:</p> 
<pre>name = &quot;value\\value\\value&quot;
</pre>
<p>Value of this key <b>name</b> results in <b>value\value\value</b>.</p>
<p><b>Note:</b></p> <p>The only character with a special meaning right now is the backslash character (<b>\</b>), which serves as the escape character. More will be added in the future.</p><h3>Empty Lines &amp; Comments</h3>
<p>Empty lines and comment lines are ignored when reading the config file, they do not affect polybar's behavior. Comment lines start with either the <b>;</b> or the <b>#</b> character.</p>
<p><b>Note:</b></p> <p>Inline comments are not supported. For example the following line does not end with a comment, the value of <b>name</b> is actually set to <b>value ; comment</b>:</p> 
<pre>name = value ; comment
</pre>
<h2>AUTHORS</h2>
<pre>Polybar was created by Michael Carlberg and is currently maintained by Patrick Ziegler.
Contributors can be listed on GitHub.</pre>
 <h2>SEE ALSO</h2>
<p><b>polybar</b>(1), <b>polybar-msg</b>(1)</p> <h2>Copyright</h2>
<p>2016-2026, Michael Carlberg &amp; contributors</p>
