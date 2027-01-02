---
title: "Shell::Perl::Dumper(3)"
name: "shell-perl-dumper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shell-perl-dumper/"
description: "Shell::Perl::Dumper – Dumpers for Shell::Perl"
---

<p>Shell::Perl::Dumper – Dumpers for Shell::Perl</p> <h2>SYNOPSYS</h2>
<pre>    use Shell::Perl::Dumper;
    $dumper = Shell::Perl::Dumper::Plain-&gt;new;
    print $dumper-&gt;dump_scalar($scalar);
    print $dumper-&gt;dump_list(@list);
</pre> <h2>DESCRIPTION</h2>
<p>In &quot;pirl&quot;, the result of the evaluation is transformed into a string to be printed. As this result may be a pretty complex data structure, the shell provides a hook for you to pretty-print these answers just the way you want.</p>
<p>By default, &quot;pirl&quot; will try to convert the results via &quot;Data::Dump&quot;. That means the output will be Perl code that may be run to get the data structure again. Alternatively, the shell may use &quot;Data::Dumper&quot; or &quot;Data::Dump::Streamer&quot; with almost the same result with respect to the representation as Perl code. (But the output of the modules differ enough for sufficiently complex data.)</p>
<p>Other options are to set the output to produce YAML or a plain simple-minded solution which basically turns the result to string via simple interpolation.</p>
<p>All of these are implemented via <i>dumper objects</i>. Dumpers are meant to be used like that:</p>

<pre>   $dumper = Some::Dumper::Class-&gt;new; # build a dumper
   $s = $dumper-&gt;dump_scalar($scalar); # from scalar to string
   $s = $dumper-&gt;dump_list(@list); # from list to string
</pre> <h3>METHODS</h3>
<p>The following methods compose the expected API of a dumper, as used by Shell::Perl.</p>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    $dumper = $class-&gt;new(@args);
    </pre> <p>Constructs a dumper.</p> </dd> 
<dt><b>dump_scalar</b></dt> 
<dd> <pre>    $s = $dumper-&gt;dump_scalar($scalar);
    </pre> <p>Turns a scalar into a string representation.</p> </dd> 
<dt><b>dump_list</b></dt> 
<dd> <pre>    $s = $dumper-&gt;dump_list(@list);
    </pre> <p>Turns a list into a string representation.</p> </dd> 
<dt><b>is_available</b></dt> 
<dd> <pre>    $ok = $class-&gt;is_available
    </pre> <p>This is an <i>optional</i> class method. If it exists, it means that the class has external dependencies (like &quot;Shell::Perl::Data::Dump&quot; depends on &quot;Data::Dump&quot;) and whether these may be loaded when needed. If they can, this method returns true. Otherwise, returning false means that a dumper instance of this class probably cannot work. This is typically because the dependency is not installed or cannot be loaded due to an installation problem.</p> <p>This is the algorithm used by Shell::Perl XXX XXX XXX</p>  <pre>    1.
    </pre> </dd>
</dl> <h2>THE STANDARD DUMPERS</h2>
<p>Shell::Perl provides four standard dumpers:</p>

<pre>    * Shell::Perl::Data::Dump
    * Shell::Perl::Data::Dumper
    * Shell::Perl::Data::Dump::Streamer
    * Shell::Perl::Dumper::YAML
    * Shell::Perl::Dumper::Plain
</pre>
<p>which corresponds to the four options of the command &quot; :set out &quot;: &quot;D&quot;, &quot;DD&quot;, &quot;DDS&quot;, &quot;Y&quot;, and &quot;P&quot; respectively.</p> <h3>Data::Dump</h3>
<p>The package &quot;Shell::Perl::Data::Dump&quot; implements a dumper which uses Data::Dump to turn Perl variables into a string representation.</p>
<p>It is used like this:</p>

<pre>    use Shell::Perl::Dumper;
    if (!Shell::Perl::Data::Dump-&gt;is_available) {
        die &quot;the dumper cannot be loaded correctly&quot;
    }
    $dumper = Shell::Perl::Data::Dump-&gt;new;
    print $dumper-&gt;dump_scalar($scalar);
    print $dumper-&gt;dump_list(@list);
</pre>
<p>Examples of its output:</p>

<pre>    pirl &gt; :set out D
    pirl &gt; { a =&gt; 3 } #scalar
    { a =&gt; 3 }
    pirl &gt; (1, 2, &quot;a&quot;) #list
    (1, 2, &quot;a&quot;)
</pre> <h3>Data::Dumper</h3>
<p>The package &quot;Shell::Perl::Data::Dumper&quot; implements a dumper which uses Data::Dumper to turn Perl variables into a string representation.</p>
<p>It is used like this:</p>

<pre>    use Shell::Perl::Dumper;
    if (!Shell::Perl::Data::Dumper-&gt;is_available) {
        die &quot;the dumper cannot be loaded correctly&quot;
    }
    $dumper = Shell::Perl::Data::Dumper-&gt;new;
    print $dumper-&gt;dump_scalar($scalar);
    print $dumper-&gt;dump_list(@list);
</pre>
<p>Examples of its output:</p>

<pre>    pirl &gt; :set out DD
    pirl &gt; { a =&gt; 3 } #scalar
    @var = (
             {
               'a' =&gt; 3
             }
           );
    pirl &gt; (1, 2, &quot;a&quot;) #list
    @var = (
             1,
             2,
             'a'
           );
</pre> <h3>YAML</h3>
<p>The package &quot;Shell::Perl::Dumper::YAML&quot; implements a dumper which uses YAML::Syck or YAML to turn Perl variables into a string representation.</p>
<p>It is used like this:</p>

<pre>    use Shell::Perl::Dumper;
    if (!Shell::Perl::Dumper::YAML-&gt;is_available) {
        die &quot;the dumper cannot be loaded correctly&quot;
    }
    $dumper = Shell::Perl::Dumper::YAML-&gt;new;
    print $dumper-&gt;dump_scalar($scalar);
    print $dumper-&gt;dump_list(@list);
</pre>
<p>Examples of its output:</p>

<pre>    pirl &gt; :set out Y
    pirl @&gt; { a =&gt; 3 } #scalar
    ---
    a: 3
    pirl @&gt; (1, 2, &quot;a&quot;) #list
    --- 1
    --- 2
    --- a
</pre>
<p>When loading, &quot;YAML::Syck&quot; is preferred to &quot;YAML&quot;. If it is not available, the &quot;YAML&quot; module is the second option.</p> <h3>Data::Dump::Streamer</h3>
<p>The documentation is yet to be written.</p> <h3>Plain Dumper</h3>
<p>The package &quot;Shell::Perl::Dumper::Plain&quot; implements a dumper which uses string interpolation to turn Perl variables into strings.</p>
<p>It is used like this:</p>

<pre>    use Shell::Perl::Dumper;
    $dumper = Shell::Perl::Dumper::Plain-&gt;new;
    print $dumper-&gt;dump_scalar($scalar);
    print $dumper-&gt;dump_list(@list);
</pre>
<p>Examples of its output:</p>

<pre>    pirl &gt; :set out P
    pirl &gt; { a =&gt; 3 } #scalar
    HASH(0x1094d2c0)
    pirl &gt; (1, 2, &quot;a&quot;) #list
    1       2       a
</pre> <h2>SEE ALSO</h2>
<p>See Shell::Perl for more documentation.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007–2017 by Adriano R. Ferreira</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
