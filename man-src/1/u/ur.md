---
title: "ur(1)"
name: "ur"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ur/"
description: "ur – command-line interface to UR"
---

<p>ur – command-line interface to UR</p> <h2>DESCRIPTION</h2>
<p>The <b>ur</b> command is the entry point for a suite of tools to create and manage a module tree of UR classes, data sources, and views.</p>
<p>It also includes launchers for some built-in services.</p> <h2>SUB-COMMANDS</h2>
<p>See the help on specific sub-commands for details.</p>

<pre> init      NAMESPACE [DB]      initialize a new UR app in one command            
 define    ...                 define namespaces, data sources and classes       
 describe  CLASSES-OR-MODULES  show class properties, relationships, meta-data   
 update    ...                 update parts of the source tree of a UR namespace 
 list      ...                 list objects, classes, modules                    
 sys       ...                 service launchers                                 
 test      ...                 tools for testing and debugging
</pre> <h2>DEVELOPMENT</h2> <h3>PWD</h3>
<p>Running this WITHIN the source tree of a UR namespace will automatically &quot;use lib&quot; your tree.</p>
<p>A message will appear to STDERR when this occurs. See the &lt;above&gt; module for context-sensitive library usage info.</p> <h3>MAC SOFTWARE MODULE API</h3>
<p>Looking for the docs on UR.pm on a Mac?</p>
<p>Try &quot;perldoc UR.pm&quot; or &quot;man UR&quot;. On some systems (Mac), perldoc will show this page for both &quot;perldoc ur&quot; and also &quot;perldoc UR&quot; due to filesystem case insensitivity.</p> <h3>SOURCE</h3>
<p>UR is hosted on github, at:</p>

<pre> http://github.com/sakoht/ur
</pre> <h2>BUGS</h2>
<p>Report bugs at http:://github.com/sakoht/ur/issues</p> <h2>AUTHOR</h2>
<p>Scott Smith (sakoht)</p>

<pre> at cpan.org
</pre>
