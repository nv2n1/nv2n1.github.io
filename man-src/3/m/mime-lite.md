---
title: "MIME::Lite(3)"
name: "mime-lite"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-lite/"
description: "MIME::Lite – low-calorie MIME generator"
---

<p>MIME::Lite – low-calorie MIME generator</p> <h2>VERSION</h2>
<p>version 3.038</p> <h2>WAIT!</h2>
<p>MIME::Lite is not recommended by its current maintainer. There are a number of alternatives, like Email::MIME or MIME::Entity and Email::Sender, which you should probably use instead. MIME::Lite continues to accrue weird bug reports, and it is not receiving a large amount of refactoring due to the availability of better alternatives. Please consider using something else.</p> <h2>SYNOPSIS</h2>
<p>Create and send using the default send method for your OS a single-part message:</p><pre><code>    use MIME::Lite;
    ### Create a new single-part message, to send a GIF file:
    $msg = MIME::Lite-&gt;new(
        From     =&gt; 'me@myhost.com',
        To       =&gt; 'you@yourhost.com',
        Cc       =&gt; 'some@other.com, some@more.com',
        Subject  =&gt; 'Helloooooo, nurse!',
        Type     =&gt; 'image/gif',
        Encoding =&gt; 'base64',
        Path     =&gt; 'hellonurse.gif'
    );
    $msg-&gt;send; # send via default</code></pre><p>Create a multipart message (i.e., one with attachments) and send it via SMTP</p><pre><code>    ### Create a new multipart message:
    $msg = MIME::Lite-&gt;new(
        From    =&gt; 'me@myhost.com',
        To      =&gt; 'you@yourhost.com',
        Cc      =&gt; 'some@other.com, some@more.com',
        Subject =&gt; 'A message with 2 parts...',
        Type    =&gt; 'multipart/mixed'
    );
    ### Add parts (each "attach" has same arguments as "new"):
    $msg-&gt;attach(
        Type     =&gt; 'TEXT',
        Data     =&gt; "Here's the GIF file you wanted"
    );
    $msg-&gt;attach(
        Type     =&gt; 'image/gif',
        Path     =&gt; 'aaa000123.gif',
        Filename =&gt; 'logo.gif',
        Disposition =&gt; 'attachment'
    );
    ### use Net::SMTP to do the sending
    $msg-&gt;send('smtp','some.host', Debug=&gt;1 );</code></pre><p>Output a message:</p><pre><code>    ### Format as a string:
    $str = $msg-&gt;as_string;
    ### Print to a filehandle (say, a "sendmail" stream):
    $msg-&gt;print(\*SENDMAIL);</code></pre><p>Send a message:</p><pre><code>    ### Send in the "best" way (the default is to use "sendmail"):
    $msg-&gt;send;
    ### Send a specific way:
    $msg-&gt;send('type',@args);</code></pre><p>Specify default send method:</p><pre><code>    MIME::Lite-&gt;send('smtp','some.host',Debug=&gt;0);</code></pre><p>with authentication</p><pre><code>    MIME::Lite-&gt;send('smtp','some.host', AuthUser=&gt;$user, AuthPass=&gt;$pass);</code></pre><p>using SSL</p><pre><code>    MIME::Lite-&gt;send('smtp','some.host', SSL =&gt; 1, Port =&gt; 465 );</code></pre><h2>DESCRIPTION</h2>
<p>In the never-ending quest for great taste with fewer calories, we proudly present: <i>MIME::Lite</i>.</p>
<p>MIME::Lite is intended as a simple, standalone module for generating (not parsing!) MIME messages... specifically, it allows you to output a simple, decent single- or multi-part message with text or binary attachments. It does not require that you have the Mail:: or MIME:: modules installed, but will work with them if they are.</p>
<p>You can specify each message part as either the literal data itself (in a scalar or array), or as a string which can be given to <b>open()</b> to get a readable filehandle (e.g., &quot;&lt;filename&quot; or &quot;somecommand|&quot;).</p>
<p>You don't need to worry about encoding your message data: this module will do that for you. It handles the 5 standard MIME encodings.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>EXAMPLES</h2> <h3>Create a simple message containing just text</h3>
<pre>    $msg = MIME::Lite-&gt;new(
        From     =&gt;'me@myhost.com',
        To       =&gt;'you@yourhost.com',
        Cc       =&gt;'some@other.com, some@more.com',
        Subject  =&gt;'Helloooooo, nurse!',
        Data     =&gt;&quot;How's it goin', eh?&quot;
    );
</pre> <h3>Create a simple message containing just an image</h3>
<pre>    $msg = MIME::Lite-&gt;new(
        From     =&gt;'me@myhost.com',
        To       =&gt;'you@yourhost.com',
        Cc       =&gt;'some@other.com, some@more.com',
        Subject  =&gt;'Helloooooo, nurse!',
        Type     =&gt;'image/gif',
        Encoding =&gt;'base64',
        Path     =&gt;'hellonurse.gif'
    );
</pre> <h3>Create a multipart message</h3>
<pre>    ### Create the multipart &quot;container&quot;:
    $msg = MIME::Lite-&gt;new(
        From    =&gt;'me@myhost.com',
        To      =&gt;'you@yourhost.com',
        Cc      =&gt;'some@other.com, some@more.com',
        Subject =&gt;'A message with 2 parts...',
        Type    =&gt;'multipart/mixed'
    );
    ### Add the text message part:
    ### (Note that &quot;attach&quot; has same arguments as &quot;new&quot;):
    $msg-&gt;attach(
        Type     =&gt;'TEXT',
        Data     =&gt;&quot;Here's the GIF file you wanted&quot;
    );
    ### Add the image part:
    $msg-&gt;attach(
        Type        =&gt;'image/gif',
        Path        =&gt;'aaa000123.gif',
        Filename    =&gt;'logo.gif',
        Disposition =&gt; 'attachment'
    );
</pre> <h3>Attach a GIF to a text message</h3>
<p>This will create a multipart message exactly as above, but using the &quot;attach to singlepart&quot; hack:</p>

<pre>    ### Start with a simple text message:
    $msg = MIME::Lite-&gt;new(
        From    =&gt;'me@myhost.com',
        To      =&gt;'you@yourhost.com',
        Cc      =&gt;'some@other.com, some@more.com',
        Subject =&gt;'A message with 2 parts...',
        Type    =&gt;'TEXT',
        Data    =&gt;&quot;Here's the GIF file you wanted&quot;
    );
    ### Attach a part... the make the message a multipart automatically:
    $msg-&gt;attach(
        Type     =&gt;'image/gif',
        Path     =&gt;'aaa000123.gif',
        Filename =&gt;'logo.gif'
    );
</pre> <h3>Attach a pre-prepared part to a message</h3>
<pre>    ### Create a standalone part:
    $part = MIME::Lite-&gt;new(
        Top      =&gt; 0,
        Type     =&gt;'text/html',
        Data     =&gt;'&lt;H1&gt;Hello&lt;/H1&gt;',
    );
    $part-&gt;attr('content-type.charset' =&gt; 'UTF-8');
    $part-&gt;add('X-Comment' =&gt; 'A message for you');
    ### Attach it to any message:
    $msg-&gt;attach($part);
</pre> <h3>Print a message to a filehandle</h3>
<pre>    ### Write it to a filehandle:
    $msg-&gt;print(\*STDOUT);
    ### Write just the header:
    $msg-&gt;print_header(\*STDOUT);
    ### Write just the encoded body:
    $msg-&gt;print_body(\*STDOUT);
</pre> <h3>Print a message into a string</h3>
<pre>    ### Get entire message as a string:
    $str = $msg-&gt;as_string;
    ### Get just the header:
    $str = $msg-&gt;header_as_string;
    ### Get just the encoded body:
    $str = $msg-&gt;body_as_string;
