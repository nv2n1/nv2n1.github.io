---
title: "MIME::Parser(3)"
name: "mime-parser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-parser/"
description: "MIME::Parser – experimental class for parsing MIME streams"
---

<p>MIME::Parser – experimental class for parsing MIME streams</p> <h2>SYNOPSIS</h2>
<p>Before reading further, you should see MIME::Tools to make sure that you understand where this module fits into the grand scheme of things. Go on, do it now. I'll wait.</p><p>Ready? Ok...</p><h3>Basic usage examples</h3><pre><code>    ### Create a new parser object:
    my $parser = new MIME::Parser;
    ### Tell it where to put things:
    $parser-&gt;output_under("/tmp");
    ### Parse an input filehandle:
    $entity = $parser-&gt;parse(\*STDIN);
    ### Congratulations: you now have a (possibly multipart) MIME entity!
    $entity-&gt;dump_skeleton;          # for debugging</code></pre><h3>Examples of input</h3><pre><code>    ### Parse from filehandles:
    $entity = $parser-&gt;parse(\*STDIN);
    $entity = $parser-&gt;parse(IO::File-&gt;new("some command|");
    ### Parse from any object that supports getline() and read():
    $entity = $parser-&gt;parse($myHandle);
    ### Parse an in-core MIME message:
    $entity = $parser-&gt;parse_data($message);
    ### Parse an MIME message in a file:
    $entity = $parser-&gt;parse_open("/some/file.msg");
    ### Parse an MIME message out of a pipeline:
    $entity = $parser-&gt;parse_open("gunzip - &lt; file.msg.gz |");
    ### Parse already-split input (as "deliver" would give it to you):
    $entity = $parser-&gt;parse_two("msg.head", "msg.body");</code></pre><h3>Examples of output control</h3><pre><code>    ### Keep parsed message bodies in core (default outputs to disk):
    $parser-&gt;output_to_core(1);
    ### Output each message body to a one-per-message directory:
    $parser-&gt;output_under("/tmp");
    ### Output each message body to the same directory:
    $parser-&gt;output_dir("/tmp");
    ### Change how nameless message-component files are named:
    $parser-&gt;output_prefix("msg");
    ### Put temporary files somewhere else
    $parser-&gt;tmp_dir("/var/tmp/mytmpdir");</code></pre><h3>Examples of error recovery</h3><pre><code>    ### Normal mechanism:
    eval { $entity = $parser-&gt;parse(\*STDIN) };
    if ($@) {
        $results  = $parser-&gt;results;
        $decapitated = $parser-&gt;last_head;  ### get last top-level head
    }
    ### Ultra-tolerant mechanism:
    $parser-&gt;ignore_errors(1);
    $entity = eval { $parser-&gt;parse(\*STDIN) };
    $error = ($@ || $parser-&gt;last_error);
    ### Cleanup all files created by the parse:
    eval { $entity = $parser-&gt;parse(\*STDIN) };
    ...
    $parser-&gt;filer-&gt;purge;</code></pre><h3>Examples of parser options</h3><pre><code>    ### Automatically attempt to RFC 2047-decode the MIME headers?
    $parser-&gt;decode_headers(1);             ### default is false
    ### Parse contained "message/rfc822" objects as nested MIME streams?
    $parser-&gt;extract_nested_messages(0);    ### default is true
    ### Look for uuencode in "text" messages, and extract it?
    $parser-&gt;extract_uuencode(1);           ### default is false
    ### Should we forgive normally-fatal errors?
    $parser-&gt;ignore_errors(0);              ### default is true</code></pre><h3>Miscellaneous examples</h3><pre><code>    ### Convert a Mail::Internet object to a MIME::Entity:
    my $data = join('', (@{$mail-&gt;header}, "\n", @{$mail-&gt;body}));
    $entity = $parser-&gt;parse_data(\$data);</code></pre><h2>DESCRIPTION</h2>
<p>You can inherit from this class to create your own subclasses that parse MIME streams into MIME::Entity objects.</p> <h2>PUBLIC INTERFACE</h2> <h3>Construction</h3>
<dl> 
<dt>new ARGS...</dt> 
<dd><i>Class method.</i> Create a new parser object. Once you do this, you can then set up various parameters before doing the actual parsing. For example:  <pre>    my $parser = new MIME::Parser;
    $parser-&gt;output_dir(&quot;/tmp&quot;);
    $parser-&gt;output_prefix(&quot;msg1&quot;);
    my $entity = $parser-&gt;parse(\*STDIN);
    </pre> <p>Any arguments are passed into init(). Don't override this in your subclasses; override <b>init()</b> instead.</p> </dd> 
<dt>init ARGS...</dt> 
<dd><i>Instance method.</i> Initiallize a new MIME::Parser object. This is automatically sent to a new object; you may want to override it. If you override this, be sure to invoke the inherited method.</dd> 
<dt>init_parse</dt> 
<dd><i>Instance method.</i> Invoked automatically whenever one of the top-level <b>parse()</b> methods is called, to reset the parser to a &quot;ready&quot; state.</dd>
</dl> <h3>Altering how messages are parsed</h3>
<dl> 
<dt>decode_headers [YESNO]</dt> 
<dd><i>Instance method.</i> Controls whether the parser will attempt to decode all the MIME headers (as per RFC 2047) the moment it sees them. <b>This is not advisable</b> <b>for two very important reasons:</b></dd>
</dl> <ul> <li><b>It screws up the extraction of information from MIME fields.</b> If you fully decode the headers into bytes, you can inadvertently transform a parseable MIME header like this:  <pre>    Content-type: text/plain; filename=&quot;=?ISO-8859-1?Q?Hi=22Ho?=&quot;
    </pre> <p>into unparseable gobbledygook; in this case:</p>  <pre>    Content-type: text/plain; filename=&quot;Hi&quot;Ho&quot;
    </pre> </li> <li><b>It is information-lossy.</b> An encoded string which contains both Latin-1 and Cyrillic characters will be turned into a binary mishmosh which simply can't be rendered.</li>
</ul> <p><b>History.</b> This method was once the only out-of-the-box way to deal with attachments whose filenames had non-ASCII characters. However, since MIME-tools 5.4xx this is no longer necessary.</p>
<p><b>Parameters.</b> If YESNO is true, decoding is done. However, you will get a warning unless you use one of the special &quot;true&quot; values:</p>

<pre>   &quot;I_NEED_TO_FIX_THIS&quot;
          Just shut up and do it.  Not recommended.
          Provided only for those who need to keep old scripts functioning.
   &quot;I_KNOW_WHAT_I_AM_DOING&quot;
          Just shut up and do it.  Not recommended.
          Provided for those who REALLY know what they are doing.
</pre>
<p>If YESNO is false (the default), no attempt at decoding will be done. With no argument, just returns the current setting. <b>Remember:</b> you can always decode the headers <i>after</i> the parsing has completed (see <b>MIME::Head::decode()</b>), or decode the words on demand (see MIME::Words).</p> <dl> 
<dt>extract_nested_messages OPTION</dt> 
<dd><i>Instance method.</i> Some MIME messages will contain a part of type &quot;message/rfc822&quot; ,&quot;message/partial&quot; or &quot;message/external-body&quot;: literally, the text of an embedded mail/news/whatever message. This option controls whether (and how) we parse that embedded message. <p>If the OPTION is false, we treat such a message just as if it were a &quot;text/plain&quot; document, without attempting to decode its contents.</p> <p>If the OPTION is true (the default), the body of the &quot;message/rfc822&quot; or &quot;message/partial&quot; part is parsed by this parser, creating an entity object. What happens then is determined by the actual OPTION:</p> </dd>
</dl> <dl> 
<dt>NEST or 1</dt> 
<dd>The default setting. The contained message becomes the sole &quot;part&quot; of the &quot;message/rfc822&quot; entity (as if the containing message were a special kind of &quot;multipart&quot; message). You can recover the sub-entity by invoking the <b>parts()</b> method on the &quot;message/rfc822&quot; entity.</dd> 
<dt>REPLACE</dt> 
<dd>The contained message replaces the &quot;message/rfc822&quot; entity, as though the &quot;message/rfc822&quot; &quot;container&quot; never existed. <p><b>Warning:</b> notice that, with this option, all the header information in the &quot;message/rfc822&quot; header is lost. This might seriously bother you if you're dealing with a top-level message, and you've just lost the sender's address and the subject line. &quot;:-/&quot;.</p> </dd>
</dl> <p><i>Thanks to Andreas Koenig for suggesting this method.</i></p> <dl> 
<dt>extract_uuencode [YESNO]</dt> 
<dd><i>Instance method.</i> If set true, then whenever we are confronted with a message whose effective content-type is &quot;text/plain&quot; and whose encoding is 7bit/8bit/binary, we scan the encoded body to see if it contains uuencoded data (generally given away by a &quot;begin XXX&quot; line). <p>If it does, we explode the uuencoded message into a multipart, where the text before the first &quot;begin XXX&quot; becomes the first part, and all &quot;begin...end&quot; sections following become the subsequent parts. The filename (if given) is accessible through the normal means.</p> </dd> 
<dt>ignore_errors [YESNO]</dt> 
<dd><i>Instance method.</i> Controls whether the parser will attempt to ignore normally-fatal errors, treating them as warnings and continuing with the parse. <p>If YESNO is true (the default), many syntax errors are tolerated. If YESNO is false, fatal errors throw exceptions. With no argument, just returns the current setting.</p> </dd> 
<dt>decode_bodies [YESNO]</dt> 
<dd><i>Instance method.</i> Controls whether the parser should decode entity bodies or not. If this is set to a false value (default is true), all entity bodies will be kept as-is in the original content-transfer encoding. <p>To prevent double encoding on the output side MIME::Body-&gt;is_encoded is set, which tells MIME::Body not to encode the data again, if encoded data was requested. This is in particular useful, when it's important that the content <b>must not</b> be modified, e.g. if you want to calculate OpenPGP signatures from it.</p> <p><b>WARNING</b>: the semantics change significantly if you parse MIME messages with this option set, because MIME::Entity resp. MIME::Body *always* see encoded data now, while the default behaviour is working with *decoded* data (and encoding it only if you request it). You need to decode the data yourself, if you want to have it decoded.</p> <p>So use this option only if you exactly know, what you're doing, and that you're sure, that you really need it.</p> </dd>
</dl> <h3>Parsing an input source</h3>
<dl> 
<dt>parse_data DATA</dt> 
<dd><i>Instance method.</i> Parse a MIME message that's already in core. This internally creates an &quot;in memory&quot; filehandle on a Perl scalar value using PerlIO <p>You may supply the DATA in any of a number of ways...</p> </dd>
</dl> <ul> <li><b>A scalar</b> which holds the message. A reference to this scalar will be used internally.</li> <li><b>A ref to a scalar</b> which holds the message. This reference will be used internally.</li> <li><b>DEPRECATED</b> <p><b>A ref to an array of scalars.</b> The array is internally concatenated into a temporary string, and a reference to the new string is used internally.</p> <p>It is much more efficient to pass in a scalar reference, so please consider refactoring your code to use that interface instead. If you absolutely MUST pass an array, you may be better off using IO::ScalarArray in the calling code to generate a filehandle, and passing that filehandle to <b><i>parse()</i></b><i></i></p> </li>
</ul> <p>Returns the parsed MIME::Entity on success.</p> <dl> 
<dt>parse INSTREAM</dt> 
<dd><i>Instance method.</i> Takes a MIME-stream and splits it into its component entities. <p>The INSTREAM can be given as an IO::File, a globref filehandle (like &quot;\*STDIN&quot;), or as <i>any</i> blessed object conforming to the IO:: interface (which minimally implements <b>getline()</b> and <b>read()</b>).</p> <p>Returns the parsed MIME::Entity on success. Throws exception on failure. If the message contained too many parts (as set by <i>max_parts</i>), returns undef.</p> </dd> 
<dt>parse_open EXPR</dt> 
<dd><i>Instance method.</i> Convenience front-end onto parse(). Simply give this method any expression that may be sent as the second argument to <b>open()</b> to open a filehandle for reading. <p>Returns the parsed MIME::Entity on success. Throws exception on failure.</p> </dd> 
<dt>parse_two HEADFILE, BODYFILE</dt> 
<dd><i>Instance method.</i> Convenience front-end onto parse_open(), intended for programs running under mail-handlers like <b>deliver</b>, which splits the incoming mail message into a header file and a body file. Simply give this method the paths to the respective files. <p><b>Warning:</b> it is assumed that, once the files are cat'ed together, there will be a blank line separating the head part and the body part.</p> <p><b>Warning:</b> new implementation slurps files into line array for portability, instead of using 'cat'. May be an issue if your messages are large.</p> <p>Returns the parsed MIME::Entity on success. Throws exception on failure.</p> </dd>
</dl> <h3>Specifying output destination</h3>
<p><b>Warning:</b> in 5.212 and before, this was done by methods of MIME::Parser. However, since many users have requested fine-tuned control over how this is done, the logic has been split off from the parser into its own class, MIME::Parser::Filer Every MIME::Parser maintains an instance of a MIME::Parser::Filer subclass to manage disk output (see MIME::Parser::Filer for details.)</p>
<p>The benefit to this is that the MIME::Parser code won't be confounded with a lot of garbage related to disk output. The drawback is that the way you override the default behavior will change.</p>
<p>For now, all the normal public-interface methods are still provided, but many are only stubs which create or delegate to the underlying MIME::Parser::Filer object.</p>
<dl> 
<dt>filer [FILER]</dt> 
<dd><i>Instance method.</i> Get/set the FILER object used to manage the output of files to disk. This will be some subclass of MIME::Parser::Filer.</dd> 
<dt>output_dir DIRECTORY</dt> 
<dd><i>Instance method.</i> Causes messages to be filed directly into the given DIRECTORY. It does this by setting the underlying <b>filer()</b> to a new instance of MIME::Parser::FileInto, and passing the arguments into that class' <b>new()</b> method. <p><b>Note:</b> Since this method replaces the underlying filer, you must invoke it <i>before</i> doing changing any attributes of the filer, like the output prefix; otherwise those changes will be lost.</p> </dd> 
<dt>output_under BASEDIR, OPTS...</dt> 
<dd><i>Instance method.</i> Causes messages to be filed directly into subdirectories of the given BASEDIR, one subdirectory per message. It does this by setting the underlying <b>filer()</b> to a new instance of MIME::Parser::FileUnder, and passing the arguments into that class' <b>new()</b> method. <p><b>Note:</b> Since this method replaces the underlying filer, you must invoke it <i>before</i> doing changing any attributes of the filer, like the output prefix; otherwise those changes will be lost.</p> </dd> 
<dt>output_path HEAD</dt> 
<dd><i>Instance method, DEPRECATED.</i> Given a MIME head for a file to be extracted, come up with a good output pathname for the extracted file. Identical to the preferred form:  <pre>     $parser-&gt;filer-&gt;output_path(...args...);
    </pre> <p>We just delegate this to the underlying <b>filer()</b> object.</p> </dd> 
<dt>output_prefix [PREFIX]</dt> 
<dd><i>Instance method, DEPRECATED.</i> Get/set the short string that all filenames for extracted body-parts will begin with (assuming that there is no better &quot;recommended filename&quot;). Identical to the preferred form:  <pre>     $parser-&gt;filer-&gt;output_prefix(...args...);
    </pre> <p>We just delegate this to the underlying <b>filer()</b> object.</p> </dd> 
<dt>evil_filename NAME</dt> 
<dd><i>Instance method, DEPRECATED.</i> Identical to the preferred form:  <pre>     $parser-&gt;filer-&gt;evil_filename(...args...);
    </pre> <p>We just delegate this to the underlying <b>filer()</b> object.</p> </dd> 
<dt>max_parts NUM</dt> 
<dd><i>Instance method.</i> Limits the number of MIME parts we will parse. <p>Normally, instances of this class parse a message to the bitter end. Messages with many MIME parts can cause excessive memory consumption. If you invoke this method, parsing will abort with a <b>die()</b> if a message contains more than NUM parts.</p> <p>If NUM is set to -1 (the default), then no maximum limit is enforced.</p> <p>With no argument, returns the current setting as an integer</p> </dd> 
<dt>output_to_core YESNO</dt> 
<dd><i>Instance method.</i> Normally, instances of this class output all their decoded body data to disk files (via MIME::Body::File). However, you can change this behaviour by invoking this method before parsing: <p>If YESNO is false (the default), then all body data goes to disk files.</p> <p>If YESNO is true, then all body data goes to in-core data structures This is a little risky (what if someone emails you an MPEG or a tar file, hmmm?) but people seem to want this bit of noose-shaped rope, so I'm providing it. Note that setting this attribute true <i>does not</i> mean that parser-internal temporary files are avoided! Use <b>tmp_to_core()</b> for that.</p> <p>With no argument, returns the current setting as a boolean.</p> </dd> 
<dt>tmp_recycling</dt> 
<dd><i>Instance method, DEPRECATED.</i> <p>This method is a no-op to preserve the pre-5.421 API.</p> <p>The <b>tmp_recycling()</b> feature was removed in 5.421 because it had never actually worked. Please update your code to stop using it.</p> </dd> 
<dt>tmp_to_core [YESNO]</dt> 
<dd><i>Instance method.</i> Should <b>new_tmpfile()</b> create real temp files, or use fake in-core ones? Normally we allow the creation of temporary disk files, since this allows us to handle huge attachments even when core is limited. <p>If YESNO is true, we implement <b>new_tmpfile()</b> via in-core handles. If YESNO is false (the default), we use real tmpfiles. With no argument, just returns the current setting.</p> </dd> 
<dt>use_inner_files [YESNO]</dt> 
<dd><i>REMOVED</i>. <p><i>Instance method.</i></p> <p>MIME::Parser no longer supports IO::InnerFile, but this method is retained for backwards compatibility. It does nothing.</p> <p>The original reasoning for IO::InnerFile was that inner files were faster than &quot;in-core&quot; temp files. At the time, the &quot;in-core&quot; tempfile support was implemented with IO::Scalar from the IO-Stringy distribution, which used the <b>tie()</b> interface to wrap a scalar with the appropriate IO::Handle operations. The penalty for this was fairly hefty, and IO::InnerFile actually was faster.</p> <p>Nowadays, MIME::Parser uses Perl's built in ability to open a filehandle on an in-memory scalar variable via PerlIO. Benchmarking shows that IO::InnerFile is slightly slower than using in-memory temporary files, and is slightly faster than on-disk temporary files. Both measurements are within a few percent of each other. Since there's no real benefit, and since the IO::InnerFile abuse was fairly hairy and evil (&quot;writes&quot; to it were faked by extending the size of the inner file with the assumption that the only data you'd ever -&gt;<b>print()</b> to it would be the line from the &quot;outer&quot; file, for example) it's been removed.</p> </dd>
</dl> <h3>Specifying classes to be instantiated</h3>
<dl> 
<dt>interface ROLE,[VALUE]</dt> 
<dd><i>Instance method.</i> During parsing, the parser normally creates instances of certain classes, like MIME::Entity. However, you may want to create a parser subclass that uses your own experimental head, entity, etc. classes (for example, your &quot;head&quot; class may provide some additional MIME-field-oriented methods). <p>If so, then this is the method that your subclass should invoke during init. Use it like this:</p>  <pre>    package MyParser;
    @ISA = qw(MIME::Parser);
    ...
    sub init {
        my $self = shift;
        $self-&gt;SUPER::init(@_);        ### do my parent's init
        $self-&gt;interface(ENTITY_CLASS =&gt; 'MIME::MyEntity');
        $self-&gt;interface(HEAD_CLASS   =&gt; 'MIME::MyHead');
        $self;                         ### return
    }
    </pre> <p>With no VALUE, returns the VALUE currently associated with that ROLE.</p> </dd> 
<dt>new_body_for HEAD</dt> 
<dd><i>Instance method.</i> Based on the HEAD of a part we are parsing, return a new body object (any desirable subclass of MIME::Body) for receiving that part's data. <p>If you set the &quot;output_to_core&quot; option to false before parsing (the default), then we call output_path() and create a new MIME::Body::File on that filename.</p> <p>If you set the &quot;output_to_core&quot; option to true before parsing, then you get a MIME::Body::InCore instead.</p> <p>If you want the parser to do something else entirely, you can override this method in a subclass.</p> </dd>
</dl> <h3>Temporary File Creation</h3>
<dl> 
<dt>tmp_dir DIRECTORY</dt> 
<dd><i>Instance method.</i> Causes any temporary files created by this parser to be created in the given DIRECTORY. <p>If called without arguments, returns current value.</p> <p>The default value is undef, which will cause <b>new_tmpfile()</b> to use the system default temporary directory.</p> </dd> 
<dt>new_tmpfile</dt> 
<dd><i>Instance method.</i> Return an IO handle to be used to hold temporary data during a parse. <p>The default uses <b>MIME::Tools::tmpopen()</b> to create a new temporary file, unless <b>tmp_to_core()</b> dictates otherwise, but you can override this. You shouldn't need to.</p> <p>The location for temporary files can be changed on a per-parser basis with <b>tmp_dir()</b>.</p> <p>If you do override this, make certain that the object you return is set for <b>binmode()</b>, and is able to handle the following methods:</p>  <pre>    read(BUF, NBYTES)
    getline()
    getlines()
    print(@ARGS)
    flush()
    seek(0, 0)
    </pre> <p>Fatal exception if the stream could not be established.</p> </dd>
</dl> <h3>Parse results and error recovery</h3>
<dl> 
<dt>last_error</dt> 
<dd><i>Instance method.</i> Return the error (if any) that we ignored in the last parse.</dd> 
<dt>ambiguous_content</dt> 
<dd><i>Instance method.</i> Returns true if the most recently parsed message has one or more entities with ambiguous content. See the documentation of &quot;MIME::Entity&quot;'s &quot;ambiguous_content&quot; method for details. <p>Note that while these two calls to ambuguous_content return the same thing:</p>  <pre>    $entity = $parser-&gt;parse($whatever_stream);
    $parser-&gt;ambuguous_content();
    $entity-&gt;ambuguous_content();
    </pre> <p>the former is faster because it simply returns the results that were detected during the parse, while the latter actually executes the code that checks for ambiguous content again.</p> <p>Messages with ambiguous content should be treated as a security risk. In particular, if MIME::Parser is used in an email security tool, ambiguous messages should not be delivered to end-users.</p> </dd> 
<dt>last_head</dt> 
<dd><i>Instance method.</i> Return the top-level MIME header of the last stream we attempted to parse. This is useful for replying to people who sent us bad MIME messages.  <pre>    ### Parse an input stream:
    eval { $entity = $parser-&gt;parse(\*STDIN) };
    if (!$entity) {    ### parse failed!
        my $decapitated = $parser-&gt;last_head;
        ...
    }
    </pre> </dd> 
<dt>results</dt> 
<dd><i>Instance method.</i> Return an object containing lots of info from the last entity parsed. This will be an instance of class MIME::Parser::Results.</dd>
</dl> <h2>OPTIMIZING YOUR PARSER</h2> <h3>Maximizing speed</h3>
<p>Optimum input mechanisms:</p>

<pre>    parse()                    YES (if you give it a globref or a
                                    subclass of IO::File)
    parse_open()               YES
    parse_data()               NO  (see below)
    parse_two()                NO  (see below)
</pre>
<p>Optimum settings:</p>

<pre>    decode_headers()           *** (no real difference; 0 is slightly faster)
    extract_nested_messages()  0   (may be slightly faster, but in
                                    general you want it set to 1)
    output_to_core()           0   (will be MUCH faster)
    tmp_to_core()              0   (will be MUCH faster)
</pre>
<p><b>Native I/O is much faster than object-oriented I/O.</b> It's much faster to use &lt;$foo&gt; than $foo-&gt;getline. For backwards compatibility, this module must continue to use object-oriented I/O in most places, but if you use <b>parse()</b> with a &quot;real&quot; filehandle (string, globref, or subclass of IO::File) then MIME::Parser is able to perform some crucial optimizations.</p>
<p><b>The parse_two() call is very inefficient.</b> Currently this is just a front-end onto <b>parse_data()</b>. If your OS supports it, you're <i>far</i> better off doing something like:</p>

<pre>    $parser-&gt;parse_open(&quot;/bin/cat msg.head msg.body |&quot;);
</pre> <h3>Minimizing memory</h3>
<p>Optimum input mechanisms:</p>

<pre>    parse()                    YES
    parse_open()               YES
    parse_data()               NO  (in-core I/O will burn core)
    parse_two()                NO  (in-core I/O will burn core)
</pre>
<p>Optimum settings:</p>

<pre>    decode_headers()           *** (no real difference)
    extract_nested_messages()  *** (no real difference)
    output_to_core()           0   (will use MUCH less memory)
                                    tmp_to_core is 1)
    tmp_to_core()              0   (will use MUCH less memory)
</pre> <h3>Maximizing tolerance of bad MIME</h3>
<p>Optimum input mechanisms:</p>

<pre>    parse()                    *** (doesn't matter)
    parse_open()               *** (doesn't matter)
    parse_data()               *** (doesn't matter)
    parse_two()                *** (doesn't matter)
</pre>
<p>Optimum settings:</p>

<pre>    decode_headers()           0   (sidesteps problem of bad hdr encodings)
    extract_nested_messages()  0   (sidesteps problems of bad nested messages,
                                    but often you want it set to 1 anyway).
    output_to_core()           *** (doesn't matter)
    tmp_to_core()              *** (doesn't matter)
</pre> <h3>Avoiding disk-based temporary files</h3>
<p>Optimum input mechanisms:</p>

<pre>    parse()                    YES (if you give it a seekable handle)
    parse_open()               YES (becomes a seekable handle)
    parse_data()               NO  (unless you set tmp_to_core(1))
    parse_two()                NO  (unless you set tmp_to_core(1))
</pre>
<p>Optimum settings:</p>

<pre>    decode_headers()           *** (doesn't matter)
    extract_nested_messages()  *** (doesn't matter)
    output_to_core()           *** (doesn't matter)
    tmp_to_core()              1
</pre>
<p><b>You can veto tmpfiles entirely.</b> You can set <b>tmp_to_core()</b> true: this will always use in-core I/O for the buffering (<b>warning:</b> this will slow down the parsing of messages with large attachments).</p>
<p><b>Final resort.</b> You can always override <b>new_tmpfile()</b> in a subclass.</p> <h2>WARNINGS</h2>
<dl> 
<dt>Multipart messages are always read line-by-line</dt> 
<dd>Multipart document parts are read line-by-line, so that the encapsulation boundaries may easily be detected. However, bad MIME composition agents (for example, naive CGI scripts) might return multipart documents where the parts are, say, unencoded bitmap files... and, consequently, where such &quot;lines&quot; might be veeeeeeeeery long indeed. <p>A better solution for this case would be to set up some form of state machine for input processing. This will be left for future versions.</p> </dd> 
<dt>Multipart parts read into temp files before decoding</dt> 
<dd>In my original implementation, the MIME::Decoder classes had to be aware of encapsulation boundaries in multipart MIME documents. While this decode-while-parsing approach obviated the need for temporary files, it resulted in inflexible and complex decoder implementations. <p>The revised implementation uses a temporary file (a la tmpfile()) during parsing to hold the <i>encoded</i> portion of the current MIME document or part. This file is deleted automatically after the current part is decoded and the data is written to the &quot;body stream&quot; object; you'll never see it, and should never need to worry about it.</p> <p>Some folks have asked for the ability to bypass this temp-file mechanism, I suppose because they assume it would slow down their application. I considered accommodating this wish, but the temp-file approach solves a lot of thorny problems in parsing, and it also protects against hidden bugs in user applications (what if you've directed the encoded part into a scalar, and someone unexpectedly sends you a 6 MB tar file?). Finally, I'm just not convinced that the temp-file use adds significant overhead.</p> </dd> 
<dt>Fuzzing of CRLF and newline on input</dt> 
<dd>RFC 2045 dictates that MIME streams have lines terminated by CRLF (&quot;\r\n&quot;). However, it is extremely likely that folks will want to parse MIME streams where each line ends in the local newline character &quot;\n&quot; instead. <p>An attempt has been made to allow the parser to handle both CRLF and newline-terminated input.</p> </dd> 
<dt>Fuzzing of CRLF and newline on output</dt> 
<dd>The &quot;7bit&quot; and &quot;8bit&quot; decoders will decode both a &quot;\n&quot; and a &quot;\r\n&quot; end-of-line sequence into a &quot;\n&quot;. <p>The &quot;binary&quot; decoder (default if no encoding specified) still outputs stuff verbatim... so a MIME message with CRLFs and no explicit encoding will be output as a text file that, on many systems, will have an annoying ^M at the end of each line... <i>but this is as it should be</i>.</p> </dd> 
<dt>Inability to handle multipart boundaries that contain newlines</dt> 
<dd>First, let's get something straight: <i>this is an evil, EVIL practice,</i> and is incompatible with RFC 2046... hence, it's not valid MIME. <p>If your mailer creates multipart boundary strings that contain newlines <i>when they appear in the message body,</i> give it two weeks notice and find another one. If your mail robot receives MIME mail like this, regard it as syntactically incorrect MIME, which it is.</p> <p>Why do I say that? Well, in RFC 2046, the syntax of a boundary is given quite clearly:</p>  <pre>      boundary := 0*69&lt;bchars&gt; bcharsnospace
      bchars := bcharsnospace / &quot; &quot;
      bcharsnospace :=    DIGIT / ALPHA / &quot;'&quot; / &quot;(&quot; / &quot;)&quot; / &quot;+&quot; /&quot;_&quot;
                   / &quot;,&quot; / &quot;-&quot; / &quot;.&quot; / &quot;/&quot; / &quot;:&quot; / &quot;=&quot; / &quot;?&quot;
    </pre> <p>All of which means that a valid boundary string <i>cannot</i> have newlines in it, and any newlines in such a string in the message header are expected to be solely the result of <i>folding</i> the string (i.e., inserting to-be-removed newlines for readability and line-shortening <i>only</i>).</p> <p>Yet, there is at least one brain-damaged user agent out there that composes mail like this:</p>  <pre>      MIME-Version: 1.0
      Content-type: multipart/mixed; boundary=&quot;----ABC-
       123----&quot;
      Subject: Hi... I'm a dork!
      This is a multipart MIME message (yeah, right...)
      ----ABC-
       123----
      Hi there!
    </pre> <p>We have <i>got</i> to discourage practices like this (and the recent file upload idiocy where binary files that are part of a multipart MIME message aren't base64-encoded) if we want MIME to stay relatively simple, and MIME parsers to be relatively robust.</p> <p><i>Thanks to Andreas Koenig for bringing a baaaaaaaaad user agent to</i> <i>my attention.</i></p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>MIME::Tools, MIME::Head, MIME::Body, MIME::Entity, MIME::Decoder</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (dianne@skoll.ca)</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
