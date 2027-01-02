---
title: "ysh(1)"
name: "ysh"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ysh/"
description: "ysh – The YAML Test Shell"
---

<p>ysh – The YAML Test Shell</p> <h2>SYNOPSIS</h2>
<pre><code> ysh [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program is designed to let you play with the Perl YAML modules in an interactive way. When you to type in Perl, you get back YAML. And vice versa.</p>
<p>By default, every line you type is a one line Perl program, the return value of which will be displayed as YAML.</p>
<p>To enter multi-line Perl code start the first line with ';' and use as many lines as needed. Terminate with a line containing just ';'.</p>
<p>To enter YAML text, start with a valid YAML separator/header line which is typically '---'. Use '===' to indicate that there is no YAML header. Enter as many lines as needed. Terminate with a line containing just '...'.</p>
<p>To read in and process an external YAML file, enter '&lt; filename'. The ysh will also work as a standalone filter. It will read anything on STDIN as a YAML stream and write the Perl output to STDOUT. You can say (on most Unix systems):</p>

<pre>    cat yaml.file | ysh | less
</pre> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt>-MYAML::Module</dt> 
<dd>Set the YAML implementation module you wish.</dd> 
<dt>-l</dt> 
<dd>Keep a log of all ysh activity in './ysh.log'. If the log file already exists, new content will be concatenated to it.</dd> 
<dt>-L</dt> 
<dd>Keep a log of all ysh activity in './ysh.log'. If the log file already exists, it will be deleted first.</dd> 
<dt>-r</dt> 
<dd>Test roundtripping. Every piece of Perl code entered will be Dumped, Loaded, and Dumped again. If the two stores do not match, an error message will be reported.</dd> 
<dt>-R</dt> 
<dd>Same as above, except that a <b>confirmation</b> message will be printed when the roundtrip succeeds.</dd> 
<dt>-i&lt;number&gt;</dt> 
<dd>Specify the number of characters to indent each level. This is the same as setting $YAML::Indent.</dd> 
<dt>-ub</dt> 
<dd>Shortcut for setting '$YAML::UseBlock = 1'. Force multiline scalars to use 'block' style.</dd> 
<dt>-uf</dt> 
<dd>Shortcut for setting '$YAML::UseFold = 1'. Force multiline scalars to use 'folded' style.</dd> 
<dt>-uc</dt> 
<dd>Shortcut for setting '$YAML::UseCode = 1'. Allows subroutine references to be processed.</dd> 
<dt>-nh</dt> 
<dd>Shortcut for setting '$YAML::UseHeader = 0'.</dd> 
<dt>-nv</dt> 
<dd>Shortcut for setting '$YAML::UseVersion = 0'.</dd> 
<dt>-v</dt> 
<dd>Print the versions of ysh and the YAML implementation module in use.</dd> 
<dt>-V</dt> 
<dd>In addition to the -v info, print the versions of YAML related modules.</dd> 
<dt>-h</dt> 
<dd>Print a help message.</dd>
</dl> <h3>YSH_OPT</h3>
<p>If you don't want to enter your favorite options every time you enter ysh, you can put the options into the &quot;YSH_OPT&quot; environment variable. Do something like this:</p>

<pre>    export YSH_OPT='-i3 -uc -L'
</pre> <h2>SEE ALSO</h2>
<p>YAML</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2014. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
