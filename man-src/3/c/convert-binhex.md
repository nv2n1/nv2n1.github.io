---
title: "Convert::BinHex(3)"
name: "convert-binhex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-binhex/"
description: "Convert::BinHex – extract data from Macintosh BinHex files"
---

<p>Convert::BinHex – extract data from Macintosh BinHex files</p>
<p>ALPHA WARNING: this code is currently in its Alpha release. Things may change drastically until the interface is hammered out: if you have suggestions or objections, please speak up now!</p> <h2>SYNOPSIS</h2>
<p>Simple functions:</p><pre><code>    use Convert::BinHex qw(binhex_crc macbinary_crc);
    # Compute HQX7-style CRC for data, pumping in old CRC if desired:
    $crc = binhex_crc($data, $crc);
    # Compute the MacBinary-II-style CRC for the data:
    $crc = macbinary_crc($data, $crc);</code></pre><p>Hex to bin, low-level interface. Conversion is actually done via an object ("Convert::BinHex::Hex2Bin") which keeps internal conversion state:</p><pre><code>    # Create and use a "translator" object:
    my $H2B = Convert::BinHex-&gt;hex2bin;    # get a converter object
    while (&lt;STDIN&gt;) {
        print $STDOUT $H2B-&gt;next($_);        # convert some more input
    }
    print $STDOUT $H2B-&gt;done;              # no more input: finish up</code></pre><p>Hex to bin, OO interface. The following operations must be done in the order shown!</p><pre><code>    # Read data in piecemeal:
    $HQX = Convert::BinHex-&gt;open(FH=&gt;\*STDIN) || die "open: $!";
    $HQX-&gt;read_header;                  # read header info
    @data = $HQX-&gt;read_data;            # read in all the data
    @rsrc = $HQX-&gt;read_resource;        # read in all the resource</code></pre><p>Bin to hex, low-level interface. Conversion is actually done via an object ("Convert::BinHex::Bin2Hex") which keeps internal conversion state:</p><pre><code>    # Create and use a "translator" object:
    my $B2H = Convert::BinHex-&gt;bin2hex;    # get a converter object
    while (&lt;STDIN&gt;) {
        print $STDOUT $B2H-&gt;next($_);        # convert some more input
    }
    print $STDOUT $B2H-&gt;done;              # no more input: finish up</code></pre><p>Bin to hex, file interface. Yes, you can convert to BinHex as well as from it!</p><pre><code>    # Create new, empty object:
    my $HQX = Convert::BinHex-&gt;new;
    # Set header attributes:
    $HQX-&gt;filename("logo.gif");
    $HQX-&gt;type("GIFA");
    $HQX-&gt;creator("CNVS");
    # Give it the data and resource forks (either can be absent):
    $HQX-&gt;data(Path =&gt; "/path/to/data");       # here, data is on disk
    $HQX-&gt;resource(Data =&gt; $resourcefork);     # here, resource is in core
    # Output as a BinHex stream, complete with leading comment:
    $HQX-&gt;encode(\*STDOUT);</code></pre><p>PLANNED!!!! Bin to hex, "CAP" interface. Thanks to Ken Lunde for suggesting this.</p><pre><code>    # Create new, empty object from CAP tree:
    my $HQX = Convert::BinHex-&gt;from_cap("/path/to/root/file");
    $HQX-&gt;encode(\*STDOUT);</code></pre><h2>DESCRIPTION</h2>
