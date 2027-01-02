---
title: "MARC::File::MicroLIF(3)"
name: "marc-file-microlif"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-file-microlif/"
description: "MARC::File::MicroLIF – MicroLIF-specific file handling"
---

<p>MARC::File::MicroLIF – MicroLIF-specific file handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::File::MicroLIF;
    my $file = MARC::File::MicroLIF-&gt;in( $filename );
    while ( my $marc = $file-&gt;next() ) {
        # Do something
    }
    $file-&gt;close();
    undef $file;</code></pre><h2>EXPORT</h2>
<p>None.</p>
<p>The buffer must be large enough to handle any valid record because we don't check for cases like a CR/LF pair or an end-of-record/CR/LF trio being only partially in the buffer.</p>
<p>The max valid record is the max MARC record size (99999) plus one or two characters per tag (CR, LF, or CR/LF). It's hard to say what the max number of tags is, so here we use 6000. (6000 tags can be squeezed into a MARC record only if every tag has only one subfield containing a maximum of one character, or if data from multiple tags overlaps in the MARC record body. We're pretty safe.)</p> <h2>METHODS</h2> <h3><b>in()</b></h3>
<p>Opens a MicroLIF file for reading.</p>
<p>Gets the next chunk of data. If $want_line is true then you get the next chunk ending with any combination of \r and \n of any length. If it is false or not passed then you get the next chunk ending with \x60 followed by any combination of \r and \n of any length.</p>
<p>All trailing \r and \n are stripped.</p> <h3><b>header()</b></h3>
<p>If the MicroLIF file has a file header then the header is returned. If the file has no header or the file has not yet been opened then &quot;undef&quot; is returned.</p> <h3><b>decode()</b></h3>
<p>Decodes a MicroLIF record and returns a USMARC record.</p>
<p>Can be called in one of three different ways:</p>

<pre>    $object-&gt;decode( $lif )
    MARC::File::MicroLIF-&gt;decode( $lif )
    MARC::File::MicroLIF::decode( $lif )
</pre>  <h2>RELATED MODULES</h2>
<p>MARC::File</p> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy@petdance.com&gt;&quot;</p>
