---
title: "FFI::Probe(3)"
name: "ffi-probe"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-probe/"
description: "FFI::Probe – System detection and probing for FFI extensions."
---

<p>FFI::Probe – System detection and probing for FFI extensions.</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Probe;
 
 my $probe = FFI::Probe-&gt;new;
 $probe-&gt;check_header('foo.h');
 ...</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an interface for probing for system capabilities. It is used internally as part of the FFI::Platypus build process, but it may also be useful for extensions that use Platypus as well.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $probe = FFI::Probe-&gt;new(%args);
</pre>
<p>Creates a new instance.</p>
<dl> 
<dt>log</dt> 
<dd>Path to a log or file handle to write to.</dd> 
<dt>data_filename</dt> 
<dd>Path to a file which will be used to store/cache results.</dd>
</dl> <h2>METHODS</h2> <h3>check_header</h3>
<pre> my $bool = $probe-&gt;check_header($header);
</pre>
<p>Checks that the given C header file is available. Stores the result, and returns a true/false value.</p> <h3>check_cpp</h3> <h3>check_eval</h3>
<pre> my $bool = $probe&gt;check_eval(%args);
</pre>
<dl> 
<dt>headers</dt> 
<dd>Any additional headers.</dd> 
<dt>decl</dt> 
<dd>Any C declarations that need to be made before the &quot;dlmain&quot; function.</dd> 
<dt>stmt</dt> 
<dd>Any C statements that should be made before the evaluation.</dd> 
<dt>eval</dt> 
<dd>Any evaluations that should be returned.</dd>
</dl> <h3>check</h3> <h3>check_type_int</h3>
<pre> my $type = $probe-&gt;check_type_int($type);
</pre> <h3>check_type_enum</h3>
<pre> my $type = $probe-&gt;check_type_enum;
</pre> <h3>check_type_enum</h3>
<pre> my $type = $probe-&gt;check_type_enum;
</pre> <h3>check_type_float</h3>
<pre> my $type = $probe-&gt;check_type_float($type);
</pre> <h3>check_type_pointer</h3>
<pre> my $type = $probe-&gt;check_type_pointer;
</pre> <h3>set</h3>
<pre> $probe-&gt;set(@key, $value);
</pre>
<p>Used internally to store a value.</p> <h3>save</h3>
<pre> $probe-&gt;save;
</pre>
<p>Saves the values already detected.</p> <h3>data</h3>
<pre> my $data = $probe-&gt;data;
</pre>
<p>Returns a hashref of the data already detected.</p> <h3>log</h3>
<pre> $probe-&gt;log($string);
</pre>
<p>Sends the given string to the log.</p> <h3>log_code</h3>
<pre> $prbe-&gt;log_code($string);
</pre>
<p>Sends the given multi-line code block to the log.</p> <h3>template</h3>
<pre> my $template = $probe-&gt;template;
</pre>
<p>Returns the C code template used for &quot;check_eval&quot; and other &quot;check_&quot; methods.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dylan Cali (calid)</p>
<p>pipcet</p>
<p>Zaki Mughal (zmughal)</p>
<p>Fitz Elliott (felliott)</p>
<p>Vickenty Fesunov (vyf)</p>
<p>Gregor Herrmann (gregoa)</p>
<p>Shlomi Fish (shlomif)</p>
<p>Damyan Ivanov</p>
<p>Ilya Pavlov (Ilya33)</p>
<p>Petr Písař (ppisar)</p>
<p>Mohammad S Anwar (MANWAR)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>Meredith (merrilymeredith, MHOWARD)</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Eric Brine (IKEGAMI)</p>
<p>szTheory</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Pete Houston (openstrike, HOUSTON)</p>
<p>Lukas Mai (MAUKE)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