<p><b>BinHex</b> is a format used by Macintosh for transporting Mac files safely through electronic mail, as short-lined, 7-bit, semi-compressed data streams. Ths module provides a means of converting those data streams back into into binary data.</p> <h2>FORMAT</h2>
<p><i>(Some text taken from RFC-1741.)</i> Files on the Macintosh consist of two parts, called <i>forks</i>:</p>
<dl> 
<dt>Data fork</dt> 
<dd>The actual data included in the file. The Data fork is typically the only meaningful part of a Macintosh file on a non-Macintosh computer system. For example, if a Macintosh user wants to send a file of data to a user on an IBM-PC, she would only send the Data fork.</dd> 
<dt>Resource fork</dt> 
<dd>Contains a collection of arbitrary attribute/value pairs, including program segments, icon bitmaps, and parametric values.</dd>
</dl>
<p>Additional information regarding Macintosh files is stored by the Finder in a hidden file, called the &quot;Desktop Database&quot;.</p>
<p>Because of the complications in storing different parts of a Macintosh file in a non-Macintosh filesystem that only handles consecutive data in one part, it is common to convert the Macintosh file into some other format before transferring it over the network. The BinHex format squashes that data into transmittable ASCII as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>The file is output as a <b>byte stream</b> consisting of some basic header information (filename, type, creator), then the data fork, then the resource fork.</dd> 
<dt>2.</dt> 
<dd>The byte stream is <b>compressed</b> by looking for series of duplicated bytes and representing them using a special binary escape sequence (of course, any occurences of the escape character must also be escaped).</dd> 
<dt>3.</dt> 
<dd>The compressed stream is <b>encoded</b> via the &quot;6/8 hemiola&quot; common to <i>base64</i> and <i>uuencode</i>: each group of three 8-bit bytes (24 bits) is chopped into four 6-bit numbers, which are used as indexes into an ASCII &quot;alphabet&quot;. (I assume that leftover bytes are zero-padded; documentation is thin).</dd>
</dl> <h2>FUNCTIONS</h2> <h3>CRC computation</h3>
<dl> 
<dt>macbinary_crc DATA, SEED</dt> 
<dd>Compute the MacBinary-II-style CRC for the given DATA, with the CRC seeded to SEED. Normally, you start with a SEED of 0, and you pump in the previous CRC as the SEED if you're handling a lot of data one chunk at a time. That is:  <pre>    $crc = 0;
    while (&lt;STDIN&gt;) {
        $crc = macbinary_crc($_, $crc);
    }
    </pre> <p><i>Note:</i> Extracted from the <i>mcvert</i> utility (Doug Moore, April '87), using a &quot;magic array&quot; algorithm by Jim Van Verth for efficiency. Converted to Perl5 by Eryq. <b>Untested.</b></p> </dd> 
<dt>binhex_crc DATA, SEED</dt> 
<dd>Compute the HQX-style CRC for the given DATA, with the CRC seeded to SEED. Normally, you start with a SEED of 0, and you pump in the previous CRC as the SEED if you're handling a lot of data one chunk at a time. That is:  <pre>    $crc = 0;
    while (&lt;STDIN&gt;) {
        $crc = binhex_crc($_, $crc);
    }
    </pre> <p><i>Note:</i> Extracted from the <i>mcvert</i> utility (Doug Moore, April '87), using a &quot;magic array&quot; algorithm by Jim Van Verth for efficiency. Converted to Perl5 by Eryq.</p> </dd>
</dl> <h2>OO INTERFACE</h2> <h3>Conversion</h3>
<dl> 
<dt>bin2hex</dt> 
<dd><i>Class method, constructor.</i> Return a converter object. Just creates a new instance of &quot;Convert::BinHex::Bin2Hex&quot;; see that class for details.</dd> 
<dt>hex2bin</dt> 
<dd><i>Class method, constructor.</i> Return a converter object. Just creates a new instance of &quot;Convert::BinHex::Hex2Bin&quot;; see that class for details.</dd>
</dl> <h3>Construction</h3>
<dl> 
<dt>new PARAMHASH</dt> 
<dd><i>Class method, constructor.</i> Return a handle on a BinHex'able entity. In general, the data and resource forks for such an entity are stored in native format (binary) format. <p>Parameters in the PARAMHASH are the same as header-oriented method names, and may be used to set attributes:</p>  <pre>    $HQX = new Convert::BinHex filename =&gt; &quot;icon.gif&quot;,
                               type    =&gt; &quot;GIFB&quot;,
                               creator =&gt; &quot;CNVS&quot;;
    </pre> </dd> 
<dt>open PARAMHASH</dt> 
<dd><i>Class method, constructor.</i> Return a handle on a new BinHex'ed stream, for parsing. Params are:</dd>
</dl> <dl> 
<dt>Data</dt> 
<dd>Input a HEX stream from the given data. This can be a scalar, or a reference to an array of scalars.</dd> 
<dt>Expr</dt> 
<dd>Input a HEX stream from any <b>open()</b>able expression. It will be opened and binmode'd, and the filehandle will be closed either on a &quot;close()&quot; or when the object is destructed.</dd> 
<dt>FH</dt> 
<dd>Input a HEX stream from the given filehandle.</dd> 
<dt>NoComment</dt> 
<dd>If true, the parser should not attempt to skip a leading &quot;(This file...)&quot; comment. That means that the first nonwhite characters encountered must be the binhex'ed data.</dd>
</dl>  <h3>Get/set header information</h3>
<dl> 
<dt>creator [VALUE]</dt> 
<dd><i>Instance method.</i> Get/set the creator of the file. This is a four-character string (though I don't know if it's guaranteed to be printable ASCII!) that serves as part of the Macintosh's version of a MIME &quot;content-type&quot;. <p>For example, a document created by &quot;Canvas&quot; might have creator &quot;CNVS&quot;.</p> </dd> 
<dt>data [PARAMHASH]</dt> 
<dd><i>Instance method.</i> Get/set the data fork. Any arguments are passed into the <b>new()</b> method of &quot;Convert::BinHex::Fork&quot;.</dd> 
<dt>filename [VALUE]</dt> 
<dd><i>Instance method.</i> Get/set the name of the file.</dd> 
<dt>flags [VALUE]</dt> 
<dd><i>Instance method.</i> Return the flags, as an integer. Use bitmasking to get as the values you need.</dd> 
<dt>header_as_string</dt> 
<dd>Return a stringified version of the header that you might use for logging/debugging purposes. It looks like this:  <pre>    X-HQX-Software: BinHex 4.0 (Convert::BinHex 1.102)
    X-HQX-Filename: Something_new.eps
    X-HQX-Version: 0
    X-HQX-Type: EPSF
    X-HQX-Creator: ART5
    X-HQX-Data-Length: 49731
    X-HQX-Rsrc-Length: 23096
    </pre> <p>As some of you might have guessed, this is RFC-822-style, and may be easily plunked down into the middle of a mail header, or split into lines, etc.</p> </dd> 
<dt>requires [VALUE]</dt> 
<dd><i>Instance method.</i> Get/set the software version required to convert this file, as extracted from the comment that preceded the actual binhex'ed data; e.g.:  <pre>    (This file must be converted with BinHex 4.0)
    </pre> <p>In this case, after parsing in the comment, the code:</p>  <pre>    $HQX-&gt;requires;
    </pre> <p>would get back &quot;4.0&quot;.</p> </dd> 
<dt>resource [PARAMHASH]</dt> 
<dd><i>Instance method.</i> Get/set the resource fork. Any arguments are passed into the <b>new()</b> method of &quot;Convert::BinHex::Fork&quot;.</dd> 
<dt>type [VALUE]</dt> 
<dd><i>Instance method.</i> Get/set the type of the file. This is a four-character string (though I don't know if it's guaranteed to be printable ASCII!) that serves as part of the Macintosh's version of a MIME &quot;content-type&quot;. <p>For example, a GIF89a file might have type &quot;GF89&quot;.</p> </dd> 
<dt>version [VALUE]</dt> 
<dd><i>Instance method.</i> Get/set the version, as an integer.</dd>
</dl> <h3>Decode, high-level</h3>
<dl> 
<dt>read_comment</dt> 
<dd><i>Instance method.</i> Skip past the opening comment in the file, which is of the form:  <pre>   (This file must be converted with BinHex 4.0)
    </pre> <p>As per RFC-1741, <i>this comment must immediately precede the BinHex data,</i> and any text before it will be ignored.</p> <p><i>You don't need to invoke this method yourself;</i> &quot;read_header()&quot; will do it for you. After the call, the version number in the comment is accessible via the &quot;requires()&quot; method.</p> </dd> 
<dt>read_header</dt> 
<dd><i>Instance method.</i> Read in the BinHex file header. You must do this first!</dd> 
<dt>read_data [NBYTES]</dt> 
<dd><i>Instance method.</i> Read information from the data fork. Use it in an array context to slurp all the data into an array of scalars:  <pre>    @data = $HQX-&gt;read_data;
    </pre> <p>Or use it in a scalar context to get the data piecemeal:</p>  <pre>    while (defined($data = $HQX-&gt;read_data)) {
       # do stuff with $data
    }
    </pre> <p>The NBYTES to read defaults to 2048.</p> </dd> 
<dt>read_resource [NBYTES]</dt> 
<dd><i>Instance method.</i> Read in all/some of the resource fork. See &quot;read_data()&quot; for usage.</dd>
</dl> <h3>Encode, high-level</h3>
<dl> 
<dt>encode OUT</dt> 
<dd>Encode the object as a BinHex stream to the given output handle OUT. OUT can be a filehandle, or any blessed object that responds to a &quot;print()&quot; message. <p>The leading comment is output, using the &quot;requires()&quot; attribute.</p> </dd>
</dl> <h2>SUBMODULES</h2> <h3>Convert::BinHex::Bin2Hex</h3>
<p>A BINary-to-HEX converter. This kind of conversion requires a certain amount of state information; it cannot be done by just calling a simple function repeatedly. Use it like this:</p>

<pre>    # Create and use a &quot;translator&quot; object:
    my $B2H = Convert::BinHex-&gt;bin2hex;    # get a converter object
    while (&lt;STDIN&gt;) {
        print STDOUT $B2H-&gt;next($_);          # convert some more input
    }
    print STDOUT $B2H-&gt;done;               # no more input: finish up
    # Re-use the object:
    $B2H-&gt;rewind;                 # ready for more action!
    while (&lt;MOREIN&gt;) { ...
</pre>
<p>On each iteration, &quot;next()&quot; (and &quot;done()&quot;) may return either a decent-sized non-empty string (indicating that more converted data is ready for you) or an empty string (indicating that the converter is waiting to amass more input in its private buffers before handing you more stuff to output.</p>
<p>Note that &quot;done()&quot; <i>always</i> converts and hands you whatever is left.</p>
<p>This may have been a good approach. It may not. Someday, the converter may also allow you give it an object that responds to <b>read()</b>, or a FileHandle, and it will do all the nasty buffer-filling on its own, serving you stuff line by line:</p>

<pre>    # Someday, maybe...
    my $B2H = Convert::BinHex-&gt;bin2hex(\*STDIN);
    while (defined($_ = $B2H-&gt;getline)) {
        print STDOUT $_;
    }
</pre>
<p>Someday, maybe. Feel free to voice your opinions.</p> <h3>Convert::BinHex::Hex2Bin</h3>
<p>A HEX-to-BINary converter. This kind of conversion requires a certain amount of state information; it cannot be done by just calling a simple function repeatedly. Use it like this:</p>

<pre>    # Create and use a &quot;translator&quot; object:
    my $H2B = Convert::BinHex-&gt;hex2bin;    # get a converter object
    while (&lt;STDIN&gt;) {
        print STDOUT $H2B-&gt;next($_);          # convert some more input
    }
    print STDOUT $H2B-&gt;done;               # no more input: finish up
    # Re-use the object:
    $H2B-&gt;rewind;                 # ready for more action!
    while (&lt;MOREIN&gt;) { ...
</pre>
<p>On each iteration, &quot;next()&quot; (and &quot;done()&quot;) may return either a decent-sized non-empty string (indicating that more converted data is ready for you) or an empty string (indicating that the converter is waiting to amass more input in its private buffers before handing you more stuff to output.</p>
<p>Note that &quot;done()&quot; <i>always</i> converts and hands you whatever is left.</p>
<p>Note that this converter does <i>not</i> find the initial &quot;BinHex version&quot; comment. You have to skip that yourself. It only handles data between the opening and closing &quot;:&quot;.</p> <h3>Convert::BinHex::Fork</h3>
<p>A fork in a Macintosh file.</p>

<pre>    # How to get them...
    $data_fork = $HQX-&gt;data;      # get the data fork
    $rsrc_fork = $HQX-&gt;resource;  # get the resource fork
    # Make a new fork:
    $FORK = Convert::BinHex::Fork-&gt;new(Path =&gt; &quot;/tmp/file.data&quot;);
    $FORK = Convert::BinHex::Fork-&gt;new(Data =&gt; $scalar);
    $FORK = Convert::BinHex::Fork-&gt;new(Data =&gt; \@array_of_scalars);
    # Get/set the length of the data fork:
    $len = $FORK-&gt;length;
    $FORK-&gt;length(170);        # this overrides the REAL value: be careful!
    # Get/set the path to the underlying data (if in a disk file):
    $path = $FORK-&gt;path;
    $FORK-&gt;path(&quot;/tmp/file.data&quot;);
    # Get/set the in-core data itself, which may be a scalar or an arrayref:
    $data = $FORK-&gt;data;
    $FORK-&gt;data($scalar);
    $FORK-&gt;data(\@array_of_scalars);
    # Get/set the CRC:
    $crc = $FORK-&gt;crc;
    $FORK-&gt;crc($crc);
</pre> <h2>UNDER THE HOOD</h2> <h3>Design issues</h3>
<dl> 
<dt>BinHex needs a stateful parser</dt> 
<dd>Unlike its cousins <i>base64</i> and <i>uuencode</i>, BinHex format is not amenable to being parsed line-by-line. There appears to be no guarantee that lines contain 4n encoded characters... and even if there is one, the BinHex compression algorithm interferes: even when you can <i>decode</i> one line at a time, you can't necessarily <i>decompress</i> a line at a time. <p>For example: a decoded line ending with the byte &quot;\x90&quot; (the escape or &quot;mark&quot; character) is ambiguous: depending on the next decoded byte, it could mean a literal &quot;\x90&quot; (if the next byte is a &quot;\x00&quot;), or it could mean n-1 more repetitions of the previous character (if the next byte is some nonzero &quot;n&quot;).</p> <p>For this reason, a BinHex parser has to be somewhat stateful: you cannot have code like this:</p>  <pre>    #### NO! #### NO! #### NO! #### NO! #### NO! ####
    while (&lt;STDIN&gt;) {            # read HEX
        print hexbin($_);          # convert and write BIN
    }
    </pre> <p>unless something is happening &quot;behind the scenes&quot; to keep track of what was last done. <i>The dangerous thing, however, is that this</i> <i>approach will </i><b><i>seem</i></b><i> to work, if you only test it on BinHex files</i> <i>which do not use compression and which have 4n HEX characters</i> <i>on each line.</i></p> <p>Since we have to be stateful anyway, we use the parser object to keep our state.</p> </dd> 
<dt>We need to be handle large input files</dt> 
<dd>Solutions that demand reading everything into core don't cut it in my book. The first MPEG file that comes along can louse up your whole day. So, there are no size limitations in this module: the data is read on-demand, and filehandles are always an option.</dd> 
<dt>Boy, is this slow!</dt> 
<dd>A lot of the byte-level manipulation that has to go on, particularly the CRC computing (which involves intensive bit-shifting and masking) slows this module down significantly. What is needed perhaps is an <i>optional</i> extension library where the slow pieces can be done more quickly... a Convert::BinHex::CRC, if you will. Volunteers, anyone? <p>Even considering that, however, it's slower than I'd like. I'm sure many improvements can be made in the HEX-to-BIN end of things. No doubt I'll attempt some as time goes on...</p> </dd>
</dl> <h3>How it works</h3>
<p>Since BinHex is a layered format, consisting of...</p>

<pre>      A Macintosh file [the &quot;BIN&quot;]...
         Encoded as a structured 8-bit bytestream, then...
            Compressed to reduce duplicate bytes, then...
               Encoded as 7-bit ASCII [the &quot;HEX&quot;]
</pre>
<p>...there is a layered parsing algorithm to reverse the process. Basically, it works in a similar fashion to stdio's <b>fread()</b>:</p>

<pre>       0. There is an internal buffer of decompressed (BIN) data,
          initially empty.
       1. Application asks to read() n bytes of data from object
       2. If the buffer is not full enough to accommodate the request:
            2a. The read() method grabs the next available chunk of input
                data (the HEX).
            2b. HEX data is converted and decompressed into as many BIN
                bytes as possible.
            2c. BIN bytes are added to the read() buffer.
            2d. Go back to step 2a. until the buffer is full enough
                or we hit end-of-input.
</pre>
<p>The conversion-and-decompression algorithms need their own internal buffers and state (since the next input chunk may not contain all the data needed for a complete conversion/decompression operation). These are maintained in the object, so parsing two different input streams simultaneously is possible.</p> <h2>WARNINGS</h2>
<p>Only handles &quot;Hqx7&quot; files, as per RFC-1741.</p>
<p>Remember that Macintosh text files use &quot;\r&quot; as end-of-line: this means that if you want a textual file to look normal on a non-Mac system, you probably want to do this to the data:</p>

<pre>    # Get the data, and output it according to normal conventions:
    foreach ($HQX-&gt;read_data) { s/\r/\n/g; print }
</pre> <h2>AUTHOR AND CREDITS</h2>
<p>Maintained by Stephen Nelson &lt;stephenenelson@mac.com&gt;</p>
<p>Written by Eryq, <i>http://www.enteract.com/~eryq</i> / <i>eryq@enteract.com</i></p>
<p>Support for native-Mac conversion, <i>plus</i> invaluable contributions in Alpha Testing, <i>plus</i> a few patches, <i>plus</i> the baseline binhex/debinhex programs, were provided by Paul J. Schinder (NASA/GSFC).</p>
<p>Ken Lunde (Adobe) suggested incorporating the CAP file representation.</p> <h2>LICENSE</h2>
<p>Copyright (c) 1997 by Eryq. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This software comes with <b>NO WARRANTY</b> of any kind. See the COPYING file in the distribution for details.</p>
