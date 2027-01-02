---
title: "Archive::Cpio(3)"
name: "archive-cpio"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive-cpio/"
description: "Archive::Cpio – module for manipulations of cpio archives"
---

<p>Archive::Cpio – module for manipulations of cpio archives</p> <h2>SYNOPSIS</h2>
<pre><code>    use Archive::Cpio;
    # simple example removing entry "foo"
    my $cpio = Archive::Cpio-&gt;new;
    $cpio-&gt;read($file);
    $cpio-&gt;remove('foo');
    $cio-&gt;write($file);
     # more complex example, filtering on the fly
    my $cpio = Archive::Cpio-&gt;new;
    $cpio-&gt;read_with_handler(\*STDIN,
                sub {
                    my ($e) = @_;
                    if ($e-&gt;name ne 'foo') {
                        $cpio-&gt;write_one(\*STDOUT, $e);
                    }
                });
    $cpio-&gt;write_trailer(\*STDOUT);</code></pre><h2>DESCRIPTION</h2>
<p>Archive::Cpio provides a few functions to read and write cpio files.</p> <h3>Archive::Cpio-&gt;<b>new()</b></h3>
<p>Create an object</p> <h3>$cpio-&gt;read($filename)</h3> <h3>$cpio-&gt;read($filehandle)</h3>
<p>Reads the cpio file</p> <h3>$cpio-&gt;write($filename)</h3> <h3>$cpio-&gt;write($filehandle)</h3>
<p>Writes the entries and the trailer</p> <h3>$cpio-&gt;remove(@filenames)</h3>
<p>Removes any entries with names matching any of the given filenames from the in-memory archive</p> <h3>$cpio-&gt;get_files([ @filenames ])</h3>
<p>Returns a list of &quot;Archive::Cpio::File&quot; (after a &quot;$cpio-&quot;read&gt;)</p> <h3>$cpio-&gt;get_file($filename)</h3>
<p>Returns the &quot;Archive::Cpio::File&quot; matching &quot;$filename&lt; (after a &quot;$cpio-&quot;read&quot;)</p> <h3>$cpio-&gt;add_data($filename, $data, $opthashref)</h3>
<p>Takes a filename, a scalar full of data and optionally a reference to a hash with specific options.</p>
<p>Will add a file to the in-memory archive, with name $filename and content $data. Specific properties can be set using $opthashref.</p> <h3>$cpio-&gt;read_with_handler($filehandle, $coderef)</h3>
<p>Calls the handler function on each header. An &quot;Archive::Cpio::File&quot; is passed as a parameter</p> <h3>$cpio-&gt;write_one($filehandle, $entry)</h3>
<p>Writes a &quot;Archive::Cpio::File&quot; (beware, a valid cpio needs a trailer using &quot;write_trailer&quot;)</p> <h3>$cpio-&gt;write_trailer($filehandle)</h3>
<p>Writes the trailer to finish the cpio file</p> <h2>AUTHOR</h2>
<p>Pascal Rigaux &lt;pixel@mandriva.com&gt;</p>
