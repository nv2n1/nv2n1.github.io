---
title: "MARC::Batch(3)"
name: "marc-batch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-batch/"
description: "MARC::Batch – Perl module for handling files of MARC::Record objects"
---

<p>MARC::Batch – Perl module for handling files of MARC::Record objects</p> <h2>SYNOPSIS</h2>
<p>MARC::Batch hides all the file handling of files of "MARC::Record"s. "MARC::Record" still does the file I/O, but "MARC::Batch" handles the multiple-file aspects.</p><pre><code>    use MARC::Batch;
    # If you have weird control fields...
    use MARC::Field;
    MARC::Field-&gt;allow_controlfield_tags('FMT', 'LDX');    
    
    my $batch = MARC::Batch-&gt;new( 'USMARC', @files );
    while ( my $marc = $batch-&gt;next ) {
        print $marc-&gt;subfield(245,"a"), "\n";
    }</code></pre><h2>EXPORT</h2>
<p>None. Everything is a class method.</p> <h2>METHODS</h2> <h3>new( $type, @files )</h3>
<p>Create a &quot;MARC::Batch&quot; object that will process @files.</p>
<p>$type must be either &quot;USMARC&quot; or &quot;MicroLIF&quot;. If you want to specify &quot;MARC::File::USMARC&quot; or &quot;MARC::File::MicroLIF&quot;, that's OK, too. &quot;new()&quot; returns a new MARC::Batch object.</p>
<p>@files can be a list of filenames:</p>

<pre>    my $batch = MARC::Batch-&gt;new( 'USMARC', 'file1.marc', 'file2.marc' );
</pre>
<p>Your @files may also contain filehandles. So if you've got a large file that's gzipped you can open a pipe to <i>gzip</i> and pass it in:</p>

<pre>    my $fh = IO::File-&gt;new( 'gunzip -c marc.dat.gz |' );
    my $batch = MARC::Batch-&gt;new( 'USMARC', $fh );
</pre>
<p>And you can mix and match if you really want to:</p>

<pre>    my $batch = MARC::Batch-&gt;new( 'USMARC', $fh, 'file1.marc' );
</pre> <h3><b>next()</b></h3>
<p>Read the next record from that batch, and return it as a MARC::Record object. If the current file is at EOF, close it and open the next one. &quot;next()&quot; will return &quot;undef&quot; when there is no more data to be read from any batch files.</p>
<p>By default, &quot;next()&quot; also will return &quot;undef&quot; if an error is encountered while reading from the batch. If not checked for this can cause your iteration to terminate prematurely. To alter this behavior, see &quot;strict_off()&quot;. You can retrieve warning messages using the &quot;warnings()&quot; method.</p>
<p>Optionally you can pass in a filter function as a subroutine reference if you are only interested in particular fields from the record. This can boost performance.</p> <h3><b>strict_off()</b></h3>
<p>If you would like &quot;MARC::Batch&quot; to continue after it has encountered what it believes to be bad MARC data then use this method to turn strict <b>OFF</b>. A call to &quot;strict_off()&quot; always returns true (1).</p>
<p>&quot;strict_off()&quot; can be handy when you don't care about the quality of your MARC data, and just want to plow through it. For safety, &quot;MARC::Batch&quot; strict is <b>ON</b> by default.</p> <h3><b>strict_on()</b></h3>
<p>The opposite of &quot;strict_off()&quot;, and the default state. You shouldn't have to use this method unless you've previously used &quot;strict_off()&quot;, and want it back on again. When strict is <b>ON</b> calls to <b>next()</b> will return undef when an error is encountered while reading MARC data. <b>strict_on()</b> always returns true (1).</p> <h3><b>warnings()</b></h3>
<p>Returns a list of warnings that have accumulated while processing a particular batch file. As a side effect the warning buffer will be cleared.</p>

<pre>    my @warnings = $batch-&gt;warnings();
</pre>
<p>This method is also used internally to set warnings, so you probably don't want to be passing in anything as this will set warnings on your batch object.</p>
<p>&quot;warnings()&quot; will return the empty list when there are no warnings.</p> <h3><b>warnings_off()</b></h3>
<p>Turns off the default behavior of printing warnings to STDERR. However, even with warnings off the messages can still be retrieved using the <b>warnings()</b> method if you wish to check for them.</p>
<p>&quot;warnings_off()&quot; always returns true (1).</p> <h3><b>warnings_on()</b></h3>
<p>Turns on warnings so that diagnostic information is printed to STDERR. This is on by default so you shouldn't have to use it unless you've previously turned off warnings using <b>warnings_off()</b>.</p>
<p><b>warnings_on()</b> always returns true (1).</p> <h3><b>filename()</b></h3>
<p>Returns the currently open filename or &quot;undef&quot; if there is not currently a file open on this batch object.</p> <h2>RELATED MODULES</h2>
<p>MARC::Record, MARC::Lint</p> <h2>TODO</h2>
<p>None yet. Send me your ideas and needs.</p> <h2>LICENSE</h2>
<p>This code may be distributed under the same terms as Perl itself.</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy@petdance.com&gt;&quot;</p>
