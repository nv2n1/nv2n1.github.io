---
title: "MIME::Decoder(3)"
name: "mime-decoder"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-decoder/"
description: "MIME::Decoder – an object for decoding the body part of a MIME stream"
---

<p>MIME::Decoder – an object for decoding the body part of a MIME stream</p> <h2>SYNOPSIS</h2>
<p>Before reading further, you should see MIME::Tools to make sure that you understand where this module fits into the grand scheme of things. Go on, do it now. I'll wait.</p><p>Ready? Ok...</p><h3>Decoding a data stream</h3><p>Here's a simple filter program to read quoted-printable data from STDIN (until EOF) and write the decoded data to STDOUT:</p><pre><code>    use MIME::Decoder;
    $decoder = new MIME::Decoder 'quoted-printable' or die "unsupported";
    $decoder-&gt;decode(\*STDIN, \*STDOUT);</code></pre><h3>Encoding a data stream</h3><p>Here's a simple filter program to read binary data from STDIN (until EOF) and write base64-encoded data to STDOUT:</p><pre><code>    use MIME::Decoder;
    $decoder = new MIME::Decoder 'base64' or die "unsupported";
    $decoder-&gt;encode(\*STDIN, \*STDOUT);</code></pre><h3>Non-standard encodings</h3><p>You can write and install your own decoders so that MIME::Decoder will know about them:</p><pre><code>    use MyBase64Decoder;
    install MyBase64Decoder 'base64';</code></pre><p>You can also test if a given encoding is supported:</p><pre><code>    if (supported MIME::Decoder 'x-uuencode') {
        ### we can uuencode!
    }</code></pre><h2>DESCRIPTION</h2>
<p>This abstract class, and its private concrete subclasses (see below) provide an OO front end to the actions of...</p>
<ul> <li>Decoding a MIME-encoded stream</li> <li>Encoding a raw data stream into a MIME-encoded stream.</li>
</ul>
<p>The constructor for MIME::Decoder takes the name of an encoding (&quot;base64&quot;, &quot;7bit&quot;, etc.), and returns an instance of a <i>subclass</i> of MIME::Decoder whose decode() method will perform the appropriate decoding action, and whose encode() method will perform the appropriate encoding action.</p> <h2>PUBLIC INTERFACE</h2> <h3>Standard interface</h3>
<p>If all you are doing is <i>using</i> this class, here's all you'll need...</p>
<dl> 
<dt>new ENCODING</dt> 
<dd><i>Class method, constructor.</i> Create and return a new decoder object which can handle the given ENCODING.  <pre>    my $decoder = new MIME::Decoder &quot;7bit&quot;;
    </pre> <p>Returns the undefined value if no known decoders are appropriate.</p> </dd> 
<dt>best ENCODING</dt> 
<dd><i>Class method, constructor.</i> Exactly like <b>new()</b>, except that this defaults any unsupported encoding to &quot;binary&quot;, after raising a suitable warning (it's a fatal error if there's no binary decoder).  <pre>    my $decoder = best MIME::Decoder &quot;x-gzip64&quot;;
    </pre> <p>Will either return a decoder, or a raise a fatal exception.</p> </dd> 
<dt>decode INSTREAM,OUTSTREAM</dt> 
<dd><i>Instance method.</i> Decode the document waiting in the input handle INSTREAM, writing the decoded information to the output handle OUTSTREAM. <p>Read the section in this document on I/O handles for more information about the arguments. Note that you can still supply old-style unblessed filehandles for INSTREAM and OUTSTREAM.</p> <p>Returns true on success, throws exception on failure.</p> </dd> 
<dt>encode INSTREAM,OUTSTREAM</dt> 
<dd><i>Instance method.</i> Encode the document waiting in the input filehandle INSTREAM, writing the encoded information to the output stream OUTSTREAM. <p>Read the section in this document on I/O handles for more information about the arguments. Note that you can still supply old-style unblessed filehandles for INSTREAM and OUTSTREAM.</p> <p>Returns true on success, throws exception on failure.</p> </dd> 
<dt>encoding</dt> 
<dd><i>Instance method.</i> Return the encoding that this object was created to handle, coerced to all lowercase (e.g., &quot;base64&quot;).</dd> 
<dt>head [HEAD]</dt> 
<dd><i>Instance method.</i> Completely optional: some decoders need to know a little about the file they are encoding/decoding; e.g., x-uu likes to have the filename. The HEAD is any object which responds to messages like:  <pre>    $head-&gt;mime_attr('content-disposition.filename');
    </pre> </dd> 
