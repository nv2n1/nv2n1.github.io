---
title: "sfind(1)"
name: "sfind"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfind/"
description: "sfind – shapeTools RMS recursively descend a system hierarchy"
---

<p>sfind – shapeTools RMS recursively descend a system hierarchy</p> <h2>SYNOPSIS</h2>
<pre><code>sfind [-subs | -comp] directory [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>Sfind</b> recursively descends the system hierarchy of a software system managed by the shapeTools Release Management System (shapeTools RMS). Sfind starts it's search from <i>directory</i> downwards. According to the shapeTools RMS conventions, <i>directory</i> must contain a Shapefile which lists the subsystems in the variable SUBSYSTEMS<i> and the subsystem components in the variable</i> <i>COMPONENTS</i>. Each subsystem is visited.</p>
<p>If no <i>command</i> is specified, sfind echoes the pathnames of the subsystems it finds, or, if the option <b>-comp</b> is given, the pathnames of the components of each subsystem.</p>
<p>When a <i>command</i> is given, it is executed in the directory of each subsystem. The string ``{}'' in <i>command</i> is replaced by the pathname of the subsystem or component.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-subs</b></dt> 
<dd><i>command</i> is invoked for each subsystem. This is the default. ``{}'' in <i>command</i> is replaced by the pathname of the subsystem.</dd> 
<dt><b>-comp</b></dt> 
<dd><i>command</i> is invoked for each component. ``{}'' in <i>command</i> is replaced by the pathname of the component.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List all system components:</p>
<dl> 
 
<dd>sfind -comp ~/development<i></i></dd>
</dl>
<p>Show the pathnames of all versionfiles:</p>
<dl> 
 
<dd>sfind ~/development echo -n {}/ \; shape -echo VERSIONFILE<i></i></dd>
</dl>
<p>Echo identification of the last release of each subsystem:</p>
<dl> 
 
<dd>sfind ~/development vl -last -format \ <br/> \'\$__lastrelease\$\\n\' \ <br/> \`shape -echo VERSIONFILE\` <i></i></dd>
</dl>
<p>Necessary quoting to echo a pair of curly braces:</p>
<dl> 
 
<dd>sfind ~/development echo two \\{\\} braces<i></i></dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-find/">find</a>(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), shape(1), shape_RMS(1), shape_tmpl(7)</p> <h2>CAVEATS</h2>
<p>Quoting of shell meta characters can be tough.</p> <h2>BUGS</h2>
<p>The program is slow because shape(1) is called at least once for each subsystem.</p>
<p>When <b>sfind</b> is interrupted, usually shape(1) displays the message ``shape - interrupted'', which may be confusing.</p> <h2>AUTHOR</h2>
<p>Andreas.Lampen@cs.tu-berlin.de</p>
