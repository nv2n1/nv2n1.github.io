---
title: "Dpkg::Compression::FileHandle(3)"
name: "dpkg-compression-filehandle"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-compression-filehandle/"
description: "Dpkg::Compression::FileHandle – class dealing transparently with file compression"
---

<p>Dpkg::Compression::FileHandle – class dealing transparently with file compression</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dpkg::Compression::FileHandle;
    my ($fh, @lines);
    $fh = Dpkg::Compression::FileHandle-&gt;new(filename =&gt; 'sample.gz');
    print $fh "Something\n";
    close $fh;
    $fh = Dpkg::Compression::FileHandle-&gt;new();
    open($fh, '&gt;', 'sample.bz2');
    print $fh "Something\n";
    close $fh;
    $fh = Dpkg::Compression::FileHandle-&gt;new();
    $fh-&gt;open('sample.xz', 'w');
    $fh-&gt;print("Something\n");
    $fh-&gt;close();
    $fh = Dpkg::Compression::FileHandle-&gt;new(filename =&gt; 'sample.gz');
    @lines = &lt;$fh&gt;;
    close $fh;
    $fh = Dpkg::Compression::FileHandle-&gt;new();
    open($fh, '&lt;', 'sample.bz2');
    @lines = &lt;$fh&gt;;
    close $fh;
    $fh = Dpkg::Compression::FileHandle-&gt;new();
    $fh-&gt;open('sample.xz', 'r');
    @lines = $fh-&gt;getlines();
    $fh-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>Dpkg::Compression::FileHandle is a class that can be used like any filehandle and that deals transparently with compressed files. By default, the compression scheme is guessed from the filename but you can override this behavior with the method <b>set_compression()</b>.</p>
<p>If you don't open the file explicitly, it will be auto-opened on the first read or write operation based on the filename set at creation time (or later with the <b>set_filename()</b> method).</p>
<p>Once a file has been opened, the filehandle must be closed before being able to open another file.</p> <h2>STANDARD FUNCTIONS</h2>
<p>The standard functions acting on filehandles should accept a Dpkg::Compression::FileHandle object transparently including <b>open()</b> (only when using the variant with 3 parameters), <b>close()</b>, <b>binmode()</b>, <b>eof()</b>, <b>fileno()</b>, <b>getc()</b>, <b>print()</b>, <b>printf()</b>, <b>read()</b>, <b>sysread()</b>, <b>say()</b>, <b>write()</b>, <b>syswrite()</b>, <b>seek()</b>, <b>sysseek()</b>, <b>tell()</b>.</p>
<p>Note however that <b>seek()</b> and <b>sysseek()</b> will only work on uncompressed files as compressed files are really pipes to the compressor programs and you can't seek on a pipe.</p> <h2>FileHandle METHODS</h2>
<p>The class inherits from IO::File so all methods that work on this class should work for Dpkg::Compression::FileHandle too. There may be exceptions though.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>$fh = Dpkg::Compression::FileHandle-&gt;new(%opts)</dt> 
<dd>Creates a new filehandle supporting on-the-fly compression/decompression. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>filename</b></dt> 
<dd>See $fh-&gt;<b>set_filename()</b>.</dd> 
<dt><b>compression</b></dt> 
<dd>See $fh-&gt;<b>set_compression()</b>.</dd> 
<dt><b>compression_level</b></dt> 
<dd>See $fh-&gt;<b>set_compression_level()</b>.</dd> 
<dt><b>add_comp_ext</b></dt> 
<dd>If set to true, then the extension corresponding to the selected compression scheme is automatically added to the recorded filename. It's obviously incompatible with automatic detection of the compression method.</dd>
</dl> 
<dl> 
<dt>$fh-&gt;ensure_open($mode, %opts)</dt> 
<dd>Ensure the file is opened in the requested mode (&quot;r&quot; for read and &quot;w&quot; for write). The options are passed down to the compressor's <b>spawn()</b> call, if one is used. Opens the file with the recorded filename if needed. If the file is already open but not in the requested mode, then it errors out.</dd> 
<dt>$fh-&gt;set_compression($comp)</dt> 
<dd>Defines the compression method used. $comp should one of the methods supported by Dpkg::Compression or &quot;none&quot; or &quot;auto&quot;. &quot;none&quot; indicates that the file is uncompressed and &quot;auto&quot; indicates that the method must be guessed based on the filename extension used.</dd> 
<dt>$fh-&gt;set_compression_level($level)</dt> 
<dd>Indicate the desired compression level. It should be a value accepted by the function <b>compression_is_valid_level()</b> of Dpkg::Compression.</dd> 
<dt>$fh-&gt;set_filename($name, [$add_comp_ext])</dt> 
<dd>Use $name as filename when the file must be opened/created. If $add_comp_ext is passed, it indicates whether the default extension of the compression method must be automatically added to the filename (or not).</dd> 
<dt>$file = $fh-&gt;<b>get_filename()</b></dt> 
<dd>Returns the filename that would be used when the filehandle must be opened (both in read and write mode). This function errors out if &quot;add_comp_ext&quot; is enabled while the compression method is set to &quot;auto&quot;. The returned filename includes the extension of the compression method if &quot;add_comp_ext&quot; is enabled.</dd> 
<dt>$ret = $fh-&gt;<b>use_compression()</b></dt> 
<dd>Returns &quot;0&quot; if no compression is used and the compression method used otherwise. If the compression is set to &quot;auto&quot;, the value returned depends on the extension of the filename obtained with the <b>get_filename()</b> method.</dd> 
<dt>$real_fh = $fh-&gt;<b>get_filehandle()</b></dt> 
<dd>Returns the real underlying filehandle. Useful if you want to pass it along in a derived class.</dd>
</dl> <h2>DERIVED CLASSES</h2>
<p>If you want to create a class that inherits from Dpkg::Compression::FileHandle you must be aware that the object is a reference to a GLOB that is returned by <b>Symbol::gensym()</b> and as such it's not a HASH.</p>
<p>You can store internal data in a hash but you have to use &quot;*$self-&quot;{...}&gt; to access the associated hash like in the example below:</p>

<pre>    sub set_option {
        my ($self, $value) = @_;
        *$self-&gt;{option} = $value;
    }
</pre> <h2>CHANGES</h2> <h3>Version 1.01 (dpkg 1.17.11)</h3>
<p>New argument: $fh-&gt;<b>ensure_open()</b> accepts an %opts argument.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
