---
title: "MIME::Tools(3)"
name: "mime-tools"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-tools/"
description: "MIME-tools – modules for parsing (and creating!) MIME entities"
---

<p>MIME-tools – modules for parsing (and creating!) MIME entities</p> <h2>SYNOPSIS</h2>
<p>Here's some pretty basic code for parsing a MIME message, and outputting its decoded components to a given directory:</p><pre><code>    use MIME::Parser;
    ### Create parser, and set some parsing options:
    my $parser = new MIME::Parser;
    $parser-&gt;output_under("$ENV{HOME}/mimemail");
    ### Parse input:
    $entity = $parser-&gt;parse(\*STDIN) or die "parse failed\n";
    ### Take a look at the top-level entity (and any parts it has):
    $entity-&gt;dump_skeleton;</code></pre><p>Here's some code which composes and sends a MIME message containing three parts: a text file, an attached GIF, and some more text:</p><pre><code>    use MIME::Entity;
    ### Create the top-level, and set up the mail headers:
    $top = MIME::Entity-&gt;build(Type    =&gt;"multipart/mixed",
                               From    =&gt; "me\@myhost.com",
                               To      =&gt; "you\@yourhost.com",
                               Subject =&gt; "Hello, nurse!");
    ### Part #1: a simple text document:
    $top-&gt;attach(Path=&gt;"./testin/short.txt");
    ### Part #2: a GIF file:
    $top-&gt;attach(Path        =&gt; "./docs/mime-sm.gif",
                 Type        =&gt; "image/gif",
                 Encoding    =&gt; "base64");
    ### Part #3: some literal text:
    $top-&gt;attach(Data=&gt;$message);
    ### Send it:
    open MAIL, "| /usr/lib/sendmail -t -oi -oem" or die "open: $!";
    $top-&gt;print(\*MAIL);
    close MAIL;</code></pre><p>For more examples, look at the scripts in the examples directory of the MIME-tools distribution.</p><h2>DESCRIPTION</h2>
<p>MIME-tools is a collection of Perl5 MIME:: modules for parsing, decoding, <i>and generating</i> single- or multipart (even nested multipart) MIME messages. (Yes, kids, that means you can send messages with attached GIF files).</p> <h2>REQUIREMENTS</h2>
<p>You will need the following installed on your system:</p>

<pre>        File::Path
        File::Spec
        IPC::Open2              (optional)
        MIME::Base64
        MIME::QuotedPrint
        Net::SMTP
        Mail::Internet, ...     from the MailTools distribution.
</pre>
<p>See the Makefile.PL in your distribution for the most-comprehensive list of prerequisite modules and their version numbers.</p> <h2>A QUICK TOUR</h2> <h3>Overview of the classes</h3>
<p>Here are the classes you'll generally be dealing with directly:</p>

