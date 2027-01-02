---
title: "epgsearchuservars.conf(5)"
name: "epgsearchuservars-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearchuservars-conf/"
description: "epgsearchuservars.conf – user-defined variables"
---

<p>epgsearchuservars.conf – user-defined variables</p> <h2>DESCRIPTION</h2>
<p>This file defines variables that can be used in EPGSearch wherever variables are applicable. This, for example, applies for the default recording directory of a manually created timer, the recording directory of a search timer, or a customized EPG menu.</p> <h2>SYNTAX</h2>
<p>A variable has the syntax '%VariableName%'. Its name can comprise all alphanumeric characters, but no spaces or other special characters.</p>
<p>Examples for possible names:</p>

<pre>    %Series%
    %DocuVar1%
    %ThemesSubtitleDate%
</pre>
<p>Variable names are case-insensitive.</p> <h3>Assignment</h3>
<p>Variables always get assigned strings whose spaces are retained. This is illustrated by the following examples:</p>

<pre>    %Series%=New series~Thrillers
</pre>
<p>The variable '%Series%' will be assigned the string &quot;New series~Thrillers&quot;. This can be used arbitrarily:</p>

<pre>    %Path%=%Series%
</pre>
<p>The variable '%Path%' gets the content of the variable '%Series%' assigned.</p>

<pre>    %Path%=%Series%~Lost
</pre>
<p>The variable '%Path%' contains the string &quot;New series~Thrillers~Lost&quot;.</p> <h3>Conditional assignment</h3>
<p>Simple if-then-else constructs for assignments are supported by means of conditional expressions '<i>if</i> ? <i>then</i> : <i>else</i>'. Conditional expressions cannot contain strings, only variables; spaces are ignored.</p>

<pre>    %Foo%=Other
    %Variable%=%Path% ? %Path% : %Foo%
</pre>
<p>For the ternary operator '?:', the expression '%Path% ?' means &quot;path not empty?&quot;. If this is true, '%Variable%' gets assigned the content of '%Path%', else the content of '%Foo%'.</p>
<p>Other checks are supported as well:</p> <dl> 
<dt>== equal</dt> 
 
<dt>!= not equal</dt> 

</dl> 
<p>Thus, for example:</p>

<pre>    %Variable%=%Path%!=5 ? %Path% : %Foo%
</pre>
<p>The condition '%Path%!=5 ?' means &quot;is '%Path%' not equal 5?&quot;.</p>
<p>Comparing variables is also feasible:</p>

<pre>    %Five%=5
    %Variable%=%Path%!=%Five% ? %Path% : %Foo%
</pre> <h3>Calling a system command</h3>
<p>External commands can be called during variable evaluation as well. The returned string will be assigned to the respective variable:</p>

<pre>    %UserVar%=system(&lt;script-name&gt;[, &lt;parameters&gt;])
</pre>
<p>Calls the script <i>script-name</i> with the parameters supplied in the optional list 'parameters'. Such a parameter can be an arbitrary expression, optionally containing other variables, but no system call or conditional expression.</p>
<p>Example:</p>

<pre>    %Result%=system(/usr/local/bin/my-script.sh, -t %Title% -s %Subtitle% -u %MyOtherVar%)
</pre>
<p>Variables used as parameters will be enclosed in single quotes (apostrophes), if needed.</p>
<p>The script should return a string <b>without line feeds</b>, since their removal may cause undesired results. If the script does not return anything, an empty string will be assigned to the variable '%Result%'.</p> <h3>Calling a TCP service</h3>
<p>A TCP service can be called with the following syntax:</p>

<pre>    %Result%=connect(&lt;address&gt;, &lt;port&gt;, [&lt;data&gt;])
</pre>
<p>This will connect to 'address' through the given 'port' and pass the optional 'data'. The parameter 'address' can be an IP address or the domain name of a TCP service. The result returned by the service must be terminated <b>with a</b> <b>line feed</b>.</p> <h3>Getting the length of an argument</h3>
<p>When passing values to the connect or system command, it can be helpful to have the length of an argument for simple parsing. The length can be retrieved by:</p>

<pre>    %Result%=length(&lt;any arguments&gt;)
</pre>
<p>Example:</p>

<pre>    %TitleLength%=length(%title%)
</pre> <h3>Other variables</h3>
<p>Refer to <b>epgsearchmenu.conf</b>(5) for a list of built-in variables. Furthermore, every variable defined in <i>epgsearchcats.conf</i> can be used; see <b>epgsearchcats.conf</b>(5) for details.</p> <h2>Example</h2>
<pre>    # Weekday, Date, Time
    %DateStr%=%time_w% %date% %time%
    # Themes or Subtitle or Date
    %SubtitleDate%=%Subtitle% ? %Subtitle% : %DateStr%
    %ThemesSubtitleDate%=%Themes% ? %Themes% : %SubtitleDate%
    # Calls a script to get a recording path
    %DocuScript%=system(docu.pl, -t %Title% -s %Subtitle% -e %Episode% -th %Themes% -c %Category% -g %Genre%)
    %Docu%=%DocuScript%
</pre> <h2>AUTHORS (man pages)</h2>
<p>Originally provided by Mike Constabel &lt;epgsearch (at) constabel (dot) net&gt;.</p>
<p>Revised and adapted to recent plugin features by the current maintainers.</p> <h2>PROJECT SITE</h2>
<p>The plugin is maintained as GitHub project:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/&gt;</p> <h2>REPORTING BUGS</h2>
<p>Issues can be reported, and features be suggested, through the project's bug tracker:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/issues/&gt;</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 2004-2010 Christian Wieninger</p>
<p>Copyright © 2011-2025 TomJoad (VDR-Portal), et al.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA Or, point your browser to &lt;https://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt;</p>
<p>The original author can be reached via cwieninger@gmx.de.</p>
<p>Current maintainers can be reached via the project's GitHub site (see above).</p>
<p>The MD5 code has been derived from the MD5 Message-Digest Algorithm of RSA Data Security, Inc.</p> <h2>SEE ALSO</h2>
<p><b>epgsearch</b>(1), <b>epgsearch</b>(4), <b>epgsearchcats.conf</b>(5), <b>epgsearchmenu.conf</b>(5)</p>