<dt>supported [ENCODING]</dt> 
<dd><i>Class method.</i> With one arg (an ENCODING name), returns truth if that encoding is currently handled, and falsity otherwise. The ENCODING will be automatically coerced to lowercase:  <pre>    if (supported MIME::Decoder '7BIT') {
        ### yes, we can handle it...
    }
    else {
        ### drop back six and punt...
    }
    </pre> <p>With no args, returns a reference to a hash of all available decoders, where the key is the encoding name (all lowercase, like '7bit'), and the value is true (it happens to be the name of the class that handles the decoding, but you probably shouldn't rely on that). You may safely modify this hash; it will <i>not</i> change the way the module performs its lookups. Only &quot;install&quot; can do that.</p> <p><i>Thanks to Achim Bohnet for suggesting this method.</i></p> </dd>
</dl> <h3>Subclass interface</h3>
<p>If you are writing (or installing) a new decoder subclass, there are some other methods you'll need to know about:</p>
<dl> 
<dt>decode_it INSTREAM,OUTSTREAM</dt> 
<dd><i>Abstract instance method.</i> The back-end of the <b>decode</b> method. It takes an input handle opened for reading (INSTREAM), and an output handle opened for writing (OUTSTREAM). <p>If you are writing your own decoder subclass, you must override this method in your class. Your method should read from the input handle via getline() or read(), decode this input, and print the decoded data to the output handle via print(). You may do this however you see fit, so long as the end result is the same.</p> <p>Note that unblessed references and globrefs are automatically turned into I/O handles for you by decode(), so you don't need to worry about it.</p> <p>Your method must return either &quot;undef&quot; (to indicate failure), or 1 (to indicate success). It may also throw an exception to indicate failure.</p> </dd> 
<dt>encode_it INSTREAM,OUTSTREAM</dt> 
<dd><i>Abstract instance method.</i> The back-end of the <b>encode</b> method. It takes an input handle opened for reading (INSTREAM), and an output handle opened for writing (OUTSTREAM). <p>If you are writing your own decoder subclass, you must override this method in your class. Your method should read from the input handle via getline() or read(), encode this input, and print the encoded data to the output handle via print(). You may do this however you see fit, so long as the end result is the same.</p> <p>Note that unblessed references and globrefs are automatically turned into I/O handles for you by encode(), so you don't need to worry about it.</p> <p>Your method must return either &quot;undef&quot; (to indicate failure), or 1 (to indicate success). It may also throw an exception to indicate failure.</p> </dd> 
<dt>filter IN, OUT, COMMAND...</dt> 
<dd><i>Class method, utility.</i> If your decoder involves an external program, you can invoke them easily through this method. The command must be a &quot;filter&quot;: a command that reads input from its STDIN (which will come from the IN argument) and writes output to its STDOUT (which will go to the OUT argument). <p>For example, here's a decoder that un-gzips its data:</p>  <pre>    sub decode_it {
        my ($self, $in, $out) = @_;
        $self-&gt;filter($in, $out, &quot;gzip -d -&quot;);
    }
    </pre> <p>The usage is similar to IPC::Open2::open2 (which it uses internally), so you can specify COMMAND as a single argument or as an array.</p> </dd> 
<dt>init ARGS...</dt> 
<dd><i>Instance method.</i> Do any necessary initialization of the new instance, taking whatever arguments were given to new(). Should return the self object on success, undef on failure.</dd> 
<dt>install ENCODINGS...</dt> 
<dd><i>Class method</i>. Install this class so that each encoding in ENCODINGS is handled by it:  <pre>    install MyBase64Decoder 'base64', 'x-base64super';
    </pre> <p>You should not override this method.</p> </dd> 
