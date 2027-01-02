---
title: "OpaL::read(3)"
name: "opal-read"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opal-read/"
description: "OpaL::read – Perl extension for reading files and commands."
---

<p>OpaL::read – Perl extension for reading files and commands.</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpaL::read qw(functions);</code></pre><p>No functions or variables are exported automaticly so you have to specify them here.</p><h2>DESCRIPTION</h2>
<p>OpaL::read is used for reading files and commands.</p>
<p>All functions are autoloaded so they will not be loaded into memory if you have not used them before.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>readfile</b></dt> 
<dd>Reads the content of the specified file and returns a list with the all lines. <p>USAGE: <br/> @foo = &quot;readfile&quot;($filename);</p> </dd> 
<dt><b>readfileline</b></dt> 
<dd>Reads the first line of the specified file and returns a scalar with that line. <p>USAGE: <br/> $foo = &quot;readfileline&quot;($filename);</p> </dd> 
<dt><b>readscalarfile</b></dt> 
<dd>Reads the content of the specified file and returns a scalar with the entire content. <p>USAGE: <br/> $foo = &quot;readscalarfile&quot;(&quot;filename&quot;);</p> </dd> 
<dt><b>readcommand</b></dt> 
<dd>Reads the content from the output of the specified command and returns a list with the all lines. <p>USAGE: <br/> @foo = &quot;readcommand&quot;(&quot;command&quot;);</p> </dd> 
<dt><b>readcommandline</b></dt> 
<dd>Reads the first line from output of the specified command and returns a scalar with that line. <p>USAGE: <br/> $foo = &quot;readcommandline&quot;(&quot;command)&quot;;</p> </dd> 
<dt><b>readscalarfile</b></dt> 
<dd>Reads the content for the output of the specified file and returns a scalar with the entire content. <p>USAGE: <br/> $foo = &quot;readscalarcommand&quot;($command);</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ola Lundqvist &lt;ola@inguza.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