</pre> <h3>Send a message</h3>
<pre>    ### Send in the &quot;best&quot; way (the default is to use &quot;sendmail&quot;):
    $msg-&gt;send;
</pre> <h3>Send an HTML document... with images included!</h3>
<pre>    $msg = MIME::Lite-&gt;new(
         To      =&gt;'you@yourhost.com',
         Subject =&gt;'HTML with in-line images!',
         Type    =&gt;'multipart/related'
    );
    $msg-&gt;attach(
        Type =&gt; 'text/html',
        Data =&gt; qq{
            &lt;body&gt;
                Here's &lt;i&gt;my&lt;/i&gt; image:
                &lt;img src=&quot;cid:myimage.gif&quot;&gt;
            &lt;/body&gt;
        },
    );
    $msg-&gt;attach(
        Type =&gt; 'image/gif',
        Id   =&gt; 'myimage.gif',
        Path =&gt; '/path/to/somefile.gif',
    );
    $msg-&gt;send();
</pre> <h3>Change how messages are sent</h3>
<pre>    ### Do something like this in your 'main':
    if ($I_DONT_HAVE_SENDMAIL) {
       MIME::Lite-&gt;send('smtp', $host, Timeout=&gt;60,
           AuthUser=&gt;$user, AuthPass=&gt;$pass);
    }
    ### Now this will do the right thing:
    $msg-&gt;send;         ### will now use Net::SMTP as shown above
</pre> <h2>PUBLIC INTERFACE</h2> <h3>Global configuration</h3>
<p>To alter the way the entire module behaves, you have the following methods/options:</p>
<dl> 
<dt>MIME::Lite-&gt;<b>field_order()</b></dt> 
<dd>When used as a classmethod, this changes the default order in which headers are output for <i>all</i> messages. However, please consider using the instance method variant instead, so you won't stomp on other message senders in the same application.</dd> 
<dt>MIME::Lite-&gt;<b>quiet()</b></dt> 
<dd>This classmethod can be used to suppress/unsuppress all warnings coming from this module.</dd> 
<dt>MIME::Lite-&gt;<b>send()</b></dt> 
<dd>When used as a classmethod, this can be used to specify a different default mechanism for sending message. The initial default is:  <pre>    MIME::Lite-&gt;send(&quot;sendmail&quot;, &quot;/usr/lib/sendmail -t -oi -oem&quot;);
    </pre> <p>However, you should consider the similar but smarter and taint-safe variant:</p>  <pre>    MIME::Lite-&gt;send(&quot;sendmail&quot;);
    </pre> <p>Or, for non-Unix users:</p>  <pre>    MIME::Lite-&gt;send(&quot;smtp&quot;);
    </pre> </dd> 
<dt>$MIME::Lite::AUTO_CC</dt> 
<dd>If true, automatically send to the Cc/Bcc addresses for <b>send_by_smtp()</b>. Default is <b>true</b>.</dd> 
<dt>$MIME::Lite::AUTO_CONTENT_TYPE</dt> 
<dd>If true, try to automatically choose the content type from the file name in new()/build(). In other words, setting this true changes the default &quot;Type&quot; from &quot;TEXT&quot; to &quot;AUTO&quot;. <p>Default is <b>false</b>, since we must maintain backwards-compatibility with prior behavior. <b>Please</b> consider keeping it false, and just using Type 'AUTO' when you <b>build()</b> or <b>attach()</b>.</p> </dd> 
<dt>$MIME::Lite::AUTO_ENCODE</dt> 
<dd>If true, automatically choose the encoding from the content type. Default is <b>true</b>.</dd> 
<dt>$MIME::Lite::AUTO_VERIFY</dt> 
<dd>If true, check paths to attachments right before printing, raising an exception if any path is unreadable. Default is <b>true</b>.</dd> 
<dt>$MIME::Lite::PARANOID</dt> 
<dd>If true, we won't attempt to use MIME::Base64, MIME::QuotedPrint, or MIME::Types, even if they're available. Default is <b>false</b>. Please consider keeping it false, and trusting these other packages to do the right thing.</dd>
</dl> <h3>Construction</h3>
<dl> 
<dt>new [PARAMHASH]</dt> 
<dd><i>Class method, constructor.</i> Create a new message object. <p>If any arguments are given, they are passed into build(); otherwise, just the empty object is created.</p> </dd> 
<dt>attach PART</dt> 
 