<dt>uninstall ENCODINGS...</dt> 
<dd><i>Class method</i>. Uninstall support for encodings. This is a way to turn off the decoding of &quot;experimental&quot; encodings. For safety, always use MIME::Decoder directly:  <pre>    uninstall MIME::Decoder 'x-uu', 'x-uuencode';
    </pre> <p>You should not override this method.</p> </dd>
</dl> <h2>DECODER SUBCLASSES</h2>
<p>You don't need to &quot;use&quot; any other Perl modules; the following &quot;standard&quot; subclasses are included as part of MIME::Decoder:</p>

<pre>     Class:                         Handles encodings:
     ------------------------------------------------------------
     MIME::Decoder::Binary          binary
     MIME::Decoder::NBit            7bit, 8bit
     MIME::Decoder::Base64          base64
     MIME::Decoder::QuotedPrint     quoted-printable
</pre>
<p>The following &quot;non-standard&quot; subclasses are also included:</p>

<pre>     Class:                         Handles encodings:
     ------------------------------------------------------------
     MIME::Decoder::UU              x-uu, x-uuencode
     MIME::Decoder::Gzip64          x-gzip64            ** requires gzip!
</pre> <h2>NOTES</h2> <h3>Input/Output handles</h3>
<p>As of MIME-tools 2.0, this class has to play nice with the new MIME::Body class... which means that input and output routines cannot just assume that they are dealing with filehandles.</p>
<p>Therefore, all that MIME::Decoder and its subclasses require (and, thus, all that they can assume) is that INSTREAMs and OUTSTREAMs are objects which respond to a subset of the messages defined in the IO::Handle interface; minimally:</p>

<pre>      print
      getline
      read(BUF,NBYTES)
</pre>
<p><i>Thanks to Achim Bohnet for suggesting this more-generic I/O model.</i></p> <h3>Writing a decoder</h3>
<p>If you're experimenting with your own encodings, you'll probably want to write a decoder. Here are the basics:</p>
<dl> 
<dt>1.</dt> 
<dd>Create a module, like &quot;MyDecoder::&quot;, for your decoder. Declare it to be a subclass of MIME::Decoder.</dd> 
<dt>2.</dt> 
<dd>Create the following instance methods in your class, as described above:  <pre>    decode_it
    encode_it
    init
    </pre> </dd> 
<dt>3.</dt> 
<dd>In your application program, activate your decoder for one or more encodings like this:  <pre>    require MyDecoder;
    install MyDecoder &quot;7bit&quot;;   ### use MyDecoder to decode &quot;7bit&quot;
    install MyDecoder &quot;x-foo&quot;;  ### also use MyDecoder to decode &quot;x-foo&quot;
    </pre> </dd>
</dl>
<p>To illustrate, here's a custom decoder class for the &quot;quoted-printable&quot; encoding:</p>

<pre>    package MyQPDecoder;
    @ISA = qw(MIME::Decoder);
    use MIME::Decoder;
    use MIME::QuotedPrint;
    ### decode_it - the private decoding method
    sub decode_it {
        my ($self, $in, $out) = @_;
        local $_;
        while (defined($_ = $in-&gt;getline)) {
            my $decoded = decode_qp($_);
            $out-&gt;print($decoded);
        }
        1;
    }
    ### encode_it - the private encoding method
    sub encode_it {
        my ($self, $in, $out) = @_;
        my ($buf, $nread) = ('', 0);
        while ($in-&gt;read($buf, 60)) {
            my $encoded = encode_qp($buf);
            $out-&gt;print($encoded);
        }
        1;
    }
</pre>
<p>That's it. The task was pretty simple because the &quot;quoted-printable&quot; encoding can easily be converted line-by-line... as can even &quot;7bit&quot; and &quot;8bit&quot; (since all these encodings guarantee short lines, with a max of 1000 characters). The good news is: it is very likely that it will be similarly-easy to write a MIME::Decoder for any future standard encodings.</p>
<p>The &quot;binary&quot; decoder, however, really required block reads and writes: see &quot;MIME::Decoder::Binary&quot; for details.</p> <h2>SEE ALSO</h2>
<p>MIME::Tools, other MIME::Decoder subclasses.</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>1;</p>
