---

title: "night_temperature(1)"
name: "night_temperature"
section: "1"
letter: "n"
url: "/docs/linux/man/1-night_temperature/"
description: "night_temperature – a camera temperature"
---

<p> night_temperature &#8211; a camera temperature</p>
<h2>SYNOPSIS</h2>
<p>&nbsp;night_temperature&nbsp;[get|set]&nbsp;[-t temperature]&nbsp;[-off]&nbsp;[-host address]</p>
<h2>DESCRIPTION</h2>
<p> The options are as follows: </p>
<p> options </p>
<p> <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> get:</p>
<dl>
<dt><code>-t</code></dt>
<dd>
&nbsp;&nbsp;print ccd current temperature in degrees of Celsius</dd>
<dt><code>-ta</code></dt>
<dd>
&nbsp;print air current temperature in degrees of Celsius</dd>
<dt><code>-ts</code></dt>
<dd>
&nbsp;print temperature setpoint in degrees of Celsius</dd>
<dt><code>-r</code></dt>
<dd>
&nbsp;&nbsp;print current cooling power&nbsp;(relatively, in percents)</dd>
<dt><code>-f</code></dt>
<dd>
&nbsp;&nbsp;print current status of fan, on or off</dd></dl>
<p> <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> without switches print all available cooling information</p>
<p> <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> set:</p>
<dl>
<dt><code>-t</code></dt>
<dd> temperature set temperature of a cooler</dd>
<dt><code>-off</code></dt>
<dd>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set regulation of temperature to off</dd>
<dt><code>-host</code></dt>
<dd> address:port internet address server, local connect is default</dd></dl>
<h2>ENVIRONMENT</h2>
<p> Setting of environment variable NIGHTVIEW_HOST is equivalent to -host option.</p>
<h2>REPORTING BUGS</h2>
<p> <a rel="nofollow" href="http://integral.sci.muni.cz">http://integral.sci.muni.cz</a></p>
<h2>BUGS</h2>
<p> Not found except listed on <a rel="nofollow" href="http://integral.sci.muni.cz.">http://integral.sci.muni.cz.</a></p>
<h2>SEE ALSO</h2>
<p> nightview(1). See the /usr/share/doc/nightview-doc directory for description. Homepage: <a rel="nofollow" href="http://www.physics.muni.cz/mb/nightview/">http://www.physics.muni.cz/mb/nightview/</a></p>
<h2>AUTHOR</h2>
<p> This manual page was written by F. Hroch &lt;hroch [at] physics.muni.cz&gt;, for the Debian GNU/Linux system (but may be used by others). </p>