<dt>attach PARAMHASH...</dt> 
<dd><i>Instance method.</i> Add a new part to this message, and return the new part. <p>If you supply a single PART argument, it will be regarded as a MIME::Lite object to be attached. Otherwise, this method assumes that you are giving in the pairs of a PARAMHASH which will be sent into new() to create the new part.</p> <p>One of the possibly-quite-useful hacks thrown into this is the &quot;attach-to-singlepart&quot; hack: if you attempt to attach a part (let's call it &quot;part 1&quot;) to a message that doesn't have a content-type of &quot;multipart&quot; or &quot;message&quot;, the following happens:</p> </dd>
</dl> <ul> <li>A new part (call it &quot;part 0&quot;) is made.</li> <li>The MIME attributes and data (but <i>not</i> the other headers) are cut from the &quot;self&quot; message, and pasted into &quot;part 0&quot;.</li> <li>The &quot;self&quot; is turned into a &quot;multipart/mixed&quot; message.</li> <li>The new &quot;part 0&quot; is added to the &quot;self&quot;, and <i>then</i> &quot;part 1&quot; is added.</li>
</ul> <p>One of the nice side-effects is that you can create a text message and then add zero or more attachments to it, much in the same way that a user agent like Netscape allows you to do.</p> <dl> 
<dt>build [PARAMHASH]</dt> 
<dd><i>Class/instance method, initializer.</i> Create (or initialize) a MIME message object. Normally, you'll use the following keys in PARAMHASH:  <pre>   * Data, FH, or Path      (either one of these, or none if multipart)
   * Type                   (e.g., &quot;image/jpeg&quot;)
   * From, To, and Subject  (if this is the &quot;top level&quot; of a message)
    </pre> <p>The PARAMHASH can contain the following keys:</p> </dd>
</dl> <dl> 
<dt>(fieldname)</dt> 
<dd>Any field you want placed in the message header, taken from the standard list of header fields (you don't need to worry about case):  <pre>    Approved      Encrypted     Received      Sender
    Bcc           From          References    Subject
    Cc            Keywords      Reply-To      To
    Comments      Message-ID    Resent-*      X-*
    Content-*     MIME-Version  Return-Path
    Date                        Organization
    </pre> <p>To give experienced users some veto power, these fields will be set <i>after</i> the ones I set... so be careful: <i>don't set any MIME fields</i> (like &quot;Content-type&quot;) unless you know what you're doing!</p> <p>To specify a fieldname that's <i>not</i> in the above list, even one that's identical to an option below, just give it with a trailing &quot;:&quot;, like &quot;My-field:&quot;. When in doubt, that <i>always</i> signals a mail field (and it sort of looks like one too).</p> </dd> 
<dt>Data</dt> 
<dd><i>Alternative to &quot;Path&quot; or &quot;FH&quot;.</i> The actual message data. This may be a scalar or a ref to an array of strings; if the latter, the message consists of a simple concatenation of all the strings in the array.</dd> 
<dt>Datestamp</dt> 
<dd><i>Optional.</i> If given true (or omitted), we force the creation of a &quot;Date:&quot; field stamped with the current date/time if this is a top-level message. You may want this if using <b>send_by_smtp()</b>. If you don't want this to be done, either provide your own Date or explicitly set this to false.</dd> 
<dt>Disposition</dt> 
<dd><i>Optional.</i> The content disposition, &quot;inline&quot; or &quot;attachment&quot;. The default is &quot;inline&quot;.</dd> 
<dt>Encoding</dt> 
<dd><i>Optional.</i> The content transfer encoding that should be used to encode your data:  <pre>   Use encoding:     | If your message contains:
   ------------------------------------------------------------
   7bit              | Only 7-bit text, all lines &lt;1000 characters
   8bit              | 8-bit text, all lines &lt;1000 characters
   quoted-printable  | 8-bit text or long lines (more reliable than &quot;8bit&quot;)
   base64            | Largely non-textual data: a GIF, a tar file, etc.
    </pre> <p>The default is taken from the Type; generally it is &quot;binary&quot; (no encoding) for text/*, message/*, and multipart/*, and &quot;base64&quot; for everything else. A value of &quot;binary&quot; is generally <i>not</i> suitable for sending anything but ASCII text files with lines under 1000 characters, so consider using one of the other values instead.</p> <p>In the case of &quot;7bit&quot;/&quot;8bit&quot;, long lines are automatically chopped to legal length; in the case of &quot;7bit&quot;, all 8-bit characters are automatically <i>removed</i>. This may not be what you want, so pick your encoding well! For more info, see &quot;A MIME PRIMER&quot;.</p> </dd> 
<dt>FH</dt> 
<dd><i>Alternative to &quot;Data&quot; or &quot;Path&quot;.</i> Filehandle containing the data, opened for reading. See &quot;ReadNow&quot; also.</dd> 
<dt>Filename</dt> 
<dd><i>Optional.</i> The name of the attachment. You can use this to supply a recommended filename for the end-user who is saving the attachment to disk. You only need this if the filename at the end of the &quot;Path&quot; is inadequate, or if you're using &quot;Data&quot; instead of &quot;Path&quot;. You should <i>not</i> put path information in here (e.g., no &quot;/&quot; or &quot;\&quot; or &quot;:&quot; characters should be used).</dd> 
<dt>Id</dt> 
<dd><i>Optional.</i> Same as setting &quot;content-id&quot;.</dd> 
<dt>Length</dt> 
<dd><i>Optional.</i> Set the content length explicitly. Normally, this header is automatically computed, but only under certain circumstances (see &quot;Benign limitations&quot;).</dd> 
<dt>Path</dt> 
<dd><i>Alternative to &quot;Data&quot; or &quot;FH&quot;.</i> Path to a file containing the data... actually, it can be any <b>open()</b>able expression. If it looks like a path, the last element will automatically be treated as the filename. See &quot;ReadNow&quot; also.</dd> 
<dt>ReadNow</dt> 
<dd><i>Optional, for use with &quot;Path&quot;.</i> If true, will open the path and slurp the contents into core now. This is useful if the Path points to a command and you don't want to run the command over and over if outputting the message several times. <b>Fatal exception</b> raised if the open fails.</dd> 
<dt>Top</dt> 
<dd><i>Optional.</i> If defined, indicates whether or not this is a &quot;top-level&quot; MIME message. The parts of a multipart message are <i>not</i> top-level. Default is true.</dd> 
<dt>Type</dt> 
<dd><i>Optional.</i> The MIME content type, or one of these special values (case-sensitive):  <pre>     &quot;TEXT&quot;   means &quot;text/plain&quot;
     &quot;BINARY&quot; means &quot;application/octet-stream&quot;
     &quot;AUTO&quot;   means attempt to guess from the filename, falling back
              to 'application/octet-stream'.  This is good if you have
              MIME::Types on your system and you have no idea what
              file might be used for the attachment.
    </pre> <p>The default is &quot;TEXT&quot;, but it will be &quot;AUTO&quot; if you set $AUTO_CONTENT_TYPE to true (sorry, but you have to enable it explicitly, since we don't want to break code which depends on the old behavior).</p> </dd>
</dl> <p>A picture being worth 1000 words (which is of course 2000 bytes, so it's probably more of an &quot;icon&quot; than a &quot;picture&quot;, but I digress...), here are some examples:</p>

<pre>    $msg = MIME::Lite-&gt;build(
        From     =&gt; 'yelling@inter.com',
        To       =&gt; 'stocking@fish.net',
        Subject  =&gt; &quot;Hi there!&quot;,
        Type     =&gt; 'TEXT',
        Encoding =&gt; '7bit',
        Data     =&gt; &quot;Just a quick note to say hi!&quot;
    );
    $msg = MIME::Lite-&gt;build(
        From     =&gt; 'dorothy@emerald-city.oz',
        To       =&gt; 'gesundheit@edu.edu.edu',
        Subject  =&gt; &quot;A gif for U&quot;
        Type     =&gt; 'image/gif',
        Path     =&gt; &quot;/home/httpd/logo.gif&quot;
    );
    $msg = MIME::Lite-&gt;build(
        From     =&gt; 'laughing@all.of.us',
        To       =&gt; 'scarlett@fiddle.dee.de',
        Subject  =&gt; &quot;A gzipp'ed tar file&quot;,
        Type     =&gt; 'x-gzip',
        Path     =&gt; &quot;gzip &lt; /usr/inc/somefile.tar |&quot;,
        ReadNow  =&gt; 1,
        Filename =&gt; &quot;somefile.tgz&quot;
    );
</pre>
<p>To show you what's really going on, that last example could also have been written:</p>

<pre>    $msg = new MIME::Lite;
    $msg-&gt;build(
        Type     =&gt; 'x-gzip',
        Path     =&gt; &quot;gzip &lt; /usr/inc/somefile.tar |&quot;,
        ReadNow  =&gt; 1,
        Filename =&gt; &quot;somefile.tgz&quot;
    );
    $msg-&gt;add(From    =&gt; &quot;laughing@all.of.us&quot;);
    $msg-&gt;add(To      =&gt; &quot;scarlett@fiddle.dee.de&quot;);
    $msg-&gt;add(Subject =&gt; &quot;A gzipp'ed tar file&quot;);
</pre> <h3>Setting/getting headers and attributes</h3>
<dl> 
<dt>add TAG,VALUE</dt> 
<dd><i>Instance method.</i> Add field TAG with the given VALUE to the end of the header. The TAG will be converted to all-lowercase, and the VALUE will be made &quot;safe&quot; (returns will be given a trailing space). <p><b>Beware:</b> any MIME fields you &quot;add&quot; will override any MIME attributes I have when it comes time to output those fields. Normally, you will use this method to add <i>non-MIME</i> fields:</p>  <pre>    $msg-&gt;add(&quot;Subject&quot; =&gt; &quot;Hi there!&quot;);
    </pre> <p>Giving VALUE as an arrayref will cause all those values to be added. This is only useful for special multiple-valued fields like &quot;Received&quot;:</p>  <pre>    $msg-&gt;add(&quot;Received&quot; =&gt; [&quot;here&quot;, &quot;there&quot;, &quot;everywhere&quot;]
    </pre> <p>Giving VALUE as the empty string adds an invisible placeholder to the header, which can be used to suppress the output of the &quot;Content-*&quot; fields or the special &quot;MIME-Version&quot; field. When suppressing fields, you should use <b>replace()</b> instead of <b>add()</b>:</p>  <pre>    $msg-&gt;replace(&quot;Content-disposition&quot; =&gt; &quot;&quot;);
    </pre> <p><i>Note:</i> <b>add()</b> is probably going to be more efficient than replace(), so you're better off using it for most applications if you are certain that you don't need to <b>delete()</b> the field first.</p> <p><i>Note:</i> the name comes from Mail::Header.</p> </dd> 
<dt>attr ATTR,[VALUE]</dt> 
<dd><i>Instance method.</i> Set MIME attribute ATTR to the string VALUE. ATTR is converted to all-lowercase. This method is normally used to set/get MIME attributes:  <pre>    $msg-&gt;attr(&quot;content-type&quot;         =&gt; &quot;text/html&quot;);
    $msg-&gt;attr(&quot;content-type.charset&quot; =&gt; &quot;US-ASCII&quot;);
    $msg-&gt;attr(&quot;content-type.name&quot;    =&gt; &quot;homepage.html&quot;);
    </pre> <p>This would cause the final output to look something like this:</p>  <pre>    Content-type: text/html; charset=US-ASCII; name=&quot;homepage.html&quot;
    </pre> <p>Note that the special empty sub-field tag indicates the anonymous first sub-field.</p> <p>Giving VALUE as undefined will cause the contents of the named subfield to be deleted.</p> <p>Supplying no VALUE argument just returns the attribute's value:</p>  <pre>    $type = $msg-&gt;attr(&quot;content-type&quot;);        ### returns &quot;text/html&quot;
    $name = $msg-&gt;attr(&quot;content-type.name&quot;);   ### returns &quot;homepage.html&quot;
    </pre> </dd> 
<dt>delete TAG</dt> 
<dd><i>Instance method.</i> Delete field TAG with the given VALUE to the end of the header. The TAG will be converted to all-lowercase.  <pre>    $msg-&gt;delete(&quot;Subject&quot;);
    </pre> <p><i>Note:</i> the name comes from Mail::Header.</p> </dd> 
<dt>field_order FIELD,...FIELD</dt> 
<dd><i>Class/instance method.</i> Change the order in which header fields are output for this object:  <pre>    $msg-&gt;field_order('from', 'to', 'content-type', 'subject');
    </pre> <p>When used as a class method, changes the default settings for all objects:</p>  <pre>    MIME::Lite-&gt;field_order('from', 'to', 'content-type', 'subject');
    </pre> <p>Case does not matter: all field names will be coerced to lowercase. In either case, supply the empty array to restore the default ordering.</p> </dd> 
<dt>fields</dt> 
<dd><i>Instance method.</i> Return the full header for the object, as a ref to an array of &quot;[TAG, VALUE]&quot; pairs, where each TAG is all-lowercase. Note that any fields the user has explicitly set will override the corresponding MIME fields that we would otherwise generate. So, don't say...  <pre>    $msg-&gt;set(&quot;Content-type&quot; =&gt; &quot;text/html; charset=US-ASCII&quot;);
    </pre> <p>unless you want the above value to override the &quot;Content-type&quot; MIME field that we would normally generate.</p> <p><i>Note:</i> I called this &quot;fields&quot; because the <b>header()</b> method of Mail::Header returns something different, but similar enough to be confusing.</p> <p>You can change the order of the fields: see &quot;field_order&quot;. You really shouldn't need to do this, but some people have to deal with broken mailers.</p> </dd> 
<dt>filename [FILENAME]</dt> 
<dd><i>Instance method.</i> Set the filename which this data will be reported as. This actually sets both &quot;standard&quot; attributes. <p>With no argument, returns the filename as dictated by the content-disposition.</p> </dd> 
<dt>get TAG,[INDEX]</dt> 
<dd><i>Instance method.</i> Get the contents of field TAG, which might have been set with <b>set()</b> or <b>replace()</b>. Returns the text of the field.  <pre>    $ml-&gt;get('Subject', 0);
    </pre> <p>If the optional 0-based INDEX is given, then we return the INDEX'th occurrence of field TAG. Otherwise, we look at the context: In a scalar context, only the first (0th) occurrence of the field is returned; in an array context, <i>all</i> occurrences are returned.</p> <p><i>Warning:</i> this should only be used with non-MIME fields. Behavior with MIME fields is TBD, and will raise an exception for now.</p> </dd> 
<dt>get_length</dt> 
<dd><i>Instance method.</i> Recompute the content length for the message <i>if the process is trivial</i>, setting the &quot;content-length&quot; attribute as a side-effect:  <pre>    $msg-&gt;get_length;
    </pre> <p>Returns the length, or undefined if not set.</p> <p><i>Note:</i> the content length can be difficult to compute, since it involves assembling the entire encoded body and taking the length of it (which, in the case of multipart messages, means freezing all the sub-parts, etc.).</p> <p>This method only sets the content length to a defined value if the message is a singlepart with &quot;binary&quot; encoding, <i>and</i> the body is available either in-core or as a simple file. Otherwise, the content length is set to the undefined value.</p> <p>Since content-length is not a standard MIME field anyway (that's right, kids: it's not in the MIME RFCs, it's an HTTP thing), this seems pretty fair.</p> </dd> 
<dt>parts</dt> 
<dd><i>Instance method.</i> Return the parts of this entity, and this entity only. Returns empty array if this entity has no parts. <p>This is <b>not</b> recursive! Parts can have sub-parts; use <b>parts_DFS()</b> to get everything.</p> </dd> 
<dt>parts_DFS</dt> 
<dd><i>Instance method.</i> Return the list of all MIME::Lite objects included in the entity, starting with the entity itself, in depth-first-search order. If this object has no parts, it alone will be returned.</dd> 
<dt>preamble [TEXT]</dt> 
<dd><i>Instance method.</i> Get/set the preamble string, assuming that this object has subparts. Set it to undef for the default string.</dd> 
<dt>replace TAG,VALUE</dt> 
<dd><i>Instance method.</i> Delete all occurrences of fields named TAG, and add a new field with the given VALUE. TAG is converted to all-lowercase. <p><b>Beware</b> the special MIME fields (MIME-version, Content-*): if you &quot;replace&quot; a MIME field, the replacement text will override the <i>actual</i> MIME attributes when it comes time to output that field. So normally you use <b>attr()</b> to change MIME fields and <b>add()</b>/<b>replace()</b> to change <i>non-MIME</i> fields:</p>  <pre>    $msg-&gt;replace(&quot;Subject&quot; =&gt; &quot;Hi there!&quot;);
    </pre> <p>Giving VALUE as the <i>empty string</i> will effectively <i>prevent</i> that field from being output. This is the correct way to suppress the special MIME fields:</p>  <pre>    $msg-&gt;replace(&quot;Content-disposition&quot; =&gt; &quot;&quot;);
    </pre> <p>Giving VALUE as <i>undefined</i> will just cause all explicit values for TAG to be deleted, without having any new values added.</p> <p><i>Note:</i> the name of this method comes from Mail::Header.</p> </dd> 
<dt>scrub</dt> 
<dd><i>Instance method.</i> <b>This is Alpha code. If you use it, please let me know how it goes.</b> Recursively goes through the &quot;parts&quot; tree of this message and tries to find MIME attributes that can be removed. With an array argument, removes exactly those attributes; e.g.:  <pre>    $msg-&gt;scrub(['content-disposition', 'content-length']);
    </pre> <p>Is the same as recursively doing:</p>  <pre>    $msg-&gt;replace('Content-disposition' =&gt; '');
    $msg-&gt;replace('Content-length'      =&gt; '');
    </pre> </dd>
</dl> <h3>Setting/getting message data</h3>
<dl> 
<dt>binmode [OVERRIDE]</dt> 
<dd><i>Instance method.</i> With no argument, returns whether or not it thinks that the data (as given by the &quot;Path&quot; argument of build()) should be read using <b>binmode()</b> (for example, when read_now() is invoked). <p>The default behavior is that any content type other than &quot;text/*&quot; or &quot;message/*&quot; is binmode'd; this should in general work fine.</p> <p>With a defined argument, this method sets an explicit &quot;override&quot; value. An undefined argument unsets the override. The new current value is returned.</p> </dd> 
<dt>data [DATA]</dt> 
<dd><i>Instance method.</i> Get/set the literal DATA of the message. The DATA may be either a scalar, or a reference to an array of scalars (which will simply be joined). <p><i>Warning:</i> setting the data causes the &quot;content-length&quot; attribute to be recomputed (possibly to nothing).</p> </dd> 
<dt>fh [FILEHANDLE]</dt> 
<dd><i>Instance method.</i> Get/set the FILEHANDLE which contains the message data. <p>Takes a filehandle as an input and stores it in the object. This routine is similar to <b>path()</b>; one important difference is that no attempt is made to set the content length.</p> </dd> 
<dt>path [PATH]</dt> 
<dd><i>Instance method.</i> Get/set the PATH to the message data. <p><i>Warning:</i> setting the path recomputes any existing &quot;content-length&quot; field, and re-sets the &quot;filename&quot; (to the last element of the path if it looks like a simple path, and to nothing if not).</p> </dd> 
<dt>resetfh [FILEHANDLE]</dt> 
<dd><i>Instance method.</i> Set the current position of the filehandle back to the beginning. Only applies if you used &quot;FH&quot; in <b>build()</b> or <b>attach()</b> for this message. <p>Returns false if unable to reset the filehandle (since not all filehandles are seekable).</p> </dd> 
<dt>read_now</dt> 
<dd><i>Instance method.</i> Forces data from the path/filehandle (as specified by build()) to be read into core immediately, just as though you had given it literally with the &quot;Data&quot; keyword. <p>Note that the in-core data will always be used if available.</p> <p>Be aware that everything is slurped into a giant scalar: you may not want to use this if sending tar files! The benefit of <i>not</i> reading in the data is that very large files can be handled by this module if left on disk until the message is output via print() or print_body().</p> </dd> 
<dt>sign PARAMHASH</dt> 
<dd><i>Instance method.</i> Sign the message. This forces the message to be read into core, after which the signature is appended to it.</dd>
</dl> <dl> 
<dt>Data</dt> 
<dd>As in build(): the literal signature data. Can be either a scalar or a ref to an array of scalars.</dd> 
<dt>Path</dt> 
<dd>As in build(): the path to the file.</dd>
</dl> <p>If no arguments are given, the default is:</p>

<pre>    Path =&gt; &quot;$ENV{HOME}/.signature&quot;
</pre>
<p>The content-length is recomputed.</p> <dl> 
<dt>verify_data</dt> 
<dd><i>Instance method.</i> Verify that all &quot;paths&quot; to attached data exist, recursively. It might be a good idea for you to do this before a <b>print()</b>, to prevent accidental partial output if a file might be missing. Raises exception if any path is not readable.</dd>
</dl> <h3>Output</h3>
<dl> 
<dt>print [OUTHANDLE]</dt> 
<dd><i>Instance method.</i> Print the message to the given output handle, or to the currently-selected filehandle if none was given. <p>All OUTHANDLE has to be is a filehandle (possibly a glob ref), or any object that responds to a <b>print()</b> message.</p> </dd> 
<dt>print_body [OUTHANDLE] [IS_SMTP]</dt> 
<dd><i>Instance method.</i> Print the body of a message to the given output handle, or to the currently-selected filehandle if none was given. <p>All OUTHANDLE has to be is a filehandle (possibly a glob ref), or any object that responds to a <b>print()</b> message.</p> <p><b>Fatal exception</b> raised if unable to open any of the input files, or if a part contains no data, or if an unsupported encoding is encountered.</p> <p>IS_SMPT is a special option to handle SMTP mails a little more intelligently than other send mechanisms may require. Specifically this ensures that the last byte sent is NOT '\n' (octal \012) if the last two bytes are not '\r\n' (\015\012) as this will cause some SMTP servers to hang.</p> </dd> 
<dt>print_header [OUTHANDLE]</dt> 
<dd><i>Instance method.</i> Print the header of the message to the given output handle, or to the currently-selected filehandle if none was given. <p>All OUTHANDLE has to be is a filehandle (possibly a glob ref), or any object that responds to a <b>print()</b> message.</p> </dd> 
<dt>as_string</dt> 
<dd><i>Instance method.</i> Return the entire message as a string, with a header and an encoded body.</dd> 
<dt>body_as_string</dt> 
<dd><i>Instance method.</i> Return the encoded body as a string. This is the portion after the header and the blank line. <p><i>Note:</i> actually prepares the body by &quot;printing&quot; to a scalar. Proof that you can hand the &quot;print*()&quot; methods any blessed object that responds to a print() message.</p> </dd> 
<dt>header_as_string</dt> 
<dd><i>Instance method.</i> Return the header as a string.</dd>
</dl> <h3>Sending</h3>
<dl> 
<dt>send</dt> 
 
<dt>send HOW, HOWARGS...</dt> 
<dd><i>Class/instance method.</i> This is the principal method for sending mail, and for configuring how mail will be sent. <p><i>As a class method</i> with a HOW argument and optional HOWARGS, it sets the default sending mechanism that the no-argument instance method will use. The HOW is a facility name (<b>see below</b>), and the HOWARGS is interpreted by the facility. The class method returns the previous HOW and HOWARGS as an array.</p>  <pre>    MIME::Lite-&gt;send('sendmail', &quot;d:\\programs\\sendmail.exe&quot;);
    ...
    $msg = MIME::Lite-&gt;new(...);
    $msg-&gt;send;
    </pre> <p><i>As an instance method with arguments</i> (a HOW argument and optional HOWARGS), sends the message in the requested manner; e.g.:</p>  <pre>    $msg-&gt;send('sendmail', &quot;d:\\programs\\sendmail.exe&quot;);
    </pre> <p><i>As an instance method with no arguments,</i> sends the message by the default mechanism set up by the class method. Returns whatever the mail-handling routine returns: this should be true on success, false/exception on error:</p>  <pre>    $msg = MIME::Lite-&gt;new(From=&gt;...);
    $msg-&gt;send || die &quot;you DON'T have mail!&quot;;
    </pre> <p>On Unix systems (or rather non-Win32 systems), the default setting is equivalent to:</p>  <pre>    MIME::Lite-&gt;send(&quot;sendmail&quot;, &quot;/usr/lib/sendmail -t -oi -oem&quot;);
    </pre> <p>On Win32 systems the default setting is equivalent to:</p>  <pre>    MIME::Lite-&gt;send(&quot;smtp&quot;);
    </pre> <p>The assumption is that on Win32 your site/lib/Net/libnet.cfg file will be preconfigured to use the appropriate SMTP server. See below for configuring for authentication.</p> <p>There are three facilities:</p> </dd>
</dl> <dl> 
<dt>&quot;sendmail&quot;, ARGS...</dt> 
<dd>Send a message by piping it into the &quot;sendmail&quot; command. Uses the <b>send_by_sendmail()</b> method, giving it the ARGS. This usage implements (and deprecates) the sendmail() method.</dd> 
<dt>&quot;smtp&quot;, [HOSTNAME, [NAMEDPARMS] ]</dt> 
<dd>Send a message by SMTP, using optional HOSTNAME as SMTP-sending host. Net::SMTP will be required. Uses the <b>send_by_smtp()</b> method. Any additional arguments passed in will also be passed through to send_by_smtp. This is useful for things like mail servers requiring authentication where you can say something like the following  <pre>  MIME::Lite-&gt;send('smtp', $host, AuthUser=&gt;$user, AuthPass=&gt;$pass);
    </pre> <p>which will configure things so future uses of</p>  <pre>  $msg-&gt;send();
    </pre> <p>do the right thing.</p> </dd> 
<dt>&quot;sub&quot;, \&amp;SUBREF, ARGS...</dt> 
<dd>Sends a message MSG by invoking the subroutine SUBREF of your choosing, with MSG as the first argument, and ARGS following.</dd>
</dl> <p><i>For example:</i> let's say you're on an OS which lacks the usual Unix &quot;sendmail&quot; facility, but you've installed something a lot like it, and you need to configure your Perl script to use this &quot;sendmail.exe&quot; program. Do this following in your script's setup:</p>

<pre>    MIME::Lite-&gt;send('sendmail', &quot;d:\\programs\\sendmail.exe&quot;);
</pre>
<p>Then, whenever you need to send a message $msg, just say:</p>

<pre>    $msg-&gt;send;
</pre>
<p>That's it. Now, if you ever move your script to a Unix box, all you need to do is change that line in the setup and you're done. All of your $msg-&gt;send invocations will work as expected.</p>
<p>After sending, the method <b>last_send_successful()</b> can be used to determine if the send was successful or not.</p> <dl> 
<dt>send_by_sendmail SENDMAILCMD</dt> 
 
<dt>send_by_sendmail PARAM=&gt;VALUE, ARRAY, HASH...</dt> 
<dd><i>Instance method.</i> Send message via an external &quot;sendmail&quot; program (this will probably only work out-of-the-box on Unix systems). <p>Returns true on success, false or exception on error.</p> <p>You can specify the program and all its arguments by giving a single string, SENDMAILCMD. Nothing fancy is done; the message is simply piped in.</p> <p>However, if your needs are a little more advanced, you can specify zero or more of the following PARAM/VALUE pairs (or a reference to hash or array of such arguments as well as any combination thereof); a Unix-style, taint-safe &quot;sendmail&quot; command will be constructed for you:</p> </dd>
</dl> <dl> 
<dt>Sendmail</dt> 
<dd>Full path to the program to use. Default is &quot;/usr/lib/sendmail&quot;.</dd> 
<dt>BaseArgs</dt> 
<dd>Ref to the basic array of arguments we start with. Default is &quot;[&quot;-t&quot;, &quot;-oi&quot;, &quot;-oem&quot;]&quot;.</dd> 
<dt>SetSender</dt> 
<dd>Unless this is <i>explicitly</i> given as false, we attempt to automatically set the &quot;-f&quot; argument to the first address that can be extracted from the &quot;From:&quot; field of the message (if there is one). <p><i>What is the -f, and why do we use it?</i> Suppose we did <i>not</i> use &quot;-f&quot;, and you gave an explicit &quot;From:&quot; field in your message: in this case, the sendmail &quot;envelope&quot; would indicate the <i>real</i> user your process was running under, as a way of preventing mail forgery. Using the &quot;-f&quot; switch causes the sender to be set in the envelope as well.</p> <p><i>So when would I NOT want to use it?</i> If sendmail doesn't regard you as a &quot;trusted&quot; user, it will permit the &quot;-f&quot; but also add an &quot;X-Authentication-Warning&quot; header to the message to indicate a forged envelope. To avoid this, you can either (1) have SetSender be false, or (2) make yourself a trusted user by adding a &quot;T&quot; configuration <br/> command to your <i>sendmail.cf</i> file <br/> (e.g.: &quot;Teryq&quot; if the script is running as user &quot;eryq&quot;).</p> </dd> 
<dt>FromSender</dt> 
<dd>If defined, this is identical to setting SetSender to true, except that instead of looking at the &quot;From:&quot; field we use the address given by this option. Thus:  <pre>    FromSender =&gt; 'me@myhost.com'
    </pre> </dd>
</dl> <p>After sending, the method <b>last_send_successful()</b> can be used to determine if the send was successful or not.</p> <dl> 
<dt>send_by_smtp HOST, ARGS...</dt> 
 
<dt>send_by_smtp REF, HOST, ARGS</dt> 
<dd><i>Instance method.</i> Send message via SMTP, using Net::SMTP -- which will be required for this feature. <p>HOST is the name of SMTP server to connect to, or undef to have Net::SMTP use the defaults in Libnet.cfg.</p> <p>ARGS are a list of key value pairs which may be selected from the list below. Many of these are just passed through to specific Net::SMTP commands and you should review that module for details.</p> <p>Please see Good-vs-bad email addresses with <b>send_by_smtp()</b></p> </dd>
</dl> <dl> 
<dt>Hello</dt> 
 
<dt>LocalAddr</dt> 
 
<dt>LocalPort</dt> 
 
<dt>Timeout</dt> 
 
<dt>Port</dt> 
 
<dt>ExactAddresses</dt> 
 
<dt>Debug</dt> 
<dd>See <b>Net::SMTP::new()</b> for details.</dd> 
<dt>Size</dt> 
 
<dt>Return</dt> 
 
<dt>Bits</dt> 
 
<dt>Transaction</dt> 
 
<dt>Envelope</dt> 
<dd>See <b>Net::SMTP::mail()</b> for details.</dd> 
<dt>SkipBad</dt> 
<dd>If true doesn't throw an error when multiple email addresses are provided and some are not valid. See <b>Net::SMTP::recipient()</b> for details.</dd> 
<dt>AuthUser</dt> 
<dd>Authenticate with <b>Net::SMTP::auth()</b> using this username.</dd> 
<dt>AuthPass</dt> 
<dd>Authenticate with <b>Net::SMTP::auth()</b> using this password.</dd> 
<dt>NoAuth</dt> 
<dd>Normally if AuthUser and AuthPass are defined MIME::Lite will attempt to use them with the <b>Net::SMTP::auth()</b> command to authenticate the connection, however if this value is true then no authentication occurs.</dd> 
<dt>To</dt> 
<dd>Sets the addresses to send to. Can be a string or a reference to an array of strings. Normally this is extracted from the To: (and Cc: and Bcc: fields if $AUTO_CC is true). <p>This value overrides that.</p> </dd> 
<dt>From</dt> 
<dd>Sets the email address to send from. Normally this value is extracted from the Return-Path: or From: field of the mail itself (in that order). <p>This value overrides that.</p> </dd>
</dl> <p><i>Returns:</i> True on success, croaks with an error message on failure.</p>
<p>After sending, the method <b>last_send_successful()</b> can be used to determine if the send was successful or not.</p> <dl> 
<dt>send_by_testfile FILENAME</dt> 
<dd><i>Instance method.</i> Print message to a file (namely FILENAME), which will default to mailer.testfile If file exists, message will be appended.</dd> 
<dt>last_send_successful</dt> 
<dd>This method will return TRUE if the last <b>send()</b> or <b>send_by_XXX()</b> method call was successful. It will return defined but false if it was not successful, and undefined if the object had not been used to send yet.</dd> 
<dt>sendmail COMMAND...</dt> 
<dd><i>Class method, DEPRECATED.</i> Declare the sender to be &quot;sendmail&quot;, and set up the &quot;sendmail&quot; command. <i>You should use </i><b><i>send()</i></b><i> instead.</i></dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt>quiet ONOFF</dt> 
<dd><i>Class method.</i> Suppress/unsuppress all warnings coming from this module.  <pre>    MIME::Lite-&gt;quiet(1);       ### I know what I'm doing
    </pre> <p>I recommend that you include that comment as well. And while you type it, say it out loud: if it doesn't feel right, then maybe you should reconsider the whole line. &quot;;-)&quot;</p> </dd>
</dl> <h2>NOTES</h2> <h3>How do I prevent &quot;Content&quot; headers from showing up in my mail reader?</h3>
<p>Apparently, some people are using mail readers which display the MIME headers like &quot;Content-disposition&quot;, and they want MIME::Lite not to generate them &quot;because they look ugly&quot;.</p>
<p>Sigh.</p>
<p>Y'know, kids, those headers aren't just there for cosmetic purposes. They help ensure that the message is <i>understood</i> correctly by mail readers. But okay, you asked for it, you got it... here's how you can suppress the standard MIME headers. Before you send the message, do this:</p>

<pre>    $msg-&gt;scrub;
</pre>
<p>You can <b>scrub()</b> any part of a multipart message independently; just be aware that it works recursively. Before you scrub, note the rules that I follow:</p>
<dl> 
<dt>Content-type</dt> 
<dd>You can safely scrub the &quot;content-type&quot; attribute if, and only if, the part is of type &quot;text/plain&quot; with charset &quot;us-ascii&quot;.</dd> 
<dt>Content-transfer-encoding</dt> 
<dd>You can safely scrub the &quot;content-transfer-encoding&quot; attribute if, and only if, the part uses &quot;7bit&quot;, &quot;8bit&quot;, or &quot;binary&quot; encoding. You are far better off doing this if your lines are under 1000 characters. Generally, that means you <i>can</i> scrub it for plain text, and you can <i>not</i> scrub this for images, etc.</dd> 
<dt>Content-disposition</dt> 
<dd>You can safely scrub the &quot;content-disposition&quot; attribute if you trust the mail reader to do the right thing when it decides whether to show an attachment inline or as a link. Be aware that scrubbing both the content-disposition and the content-type means that there is no way to &quot;recommend&quot; a filename for the attachment! <p><b>Note:</b> there are reports of brain-dead MUAs out there that do the wrong thing if you <i>provide</i> the content-disposition. If your attachments keep showing up inline or vice-versa, try scrubbing this attribute.</p> </dd> 
<dt>Content-length</dt> 
<dd>You can always scrub &quot;content-length&quot; safely.</dd>
</dl> <h3>How do I give my attachment a [different] recommended filename?</h3>
<p>By using the Filename option (which is different from Path!):</p>

<pre>    $msg-&gt;attach(Type =&gt; &quot;image/gif&quot;,
                 Path =&gt; &quot;/here/is/the/real/file.GIF&quot;,
                 Filename =&gt; &quot;logo.gif&quot;);
</pre>
<p>You should <i>not</i> put path information in the Filename.</p> <h3>Working with UTF-8 and other character sets</h3>
<p>All text that is added to your mail message should be properly encoded. MIME::Lite doesn't do this for you. For instance, if you want to send your mail in UTF-8, where $to, $subject and $text have these values:</p>
<ul> <li>To: &quot;Ramón Nuñez &lt;foo@bar.com&gt;&quot;</li> <li>Subject: &quot;¡Aquí está!&quot;</li> <li>Text: &quot;¿Quieres ganar muchos €'s?&quot;</li>
</ul>

<pre>    use MIME::Lite;
    use Encode qw(encode encode_utf8 );
    my $to      = &quot;Ram\363n Nu\361ez &lt;foo\@bar.com&gt;&quot;;
    my $subject = &quot;\241Aqu\355 est\341!&quot;;
    my $text    = &quot;\277Quieres ganar muchos \x{20ac}'s?&quot;;
    ### Create a new message encoded in UTF-8:
    my $msg = MIME::Lite-&gt;new(
        From    =&gt; 'me@myhost.com',
        To      =&gt; encode( 'MIME-Header', $to ),
        Subject =&gt; encode( 'MIME-Header', $subject ),
        Data    =&gt; encode_utf8($text)
    );
    $msg-&gt;attr( 'content-type' =&gt; 'text/plain; charset=utf-8' );
    $msg-&gt;send;
</pre>
<p><b>Note:</b></p>
<ul> <li>The above example assumes that the values you want to encode are in Perl's &quot;internal&quot; form, i.e. the strings contain decoded UTF-8 characters, not the bytes that represent those characters. <p>See perlunitut, perluniintro, perlunifaq and Encode for more.</p> </li> <li>If, for the body of the email, you want to use a character set other than UTF-8, then you should encode appropriately, and set the correct &quot;content-type&quot;, eg:  <pre>    ...
    Data =&gt; encode('iso-8859-15',$text)
    ...
    $msg-&gt;attr( 'content-type' =&gt; 'text/plain; charset=iso-8859-15' );
    </pre> </li> <li>For the message headers, Encode::MIME::Header only support UTF-8, but most modern mail clients should be able to handle this. It is not a problem to have your headers in a different encoding from the message body.</li>
</ul> <h3>Benign limitations</h3>
<p>This is &quot;lite&quot;, after all...</p>
<ul> <li>There's no parsing. Get MIME-tools if you need to parse MIME messages.</li> <li>MIME::Lite messages are currently <i>not</i> interchangeable with either Mail::Internet or MIME::Entity objects. This is a completely separate module.</li> <li>A content-length field is only inserted if the encoding is binary, the message is a singlepart, and all the document data is available at build() time by virtue of residing in a simple path, or in-core. Since content-length is not a standard MIME field anyway (that's right, kids: it's not in the MIME RFCs, it's an HTTP thing), this seems pretty fair.</li> <li>MIME::Lite alone cannot help you lose weight. You must supplement your use of MIME::Lite with a healthy diet and exercise.</li>
</ul> <h3>Cheap and easy mailing</h3>
<p>I thought putting in a default &quot;sendmail&quot; invocation wasn't too bad an idea, since a lot of Perlers are on UNIX systems. (As of version 3.02 this is default only on Non-Win32 boxen. On Win32 boxen the default is to use SMTP and the defaults specified in the site/lib/Net/libnet.cfg)</p>
<p>The out-of-the-box configuration is:</p>

<pre>     MIME::Lite-&gt;send('sendmail', &quot;/usr/lib/sendmail -t -oi -oem&quot;);
</pre>
<p>By the way, these arguments to sendmail are:</p>

<pre>     -t      Scan message for To:, Cc:, Bcc:, etc.
     -oi     Do NOT treat a single &quot;.&quot; on a line as a message terminator.
             As in, &quot;-oi vey, it truncated my message... why?!&quot;
     -oem    On error, mail back the message (I assume to the
             appropriate address, given in the header).
             When mail returns, circle is complete.  Jai Guru Deva -oem.
</pre>
<p>Note that these are the same arguments you get if you configure to use the smarter, taint-safe mailing:</p>

<pre>     MIME::Lite-&gt;send('sendmail');
</pre>
<p>If you get &quot;X-Authentication-Warning&quot; headers from this, you can forgo diddling with the envelope by instead specifying:</p>

<pre>     MIME::Lite-&gt;send('sendmail', SetSender=&gt;0);
</pre>
<p>And, if you're not on a Unix system, or if you'd just rather send mail some other way, there's always SMTP, which these days probably requires authentication so you probably need to say</p>

<pre>     MIME::Lite-&gt;send('smtp', &quot;smtp.myisp.net&quot;,
        AuthUser=&gt;&quot;YourName&quot;,AuthPass=&gt;&quot;YourPass&quot; );
</pre>
<p>Or you can set up your own subroutine to call. In any case, check out the <b>send()</b> method.</p> <h2>WARNINGS</h2> <h3>Good-vs-bad email addresses with <b>send_by_smtp()</b></h3>
<p>If using <b>send_by_smtp()</b>, be aware that unless you explicitly provide the email addresses to send to and from you will be forcing MIME::Lite to extract email addresses out of a possible list provided in the &quot;To:&quot;, &quot;Cc:&quot;, and &quot;Bcc:&quot; fields. This is tricky stuff, and as such only the following sorts of addresses will work reliably:</p>

<pre>    username
    full.name@some.host.com
    &quot;Name, Full&quot; &lt;full.name@some.host.com&gt;
</pre>
<p><b>Disclaimer:</b> MIME::Lite was never intended to be a Mail User Agent, so please don't expect a full implementation of RFC-822. Restrict yourself to the common forms of Internet addresses described herein, and you should be fine. If this is not feasible, then consider using MIME::Lite to <i>prepare</i> your message only, and using Net::SMTP explicitly to <i>send</i> your message.</p>
<p><b>Note:</b> As of MIME::Lite v3.02 the mail name extraction routines have been beefed up considerably. Furthermore if Mail::Address is provided then name extraction is done using that. Accordingly the above advice is now less true than it once was. Funky email names <i>should</i> work properly now. However the disclaimer remains. Patches welcome. :-)</p> <h3>Formatting of headers delayed until <b>print()</b></h3>
<p>This class treats a MIME header in the most abstract sense, as being a collection of high-level attributes. The actual RFC-822-style header fields are not constructed until it's time to actually print the darn thing.</p> <h3>Encoding of data delayed until <b>print()</b></h3>
<p>When you specify message bodies (in <b>build()</b> or <b>attach()</b>) -- whether by <b>FH</b>, <b>Data</b>, or <b>Path</b> -- be warned that we don't attempt to open files, read filehandles, or encode the data until <b>print()</b> is invoked.</p>
<p>In the past, this created some confusion for users of sendmail who gave the wrong path to an attachment body, since enough of the <b>print()</b> would succeed to get the initial part of the message out. Nowadays, $AUTO_VERIFY is used to spot-check the Paths given before the mail facility is employed. A whisker slower, but tons safer.</p>
<p>Note that if you give a message body via FH, and try to <b>print()</b> a message twice, the second <b>print()</b> will not do the right thing unless you explicitly rewind the filehandle.</p>
<p>You can get past these difficulties by using the <b>ReadNow</b> option, provided that you have enough memory to handle your messages.</p> <h3>MIME attributes are separate from header fields!</h3>
<p><b>Important:</b> the MIME attributes are stored and manipulated separately from the message header fields; when it comes time to print the header out, <i>any explicitly-given header fields override the ones that</i> <i>would be created from the MIME attributes.</i> That means that this:</p>

<pre>    ### DANGER ### DANGER ### DANGER ### DANGER ### DANGER ###
    $msg-&gt;add(&quot;Content-type&quot;, &quot;text/html; charset=US-ASCII&quot;);
</pre>
<p>will set the exact &quot;Content-type&quot; field in the header I write, <i>regardless of what the actual MIME attributes are.</i></p>
<p><i>This feature is for experienced users only,</i> as an escape hatch in case the code that normally formats MIME header fields isn't doing what you need. And, like any escape hatch, it's got an alarm on it: MIME::Lite will warn you if you attempt to set() or replace() any MIME header field. Use attr() instead.</p> <h3>Beware of lines consisting of a single dot</h3>
<p>Julian Haight noted that MIME::Lite allows you to compose messages with lines in the body consisting of a single &quot;.&quot;. This is true: it should be completely harmless so long as &quot;sendmail&quot; is used with the -oi option (see &quot;Cheap and easy mailing&quot;).</p>
<p>However, I don't know if using Net::SMTP to transfer such a message is equally safe. Feedback is welcomed.</p>
<p>My perspective: I don't want to magically diddle with a user's message unless absolutely positively necessary. Some users may want to send files with &quot;.&quot; alone on a line; my well-meaning tinkering could seriously harm them.</p> <h3>Infinite loops may mean tainted data!</h3>
<p>Stefan Sautter noticed a bug in 2.106 where a m//gc match was failing due to tainted data, leading to an infinite loop inside MIME::Lite.</p>
<p>I am attempting to correct for this, but be advised that my fix will silently untaint the data (given the context in which the problem occurs, this should be benign: I've labelled the source code with UNTAINT comments for the curious).</p>
<p>So: don't depend on taint-checking to save you from outputting tainted data in a message.</p> <h3>Don't tweak the global configuration</h3>
<p>Global configuration variables are bad, and should go away. Until they do, please follow the hints with each setting on how <i>not</i> to change it.</p> <h2>A MIME PRIMER</h2> <h3>Content types</h3>
<p>The &quot;Type&quot; parameter of build() is a <i>content type</i>. This is the actual type of data you are sending. Generally this is a string of the form &quot;majortype/minortype&quot;.</p>
<p>Here are the major MIME types. A more-comprehensive listing may be found in RFC-2046.</p>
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
<p>The &quot;Encoding&quot; parameter of build(). This is how the message body is packaged up for safe transit.</p>
<p>Here are the 5 major MIME encodings. A more-comprehensive listing may be found in RFC-2045.</p>
<dl> 
<dt>7bit</dt> 
<dd>Basically, no <i>real</i> encoding is done. However, this label guarantees that no 8-bit characters are present, and that lines do not exceed 1000 characters in length.</dd> 
<dt>8bit</dt> 
<dd>Basically, no <i>real</i> encoding is done. The message might contain 8-bit characters, but this encoding guarantees that lines do not exceed 1000 characters in length.</dd> 
<dt>binary</dt> 
<dd>No encoding is done at all. Message might contain 8-bit characters, and lines might be longer than 1000 characters long. <p>The most liberal, and the least likely to get through mail gateways. Use sparingly, or (better yet) not at all.</p> </dd> 
<dt>base64</dt> 
<dd>Like &quot;uuencode&quot;, but very well-defined. This is how you should send essentially binary information (tar files, GIFs, JPEGs, etc.).</dd> 
<dt>quoted-printable</dt> 
<dd>Useful for encoding messages which are textual in nature, yet which contain non-ASCII characters (e.g., Latin-1, Latin-2, or any other 8-bit alphabet).</dd>
</dl> <h2>HELPER MODULES</h2>
<p>MIME::Lite works nicely with other certain other modules if they are present. Good to have installed are the latest MIME::Types, Mail::Address, MIME::Base64, MIME::QuotedPrint, and Net::SMTP. Email::Date::Format is strictly required.</p>
<p>If they aren't present then some functionality won't work, and other features won't be as efficient or up to date as they could be. Nevertheless they are optional extras.</p> <h2>BUNDLED GOODIES</h2>
<p>MIME::Lite comes with a number of extra files in the distribution bundle. This includes examples, and utility modules that you can use to get yourself started with the module.</p>
<p>The ./examples directory contains a number of snippets in prepared form, generally they are documented, but they should be easy to understand.</p>
<p>The ./contrib directory contains a companion/tool modules that come bundled with MIME::Lite, they don't get installed by default. Please review the POD they come with.</p> <h2>BUGS</h2>
<p>The whole reason that version 3.0 was released was to ensure that MIME::Lite is up to date and patched. If you find an issue please report it.</p>
<p>As far as I know MIME::Lite doesn't currently have any serious bugs, but my usage is hardly comprehensive.</p>
<p>Having said that there are a number of open issues for me, mostly caused by the progress in the community as whole since Eryq last released. The tests are based around an interesting but non standard test framework. I'd like to change it over to using Test::More.</p>
<p>Should tests fail please review the ./testout directory, and in any bug reports please include the output of the relevant file. This is the only redeeming feature of not using Test::More that I can see.</p>
<p>Bug fixes / Patches / Contribution are welcome, however I probably won't apply them unless they also have an associated test. This means that if I don't have the time to write the test the patch won't get applied, so please, include tests for any patches you provide.</p> <h2>NUTRITIONAL INFORMATION</h2>
<p>For some reason, the US FDA says that this is now required by law on any products that bear the name &quot;Lite&quot;...</p>
<p>Version 3.0 is now new and improved! The distribution is now 30% smaller!</p>

<pre>    MIME::Lite                |
    ------------------------------------------------------------
    Serving size:             | 1 module
    Servings per container:   | 1
    Calories:                 | 0
    Fat:                      | 0g
      Saturated Fat:          | 0g
</pre>
<p>Warning: for consumption by hardware only! May produce indigestion in humans if taken internally.</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Eryq &lt;eryq@zeegee.com&gt;</li> <li>Yves Orton</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Claude &lt;noreply@anthropic.com&gt;</li> <li>Damien Krotkine &lt;dkrotkine@booking.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Florian &lt;fschlich@zedat.fu-berlin.de&gt;</li> <li>Jan Willamowius &lt;jan@willamowius.de&gt;</li> <li>John Bokma &lt;contact@johnbokma.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Max Maischein &lt;corion@corion.net&gt;</li> <li>Michael Schout &lt;mschout@gkg.net&gt;</li> <li>Michael Stevens &lt;mstevens@etla.org&gt;</li> <li>Peder Stray &lt;peder@inne.proxdynamics.com&gt;</li> <li>Peter Heirich &lt;peter@service.heirich.eu&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Tom Hukins &lt;tom@eborcom.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1997 by Eryq, ZeeGee Software, and Yves Orton.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
