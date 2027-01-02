---
title: "tap2junit(1)"
name: "tap2junit"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tap2junit/"
description: "tap2junit – Converts TAP output to JUnit"
---

<p>tap2junit – Converts TAP output to JUnit</p> <h2>SYNOPSIS</h2>
<pre><code>  tap2junit [options] &lt;filename&gt; &lt;filename&gt; ...
  Options:
    --suffix &lt;suffix&gt;   Suffix for JUnit output files (default ".xml")
    --verbose           Display verbose status during conversion
    --name &lt;name&gt;       Provide explicit name for the JUnit test
    --help/-?           Display brief help message
    --man               Display full documentation</code></pre><h2>DESCRIPTION</h2>
<p>&quot;tap2junit&quot; converts TAP output to JUnit.</p>
<p>Give it a list of files containing TAP results and it will create a series of <i>????.junit.xml</i> output files containing the JUnit representations of that TAP contained in the files.</p>
<p>If you specify <i>-</i> as the filename, &quot;tap2junit&quot; will read from STDIN and write to STDOUT. You may also want to use the &quot;--name&quot; option to name the test explicitly (as the default name of &quot;-&quot; isn't going to make much sense).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--suffix &lt;suffix&gt;</b></dt> 
<dd>Specifies the suffix which is appended to all of the input files, in order to generate the filename for the JUnit XML file that is being output. <p>If you want to live dangerously and over-write your original TAP files, you can set this to &quot;&quot; and your original TAP files will be over-written.</p> <p>Defaults to <i>.xml</i></p> </dd> 
<dt><b>--verbose</b></dt> 
<dd>Display verbose status information during the conversion (telling you which TAP file its working on).</dd> 
<dt><b>--name &lt;name&gt;</b></dt> 
<dd>Specifies an explicit name for the JUnit test. If no name is provided, a default name will be constructed based on the full path of the TAP file being processed. <p>This option has also been aliased as &quot;--junit_name&quot; to provide compatibility with a patch from Joe McMahon.</p> </dd> 
<dt><b>--help/-?</b></dt> 
<dd>Display brief help message.</dd> 
<dt><b>--man</b></dt> 
<dd>Displays the full documentation.</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham TerMarsch &lt;cpan@howlingfrog.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010, Graham TerMarsch. All Rights Reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>TAP::Formatter::JUnit.</p>