<pre>    (START HERE)            results() .-----------------.
          \                 .--------&gt;| MIME::          |
           .-----------.   /          | Parser::Results |
           | MIME::    |--'           `-----------------'
           | Parser    |--.           .-----------------.
           `-----------'   \ filer()  | MIME::          |
              | parse()     `--------&gt;| Parser::Filer   |
              | gives you             `-----------------'
              | a...                                  | output_path()
              |                                       | determines
              |                                       | path() of...
              |    head()       .--------.            |
              |    returns...   | MIME:: | get()      |
              V       .--------&gt;| Head   | etc...     |
           .--------./          `--------'            |
     .---&gt; | MIME:: |                                 |
     `-----| Entity |           .--------.            |
   parts() `--------'\          | MIME:: |           /
   returns            `--------&gt;| Body   |&lt;---------'
   sub-entities    bodyhandle() `--------'
   (if any)        returns...       | open()
                                    | returns...
                                    |
                                    V
                                .--------. read()
                                | IO::   | getline()
                                | Handle | print()
                                `--------' etc...
</pre>
<p>To illustrate, parsing works this way:</p>
<ul> <li><b>The &quot;parser&quot; parses the MIME stream.</b> A parser is an instance of &quot;MIME::Parser&quot;. You hand it an input stream (like a filehandle) to parse a message from: if the parse is successful, the result is an &quot;entity&quot;.</li> <li><b>A parsed message is represented by an &quot;entity&quot;.</b> An entity is an instance of &quot;MIME::Entity&quot; (a subclass of &quot;Mail::Internet&quot;). If the message had &quot;parts&quot; (e.g., attachments), then those parts are &quot;entities&quot; as well, contained inside the top-level entity. Each entity has a &quot;head&quot; and a &quot;body&quot;.</li> <li><b>The entity's &quot;head&quot; contains information about the message.</b> A &quot;head&quot; is an instance of &quot;MIME::Head&quot; (a subclass of &quot;Mail::Header&quot;). It contains information from the message header: content type, sender, subject line, etc.</li> <li><b>The entity's &quot;body&quot; knows where the message data is.</b> You can ask to &quot;open&quot; this data source for <i>reading</i> or <i>writing</i>, and you will get back an &quot;I/O handle&quot;.</li> <li><b>You can open() a &quot;body&quot; and get an &quot;I/O handle&quot; to read/write message data.</b> This handle is an object that is basically like an IO::Handle... it can be any class, so long as it supports a small, standard set of methods for reading from or writing to the underlying data source.</li>
</ul>
<p>A typical multipart message containing two parts -- a textual greeting and an &quot;attached&quot; GIF file -- would be a tree of MIME::Entity objects, each of which would have its own MIME::Head. Like this:</p>

<pre>    .--------.
    | MIME:: | Content-type: multipart/mixed
    | Entity | Subject: Happy Samhaine!
    `--------'
         |
         `----.
        parts |
              |   .--------.
              |---| MIME:: | Content-type: text/plain; charset=us-ascii
              |   | Entity | Content-transfer-encoding: 7bit
              |   `--------'
              |   .--------.
              |---| MIME:: | Content-type: image/gif
                  | Entity | Content-transfer-encoding: base64
                  `--------' Content-disposition: inline;
                               filename=&quot;hs.gif&quot;
</pre> <h3>Parsing messages</h3>
<p>You usually start by creating an instance of <b>MIME::Parser</b> and setting up certain parsing parameters: what directory to save extracted files to, how to name the files, etc.</p>
<p>You then give that instance a readable filehandle on which waits a MIME message. If all goes well, you will get back a <b>MIME::Entity</b> object (a subclass of <b>Mail::Internet</b>), which consists of...</p>
<ul> <li>A <b>MIME::Head</b> (a subclass of <b>Mail::Header</b>) which holds the MIME header data.</li> <li>A <b>MIME::Body</b>, which is a object that knows where the body data is. You ask this object to &quot;open&quot; itself for reading, and it will hand you back an &quot;I/O handle&quot; for reading the data: this could be of any class, so long as it conforms to a subset of the <b>IO::Handle</b> interface.</li>
</ul>
<p>If the original message was a multipart document, the MIME::Entity object will have a non-empty list of &quot;parts&quot;, each of which is in turn a MIME::Entity (which might also be a multipart entity, etc, etc...).</p>
<p>Internally, the parser (in MIME::Parser) asks for instances of <b>MIME::Decoder</b> whenever it needs to decode an encoded file. MIME::Decoder has a mapping from supported encodings (e.g., 'base64') to classes whose instances can decode them. You can add to this mapping to try out new/experiment encodings. You can also use MIME::Decoder by itself.</p> <h3>Composing messages</h3>
<p>All message composition is done via the <b>MIME::Entity</b> class. For single-part messages, you can use the <b>MIME::Entity/build</b> constructor to create MIME entities very easily.</p>
<p>For multipart messages, you can start by creating a top-level &quot;multipart&quot; entity with <b>MIME::Entity::build()</b>, and then use the similar <b>MIME::Entity::attach()</b> method to attach parts to that message. <i>Please note:</i> what most people think of as &quot;a text message with an attached GIF file&quot; is <i>really</i> a multipart message with 2 parts: the first being the text message, and the second being the GIF file.</p>
<p>When building MIME a entity, you'll have to provide two very important pieces of information: the <i>content type</i> and the <i>content transfer encoding</i>. The type is usually easy, as it is directly determined by the file format; e.g., an HTML file is &quot;text/html&quot;. The encoding, however, is trickier... for example, some HTML files are &quot;7bit&quot;-compliant, but others might have very long lines and would need to be sent &quot;quoted-printable&quot; for reliability.</p>
<p>See the section on encoding/decoding for more details, as well as &quot;A MIME PRIMER&quot; below.</p> <h3>Sending email</h3>
<p>Since MIME::Entity inherits directly from Mail::Internet, you can use the normal Mail::Internet mechanisms to send email. For example,</p>

<pre>    $entity-&gt;smtpsend;
</pre> <h3>Encoding/decoding support</h3>
<p>The <b>MIME::Decoder</b> class can be used to <i>encode</i> as well; this is done when printing MIME entities. All the standard encodings are supported (see &quot;A MIME PRIMER&quot; below for details):</p>

<pre>    Encoding:        | Normally used when message contents are:
    -------------------------------------------------------------------
    7bit             | 7-bit data with under 1000 chars/line, or multipart.
    8bit             | 8-bit data with under 1000 chars/line.
    binary           | 8-bit data with some long lines (or no line breaks).
    quoted-printable | Text files with some 8-bit chars (e.g., Latin-1 text).
    base64           | Binary files.
</pre>
<p>Which encoding you choose for a given document depends largely on (1) what you know about the document's contents (text vs binary), and (2) whether you need the resulting message to have a reliable encoding for 7-bit Internet email transport.</p>
<p>In general, only &quot;quoted-printable&quot; and &quot;base64&quot; guarantee reliable transport of all data; the other three &quot;no-encoding&quot; encodings simply pass the data through, and are only reliable if that data is 7bit ASCII with under 1000 characters per line, and has no conflicts with the multipart boundaries.</p>
<p>I've considered making it so that the content-type and encoding can be automatically inferred from the file's path, but that seems to be asking for trouble... or at least, for Mail::Cap...</p> <h3>Message-logging</h3>
<p>MIME-tools is a large and complex toolkit which tries to deal with a wide variety of external input. It's sometimes helpful to see what's really going on behind the scenes. There are several kinds of messages logged by the toolkit itself:</p>
<dl> 
<dt>Debug messages</dt> 
<dd>These are printed directly to the STDERR, with a prefix of &quot;MIME-tools: debug&quot;. <p>Debug message are only logged if you have turned &quot;debugging&quot; on in the MIME::Tools configuration.</p> </dd> 
<dt>Warning messages</dt> 
<dd>These are logged by the standard Perl <b>warn()</b> mechanism to indicate an unusual situation. They all have a prefix of &quot;MIME-tools: warning&quot;. <p>Warning messages are only logged if $^W is set true and MIME::Tools is not configured to be &quot;quiet&quot;.</p> </dd> 
<dt>Error messages</dt> 
<dd>These are logged by the standard Perl <b>warn()</b> mechanism to indicate that something actually failed. They all have a prefix of &quot;MIME-tools: error&quot;. <p>Error messages are only logged if $^W is set true and MIME::Tools is not configured to be &quot;quiet&quot;.</p> </dd> 
<dt>Usage messages</dt> 
<dd>Unlike &quot;typical&quot; warnings above, which warn about problems processing data, usage-warnings are for alerting developers of deprecated methods and suspicious invocations. <p>Usage messages are currently only logged if $^W is set true and MIME::Tools is not configured to be &quot;quiet&quot;.</p> </dd>
</dl>
<p>When a MIME::Parser (or one of its internal helper classes) wants to report a message, it generally does so by recording the message to the <b>MIME::Parser::Results</b> object immediately before invoking the appropriate function above. That means each parsing run has its own trace-log which can be examined for problems.</p> <h3>Configuring the toolkit</h3>
<p>If you want to tweak the way this toolkit works (for example, to turn on debugging), use the routines in the <b>MIME::Tools</b> module.</p>
<dl> 
<dt>debugging</dt> 
<dd>Turn debugging on or off. Default is false (off).  <pre>     MIME::Tools-&gt;debugging(1);
    </pre> </dd> 
<dt>quiet</dt> 
<dd>Turn the reporting of warning/error messages on or off. Default is true, meaning that these message are silenced.  <pre>     MIME::Tools-&gt;quiet(1);
    </pre> </dd> 
<dt>version</dt> 
<dd>Return the toolkit version.  <pre>     print MIME::Tools-&gt;version, &quot;\n&quot;;
    </pre> </dd>
</dl> <h2>THINGS YOU SHOULD DO</h2> <h3>Take a look at the examples</h3>
<p>The MIME-Tools distribution comes with an &quot;examples&quot; directory. The scripts in there are basically just tossed-together, but they'll give you some ideas of how to use the parser.</p> <h3>Run with warnings enabled</h3>
<p><i>Always</i> run your Perl script with &quot;-w&quot;. If you see a warning about a deprecated method, change your code ASAP. This will ease upgrades tremendously.</p> <h3>Avoid non-standard encodings</h3>
<p>Don't try to MIME-encode using the non-standard MIME encodings. It's just not a good practice if you want people to be able to read your messages.</p> <h3>Plan for thrown exceptions</h3>
<p>For example, if your mail-handling code absolutely must not die, then perform mail parsing like this:</p>

<pre>    $entity = eval { $parser-&gt;parse(\*INPUT) };
</pre>
<p>Parsing is a complex process, and some components may throw exceptions if seriously-bad things happen. Since &quot;seriously-bad&quot; is in the eye of the beholder, you're better off <i>catching</i> possible exceptions instead of asking me to propagate &quot;undef&quot; up the stack. Use of exceptions in reusable modules is one of those religious issues we're never all going to agree upon; thankfully, that's what &quot;eval{}&quot; is good for.</p> <h3>Check the parser results for warnings/errors</h3>
<p>As of 5.3xx, the parser tries extremely hard to give you a MIME::Entity. If there were any problems, it logs warnings/errors to the underlying &quot;results&quot; object (see MIME::Parser::Results). Look at that object after each parse. Print out the warnings and errors, <i>especially</i> if messages don't parse the way you thought they would.</p> <h3>Don't plan on printing exactly what you parsed!</h3>
<p><i>Parsing is a (slightly) lossy operation.</i> Because of things like ambiguities in base64-encoding, the following is <i>not</i> going to spit out its input unchanged in all cases:</p>

<pre>    $entity = $parser-&gt;parse(\*STDIN);
    $entity-&gt;print(\*STDOUT);
</pre>
<p>If you're using MIME::Tools to process email, remember to save the data you parse if you want to send it on unchanged. This is vital for things like PGP-signed email.</p> <h3>Understand how international characters are represented</h3>
<p>The MIME standard allows for text strings in headers to contain characters from any character set, by using special sequences which look like this:</p>

<pre>    =?ISO-8859-1?Q?Keld_J=F8rn_Simonsen?=
</pre>
<p>To be consistent with the existing Mail::Field classes, MIME::Tools does <i>not</i> automatically unencode these strings, since doing so would lose the character-set information and interfere with the parsing of fields (see &quot;decode_headers&quot; in MIME::Parser for a full explanation). That means you should be prepared to deal with these encoded strings.</p>
<p>The most common question then is, <b>how do I decode these encoded strings?</b> The answer depends on what you want to decode them <i>to</i>: ASCII, Latin1, UTF-8, etc. Be aware that your &quot;target&quot; representation may not support all possible character sets you might encounter; for example, Latin1 (ISO-8859-1) has no way of representing Big5 (Chinese) characters. A common practice is to represent &quot;untranslateable&quot; characters as &quot;?&quot;s, or to ignore them completely.</p>
<p>To unencode the strings into some of the more-popular Western byte representations (e.g., Latin1, Latin2, etc.), you can use the decoders in MIME::WordDecoder (see MIME::WordDecoder). The simplest way is by using unmime(), a function wrapped around your &quot;default&quot; decoder, as follows:</p>

<pre>    use MIME::WordDecoder;
    ...
    $subject = unmime $entity-&gt;head-&gt;get('subject');
</pre>
<p>One place this <i>is</i> done automatically is in extracting the recommended filename for a part while parsing. That's why you should start by setting up the best &quot;default&quot; decoder if the default target of Latin1 isn't to your liking.</p> <h2>THINGS I DO THAT YOU SHOULD KNOW ABOUT</h2> <h3>Fuzzing of CRLF and newline on input</h3>
<p>RFC 2045 dictates that MIME streams have lines terminated by CRLF (&quot;\r\n&quot;). However, it is extremely likely that folks will want to parse MIME streams where each line ends in the local newline character &quot;\n&quot; instead.</p>
<p>An attempt has been made to allow the parser to handle both CRLF and newline-terminated input.</p> <h3>Fuzzing of CRLF and newline when decoding</h3>
<p>The &quot;7bit&quot; and &quot;8bit&quot; decoders will decode both a &quot;\n&quot; and a &quot;\r\n&quot; end-of-line sequence into a &quot;\n&quot;.</p>
<p>The &quot;binary&quot; decoder (default if no encoding specified) still outputs stuff verbatim... so a MIME message with CRLFs and no explicit encoding will be output as a text file that, on many systems, will have an annoying ^M at the end of each line... <i>but this is as it should be</i>.</p> <h3>Fuzzing of CRLF and newline when encoding/composing</h3>
<p>TODO FIXME All encoders currently output the end-of-line sequence as a &quot;\n&quot;, with the assumption that the local mail agent will perform the conversion from newline to CRLF when sending the mail. However, there probably should be an option to output CRLF as per RFC 2045</p> <h3>Inability to handle multipart boundaries with embedded newlines</h3>
<p>Let's get something straight: this is an evil, EVIL practice. If your mailer creates multipart boundary strings that contain newlines, give it two weeks notice and find another one. If your mail robot receives MIME mail like this, regard it as syntactically incorrect, which it is.</p> <h3>Ignoring non-header headers</h3>
<p>People like to hand the parser raw messages straight from POP3 or from a mailbox. There is often predictable non-header information in front of the real headers; e.g., the initial &quot;From&quot; line in the following message:</p>

<pre>    From - Wed Mar 22 02:13:18 2000
    Return-Path: &lt;eryq@zeegee.com&gt;
    Subject: Hello
</pre>
<p>The parser simply ignores such stuff quietly. Perhaps it shouldn't, but most people seem to want that behavior.</p> <h3>Fuzzing of empty multipart preambles</h3>
<p>Please note that there is currently an ambiguity in the way preambles are parsed in. The following message fragments <i>both</i> are regarded as having an empty preamble (where &quot;\n&quot; indicates a newline character):</p>

<pre>     Content-type: multipart/mixed; boundary=&quot;xyz&quot;\n
     Subject: This message (#1) has an empty preamble\n
     \n
     --xyz\n
     ...
     Content-type: multipart/mixed; boundary=&quot;xyz&quot;\n
     Subject: This message (#2) also has an empty preamble\n
     \n
     \n
     --xyz\n
     ...
</pre>
<p>In both cases, the <i>first</i> completely-empty line (after the &quot;Subject&quot;) marks the end of the header.</p>
<p>But we should clearly ignore the <i>second</i> empty line in message #2, since it fills the role of <i>&quot;the newline which is only there to make</i> <i>sure that the boundary is at the beginning of a line&quot;</i>. Such newlines are <i>never</i> part of the content preceding the boundary; thus, there is no preamble &quot;content&quot; in message #2.</p>
<p>However, it seems clear that message #1 <i>also</i> has no preamble &quot;content&quot;, and is in fact merely a compact representation of an empty preamble.</p> <h3>Use of a temp file during parsing</h3>
<p><i>Why not do everything in core?</i> Although the amount of core available on even a modest home system continues to grow, the size of attachments continues to grow with it. I wanted to make sure that even users with small systems could deal with decoding multi-megabyte sounds and movie files. That means not being core-bound.</p>
<p>As of the released 5.3xx, MIME::Parser gets by with only one temp file open per parser. This temp file provides a sort of infinite scratch space for dealing with the current message part. It's fast and lightweight, but you should know about it anyway.</p> <h3>Why do I assume that MIME objects are email objects?</h3>
<p>Achim Bohnet once pointed out that MIME headers do nothing more than store a collection of attributes, and thus could be represented as objects which don't inherit from Mail::Header.</p>
<p>I agree in principle, but RFC 2045 says otherwise. RFC 2045 [MIME] headers are a syntactic subset of RFC-822 [email] headers. Perhaps a better name for these modules would have been RFC1521:: instead of MIME::, but we're a little beyond that stage now.</p>
<p>When I originally wrote these modules for the CPAN, I agonized for a long time about whether or not they really should subclass from <b>Mail::Internet</b> (then at version 1.17). Thanks to Graham Barr, who graciously evolved MailTools 1.06 to be more MIME-friendly, unification was achieved at MIME-tools release 2.0. The benefits in reuse alone have been substantial.</p> <h2>A MIME PRIMER</h2>
<p>So you need to parse (or create) MIME, but you're not quite up on the specifics? No problem...</p> <h3>Glossary</h3>
<p>Here are some definitions adapted from RFC 1521 (predecessor of the current RFC 204[56789] defining MIME) explaining the terminology we use; each is accompanied by the equivalent in MIME:: module terms...</p>
<dl> 
<dt>attachment</dt> 
<dd>An &quot;attachment&quot; is common slang for any part of a multipart message -- except, perhaps, for the first part, which normally carries a user message describing the attachments that follow (e.g.: &quot;Hey dude, here's that GIF file I promised you.&quot;). <p>In our system, an attachment is just a <b>MIME::Entity</b> under the top-level entity, probably one of its parts.</p> </dd> 
<dt>body</dt> 
<dd>The &quot;body&quot; of an entity is that portion of the entity which follows the header and which contains the real message content. For example, if your MIME message has a GIF file attachment, then the body of that attachment is the base64-encoded GIF file itself. <p>A body is represented by an instance of <b>MIME::Body</b>. You get the body of an entity by sending it a <b>bodyhandle()</b> message.</p> </dd> 
<dt>body part</dt> 
<dd>One of the parts of the body of a multipart <b>/entity</b>. A body part has a <b>/header</b> and a <b>/body</b>, so it makes sense to speak about the body of a body part. <p>Since a body part is just a kind of entity, it's represented by an instance of <b>MIME::Entity</b>.</p> </dd> 
<dt>entity</dt> 
<dd>An &quot;entity&quot; means either a <b>/message</b> or a <b>/body part</b>. All entities have a <b>/header</b> and a <b>/body</b>. <p>An entity is represented by an instance of <b>MIME::Entity</b>. There are instance methods for recovering the header (a <b>MIME::Head</b>) and the body (a <b>MIME::Body</b>).</p> </dd> 
<dt>header</dt> 
<dd>This is the top portion of the MIME message, which contains the &quot;Content-type&quot;, &quot;Content-transfer-encoding&quot;, etc. Every MIME entity has a header, represented by an instance of <b>MIME::Head</b>. You get the header of an entity by sending it a <b>head()</b> message.</dd> 
<dt>message</dt> 
<dd>A &quot;message&quot; generally means the complete (or &quot;top-level&quot;) message being transferred on a network. <p>There currently is no explicit package for &quot;messages&quot;; under MIME::, messages are streams of data which may be read in from files or filehandles. You can think of the <b>MIME::Entity</b> returned by the <b>MIME::Parser</b> as representing the full message.</p> </dd>
</dl> <h3>Content types</h3>
<p>This indicates what kind of data is in the MIME message, usually as <i>majortype/minortype</i>. The standard major types are shown below. A more-comprehensive listing may be found in RFC-2046.</p>
<dl> 
<dt>application</dt> 
<dd>Data which does not fit in any of the other categories, particularly data to be processed by some type of application program. &quot;application/octet-stream&quot;, &quot;application/gzip&quot;, &quot;application/postscript&quot;...</dd> 
<dt>audio</dt> 
<dd>Audio data. &quot;audio/basic&quot;...</dd> 
<dt>image</dt> 
<dd>Graphics data. &quot;image/gif&quot;, &quot;image/jpeg&quot;...</dd> 
<dt>message</dt> 
<dd>A message, usually another mail or MIME message. &quot;message/rfc822&quot;...</dd> 
<dt>multipart</dt> 
<dd>A message containing other messages. &quot;multipart/mixed&quot;, &quot;multipart/alternative&quot;...</dd> 
<dt>text</dt> 
<dd>Textual data, meant for humans to read. &quot;text/plain&quot;, &quot;text/html&quot;...</dd> 
<dt>video</dt> 
<dd>Video or video+audio data. &quot;video/mpeg&quot;...</dd>
</dl> <h3>Content transfer encodings</h3>
<p>This is how the message body is packaged up for safe transit. There are the 5 major MIME encodings. A more-comprehensive listing may be found in RFC-2045.</p>
<dl> 
<dt>7bit</dt> 
<dd>No encoding is done at all. This label simply asserts that no 8-bit characters are present, and that lines do not exceed 1000 characters in length (including the CRLF).</dd> 
<dt>8bit</dt> 
<dd>No encoding is done at all. This label simply asserts that the message might contain 8-bit characters, and that lines do not exceed 1000 characters in length (including the CRLF).</dd> 
<dt>binary</dt> 
<dd>No encoding is done at all. This label simply asserts that the message might contain 8-bit characters, and that lines may exceed 1000 characters in length. Such messages are the <i>least</i> likely to get through mail gateways.</dd> 
<dt>base64</dt> 
<dd>A standard encoding, which maps arbitrary binary data to the 7bit domain. Like &quot;uuencode&quot;, but very well-defined. This is how you should send essentially binary information (tar files, GIFs, JPEGs, etc.).</dd> 
<dt>quoted-printable</dt> 
<dd>A standard encoding, which maps arbitrary line-oriented data to the 7bit domain. Useful for encoding messages which are textual in nature, yet which contain non-ASCII characters (e.g., Latin-1, Latin-2, or any other 8-bit alphabet).</dd>
</dl> <h2>SEE ALSO</h2>
<p>MIME::Parser, MIME::Head, MIME::Body, MIME::Entity, MIME::Decoder, Mail::Header, Mail::Internet</p>
<p>The MIME format is documented in RFCs 1521-1522, and more recently in RFCs 2045-2049.</p>
<p>The MIME header format is an outgrowth of the mail header format documented in RFC 822.</p> <h2>SUPPORT</h2>
<p>Please file support requests via rt.cpan.org.</p> <h2>CHANGE LOG</h2>
<p>Released as MIME-parser (1.0): 28 April 1996. Released as MIME-tools (2.0): Halloween 1996. Released as MIME-tools (4.0): Christmas 1997. Released as MIME-tools (5.0): Mother's Day 2000.</p>
<p>See ChangeLog file for full details.</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (<i>dianne@skoll.ca</i>)</p>
<p>Copyright (c) 1998, 1999 by ZeeGee Software Inc (www.zeegee.com). Copyright (c) 2004 by Roaring Penguin Software Inc Copyright (c) 2022 by Dianne Skoll</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See the COPYING file in the distribution for details.</p> <h2>ACKNOWLEDGMENTS</h2>
<p><b>This kit would not have been possible</b> but for the direct contributions of the following:</p>

<pre>    Gisle Aas             The MIME encoding/decoding modules.
    Laurent Amon          Bug reports and suggestions.
    Graham Barr           The new MailTools.
    Achim Bohnet          Numerous good suggestions, including the I/O model.
    Kent Boortz           Initial code for RFC-1522-decoding of MIME headers.
    Andreas Koenig        Numerous good ideas, tons of beta testing,
                            and help with CPAN-friendly packaging.
    Igor Starovoitov      Bug reports and suggestions.
    Jason L Tibbitts III  Bug reports, suggestions, patches.
</pre>
<p>Not to mention the Accidental Beta Test Team, whose bug reports (and comments) have been invaluable in improving the whole:</p>

<pre>    Phil Abercrombie
    Mike Blazer
    Brandon Browning
    Kurt Freytag
    Steve Kilbane
    Jake Morrison
    Rolf Nelson
    Joel Noble
    Michael W. Normandin
    Tim Pierce
    Andrew Pimlott
    Dragomir R. Radev
    Nickolay Saukh
    Russell Sutherland
    Larry Virden
    Zyx
</pre>
<p>Please forgive me if I've accidentally left you out. Better yet, email me, and I'll put you in.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See the COPYING file for more details.</p>
