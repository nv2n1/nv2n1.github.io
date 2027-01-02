---
title: "Biber::Output::base(3)"
name: "biber-output-base"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-output-base/"
description: "Biber::Output::base – base class for Biber output modules."
---

<p>Biber::Output::base – base class for Biber output modules.</p> <h3>new</h3>
<pre>    Initialize a Biber::Output::base object
</pre> <h3>set_output_target_file</h3>
<pre>    Set the output target file of a Biber::Output::base object
    A convenience around set_output_target so we can keep track of the
    filename. Returns an IO::File object for the target
</pre> <h3>get_output_target_file</h3>
<pre>  Get the output target file name
</pre> <h3>set_output_target</h3>
<pre>    Set the output target of a Biber::Output::base object
</pre> <h3>set_output_head</h3>
<pre>    Set the output head of a Biber::Output::base object
    $data could be anything - the caller is expected to know.
</pre> <h3>set_output_tail</h3>
<pre>    Set the output tail of a Biber::Output::base object
    $data could be anything - the caller is expected to know.
</pre> <h3>get_output_head</h3>
<pre>    Get the output head of a Biber::Output object
    $data could be anything - the caller is expected to know.
    Mainly used in debugging
</pre> <h3>get_output_tail</h3>
<pre>    Get the output tail of a Biber::Output object
    $data could be anything - the caller is expected to know.
    Mainly used in debugging
</pre> <h3>add_output_head</h3>
<pre>    Add to the head output data of a Biber::Output::base object
    The base class method just does a string append
</pre> <h3>add_output_tail</h3>
<pre>    Add to the tail output data of a Biber::Output::base object
    The base class method just does a string append
</pre> <h3>set_output_section</h3>
<pre>  Records the section object in the output object
  We need some information from this when writing the output
</pre> <h3>get_output_section</h3>
<pre>  Retrieve the output section object
</pre> <h3>get_output_entries</h3>
<pre>    Get the sorted order output data for all entries in a list as array ref
    Used really only in tests as it instantiates list dynamic information so
    we can see it in tests. As a result, we have to NFC() the result to mimic
    real output since UTF-8 output is assumed in most tests.
</pre> <h3>get_output_macros</h3>
<pre>    Get the output macros for tool mode tests
</pre> <h3>get_output_comments</h3>
<pre>    Get the output comments for tool mode tests
</pre> <h3>clear_output_macros</h3>
<pre>    Clear the output macros
</pre> <h3>clear_output_comments</h3>
<pre>    Clear the output comments
</pre> <h3>get_output_entry</h3>
<pre>    Get the output data for a specific entry.
    Used really only in tests as it instantiates list dynamic information so
    we can see it in tests. As a result, we have to NFC() the result to mimic
    real output since UTF-8 output is assumed in most tests.
</pre> <h3>set_output_entry</h3>
<pre>    Add an entry output to a Biber::Output::base object
    The base class method just does a dump
</pre> <h3>create_output_misc</h3>
<pre>    Create the output for misc bits and pieces like preamble and closing
    macro call and add to output object.
</pre> <h3>create_output_section</h3>
<pre>    Create the output from the sections data and push it into the
    output object.
</pre> <h3>set_output_keyalias</h3>
<pre>  Set the output for a key which is an alias to another key
</pre> <h3>set_output_undefkey</h3>
<pre>  Set the output for an undefined key
</pre> <h3>output</h3>
<pre>    Generic base output method
</pre> <h2>AUTHORS</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
