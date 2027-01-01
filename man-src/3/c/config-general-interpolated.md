---
title: "Config::General::Interpolated(3)"
name: "config-general-interpolated"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-general-interpolated/"
description: "Config::General::Interpolated – Parse variables within Config files"
---

<p>Config::General::Interpolated – Parse variables within Config files</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::General;
 $conf = Config::General-&gt;new(
    -ConfigFile      =&gt; 'configfile',
    -InterPolateVars =&gt; 1
 );</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal module which makes it possible to interpolate Perl style variables in your config file (i.e. $variable or &quot;${variable}&quot;).</p>
<p>Normally you don't call it directly.</p> <h2>VARIABLES</h2>
<p>Variables can be defined everywhere in the config and can be used afterwards as the value of an option. Variables cannot be used as keys or as part of keys.</p>
<p>If you define a variable inside a block or a named block then it is only visible within this block or within blocks which are defined inside this block. Well - let's take a look to an example:</p>

<pre> # sample config which uses variables
 basedir   = /opt/ora
 user      = t_space
 sys       = unix
 &lt;table intern&gt;
     instance  = INTERN
     owner     = $user                 # &quot;t_space&quot;
     logdir    = $basedir/log          # &quot;/opt/ora/log&quot;
     sys       = macos
     &lt;procs&gt;
         misc1   = ${sys}_${instance}  # macos_INTERN
         misc2   = $user               # &quot;t_space&quot;
     &lt;/procs&gt;
 &lt;/table&gt;
</pre>
<p>This will result in the following structure:</p>

<pre> {
     'basedir' =&gt; '/opt/ora',
     'user'    =&gt; 't_space'
     'sys'     =&gt; 'unix',
     'table'   =&gt; {
          'intern' =&gt; {
                'sys'      =&gt; 'macos',
                'logdir'   =&gt; '/opt/ora/log',
                'instance' =&gt; 'INTERN',
                'owner' =&gt; 't_space',
                'procs' =&gt; {
                     'misc1' =&gt; 'macos_INTERN',
                     'misc2' =&gt; 't_space'
            }
         }
     }
</pre>
<p>As you can see, the variable <b>sys</b> has been defined twice. Inside the &lt;procs&gt; block a variable ${sys} has been used, which then were interpolated into the value of <b>sys</b> defined inside the &lt;table&gt; block, not the sys variable one level above. If sys were not defined inside the &lt;table&gt; block then the &quot;global&quot; variable <b>sys</b> would have been used instead with the value of &quot;unix&quot;.</p>
<p>Variables inside double quotes will be interpolated, but variables inside single quotes will <b>not</b> interpolated. This is the same behavior as you know of Perl itself.</p>
<p>In addition you can surround variable names with curly braces to avoid misinterpretation by the parser.</p> <h2>NAMING CONVENTIONS</h2>
<p>Variable names must:</p>
<ul> <li>start with a US-ASCII letter(a-z or A-Z) or a digit (0-9).</li> <li>contain only US-ASCII letter(a-z or A-Z), digits (0-9), the dash (-) <br/> colon (:), dot (.), underscore (_) and plus (+) characters.</li>
</ul>
<p>For added clarity variable names can be surrounded by curly braces.</p> <h2>SEE ALSO</h2>
<p>Config::General</p> <h2>AUTHORS</h2>
<pre> Thomas Linden &lt;tlinden |AT| cpan.org&gt;
 Autrijus Tang &lt;autrijus@autrijus.org&gt;
 Wei-Hon Chen &lt;plasmaball@pchome.com.tw&gt;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Wei-Hon Chen &lt;plasmaball@pchome.com.tw&gt;. Copyright 2002-2022 by Thomas Linden &lt;tlinden |AT| cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p> <h2>VERSION</h2>
<p>2.16</p>
