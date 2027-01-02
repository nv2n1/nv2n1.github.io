---
title: "MARC::File(3)"
name: "marc-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-file/"
description: "MARC::File – Base class for files of MARC records"
---

<p>MARC::File – Base class for files of MARC records</p> <h2>SYNOPSIS</h2>
<pre><code>    use MARC::File::USMARC;
    # If you have weird control fields...
    use MARC::Field;
    MARC::Field-&gt;allow_controlfield_tags('FMT', 'LDX');    
    my $file = MARC::File::USMARC-&gt;in( $filename );
    while ( my $marc = $file-&gt;next() ) {
        # Do something
    }
    $file-&gt;close();
    undef $file;</code></pre><h2>EXPORT</h2>
<p>None.</p> <h2>METHODS</h2> <h3><b>in()</b></h3>
<p>Opens a file for import. Ordinarily you will use &quot;MARC::File::USMARC&quot; or &quot;MARC::File::MicroLIF&quot; to do this.</p>

<pre>    my $file = MARC::File::USMARC-&gt;in( 'file.marc' );
</pre>
<p>Returns a &quot;MARC::File&quot; object, or &quot;undef&quot; on failure. If you encountered an error the error message will be stored in $MARC::File::ERROR.</p>
<p>Optionally you can also pass in a filehandle, and &quot;MARC::File&quot;. will &quot;do the right thing&quot;.</p>

<pre>    my $handle = IO::File-&gt;new( 'gunzip -c file.marc.gz |' );
    my $file = MARC::File::USMARC-&gt;in( $handle );
</pre> <h3>next( [\&amp;filter_func] )</h3>
<p>Reads the next record from the file handle passed in.</p>
<p>The $filter_func is a reference to a filtering function. Currently, only USMARC records support this. See MARC::File::USMARC's &quot;decode()&quot; function for details.</p>
<p>Returns a MARC::Record reference, or &quot;undef&quot; on error.</p> <h3><b>skip()</b></h3>
<p>Skips over the next record in the file. Same as &quot;next()&quot;, without the overhead of parsing a record you're going to throw away anyway.</p>
<p>Returns 1 or undef.</p> <h3><b>warnings()</b></h3>
<p>Simlilar to the methods in MARC::Record and MARC::Batch, &quot;warnings()&quot; will return any warnings that have accumulated while processing this file; and as a side-effect will clear the warnings buffer.</p> <h3><b>close()</b></h3>
<p>Closes the file, both from the object's point of view, and the actual file.</p> <h3><b>write()</b></h3>
<p>Writes a record to the output file. This method must be overridden in your subclass.</p> <h3><b>decode()</b></h3>
<p>Decodes a record into a USMARC format. This method must be overridden in your subclass.</p> <h2>RELATED MODULES</h2>
<p>MARC::Record</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>&quot;out()&quot; method <p>We only handle files for input right now.</p> </dd>
</dl> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy@petdance.com&gt;&quot;</p>
