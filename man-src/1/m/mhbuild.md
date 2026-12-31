---

title: "mhbuild(1)"
name: "mhbuild"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhbuild/"
description: "mhbuild – translate MIME composition drafts for nmh messages"
---

<p>mhbuild – translate MIME composition drafts for nmh messages</p> <h2>SYNOPSIS</h2>
<pre><code>mhbuild [-help] [-version] file [-auto | -noauto] [-list | -nolist] [-realsize | -norealsize] [-headers | -noheaders] [-directives | -nodirectives] [-rfc934mode | -norfc934mode] [-contentid | -nocontentid] [-verbose | -noverbose] [-disposition | -nodisposition] [-headerencoding encoding-algorithm | -autoheaderencoding] [-maxunencoded line-length] [-dist]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mhbuild</b> command will translate a MIME composition draft into a valid MIME message.</p>
<p><b>mhbuild</b> creates multi-media messages as specified in RFCs 2045 through 2049. This includes the encoding of message headers as specified by RFC 2047, and, additionally, the encoding of MIME parameters as specified in RFC 2231.</p>
<p>If you specify the name of the composition file as “-”, then <b>mhbuild</b> will accept the composition draft on the standard input. If the translation of this input is successful, <b>mhbuild</b> will output the new MIME message to the standard output. This argument must be the last argument on the command line.</p>
<p>Otherwise, if the file argument to <b>mhbuild</b> is the name of a valid composition file, and the translation is successful, <b>mhbuild</b> will replace the original file with the new MIME message. It will rename the original file to start with the “,” character and end with the string “.orig”, e.g., if you are editing the file “draft”, it will be renamed to “,draft.orig”. This allows you to easily recover the <b>mhbuild</b> input file.</p> <h3>Listing the Contents</h3>
<p>The <b>-list</b> switch tells <b>mhbuild</b> to list the table of contents associated with the MIME message that is created.</p>
<p>The <b>-headers</b> switch indicates that a one-line banner should be displayed above the listing. The <b>-realsize</b> switch tells <b>mhbuild</b> to evaluate the “native” (decoded) format of each content prior to listing. This provides an accurate count at the expense of a small delay. If the <b>-verbose</b> switch is present, then the listing will show any “extra” information that is present in the message, such as comments in the “Content-Type” header.</p>
<p>If the <b>-disposition</b> switch is present, then the listing will show any relevant information from the “Content-Disposition” header.</p> <h3>Simplified Attachment Interface</h3>
<p>For users who wish to simply attach files to text content, <b>mhbuild</b> will scan the composition file for “Attach” headers. An “Attach” header contains a filename that will be appended to the message using normal MIME encapsulation rules. One filename is allowed per “Attach” header, but multiple “Attach” headers are allowed per composition file.</p>
<p>These files will be appended after any other MIME content, including any content specified by <b>mhbuild</b> directives (see below). See <i><a href="/docs/linux/man/1-send/">send</a></i>(1) for more details.</p>
<p>By default, the Content-Disposition will be “attachment”. <b>mhbuild</b> looks for user profile and <i>mhn.defaults</i> entries of the form</p>

<p><b>mhbuild-disposition-</b><i>type</i><b>/</b><i>subtype</i></p><p>or</p><p><b>mhbuild-disposition-</b><i>type</i></p>
<p>to supply the disposition value. The only supported values are “attachment” and “inline”.</p> <h3>Convert Interface</h3>
<p>The convert interface is a powerful mechanism that supports replying to MIME messages. These placeholders are used in the following description:</p> <dl> 
<dt>TYPE</dt> 
<dd>content type/subtype</dd> 
<dt>CONVERTER</dt> 
<dd>external program, and any fixed arguments, to convert content, such as from a request to a reply</dd> 
<dt>ARGSTRING</dt> 
<dd>arguments to pass from <b>repl</b> to <i>CONVERTER</i></dd> 
<dt>FILE</dt> 
<dd>full path of message being replied to</dd>
</dl><p>The convert support is based on pseudoheaders of the form</p> <pre><b>Nmh-mhbuild-file-</b><i>TYPE</i><b>:</b><i> FILE</i>
<b>Nmh-mhbuild-args-</b><i>TYPE</i><b>:</b><i> ARGSTRING</i></pre> <p>in the draft. For each such pseudoheader, mhbuild looks in the profile and <i>mhn.defaults</i> for the corresponding <i>TYPE</i> entry to find the converter that supports it:</p>

<p><b>mhbuild-convert-</b><i>TYPE</i><b>:</b><i> CONVERTER</i></p>
<p>It's a fatal error if no such entry is found for <i>TYPE</i>. An empty entry, e.g.,</p>

<p><b>mhbuild-convert-text/html:</b></p>
<p>excludes parts of that <i>TYPE</i> from the draft.</p>
<p>The <i>mhn.defaults</i> file contains default <b>mhbuild-convert-text/html</b> and <b>mhbuild-convert-text/plain</b> entries. Profile entries can be used to override corresponding <i>mhn.defaults</i> entries, as usual.</p>
<p>For each <i>TYPE</i> part in <i>FILE</i>, <b>mhbuild</b> runs <i>CONVERTER ARGSTRING</i> on the content of the part. Each part in <i>FILE</i> that has no corresponding TYPE entry in the profile or <i>mhn.defaults</i> is excluded from the draft; the user can include them using mhbuild directives.</p>
<p><b>repl</b> inserts <b>Nmh-mhbuild-text/html:</b> and <b>Nmh-mhbuild-text/plain:</b> pseudoheaders in every draft. The user can prevent insertion of content parts of either of those types by putting corresponding empty entries in their profile.</p>
<p>Only the highest precedence alternative with a supported <i>TYPE</i> of a multipart/alternative part is used.</p>
<p>mhn.defaults.sh selects the text/html-to-text/plain converter at install time.</p>
<p>Some content types require the addition of parameters to the Content-Type header, such as “method=REPLY” for text/calendar. <b>mhbuild</b> looks for a Content-Type header, followed by a blank line, at the beginning of the converter output. If one is found, it is used for the corresponding part in the reply draft.</p>
<p>The convert interface doesn't support different <i>ARGSTRING</i>s or different converters for different parts of the same <i>TYPE</i>. That would require associating parts by part number with the <i>ARGSTRING</i>s or converters. Instead, that can be done (currently, without using the convert support), with <b>mhbuild</b> directives as described below, e.g.,</p>

<p>#text/html; charset=utf-8 *8bit | mhstore -noverbose -part 42.7 -outfile - | w3m -dump -cols 64 -T text/html -O utf-8</p>
<p>The only way to mix convert pseudoheaders and <b>mhbuild</b> directives is to insert the directives before <b>mhbuild</b> is run, which is typically done by entering <i>mime</i> at the “What now?” prompt, or with an <b>-editor mhbuild</b> switch.</p>
<p>If there are any <b>Nmh-mhbuild-</b> pseudoheaders in the composition file, <b>mhbuild</b> divides the translation into two stages. The first stage includes all translations except encoding of text content. The second stage encodes text content as needed. This allows the user to edit the text prior to encoding. The second stage, along with the first stage if it had not yet been performed, is selected with the <b>-auto</b> switch.</p>
<p>These (optional) setup steps can make the convert support easier to use:</p>
<dl> 
<dt>1)</dt> 
<dd>Add this line to your profile:</dd>
<dd>mhbuild-next: $EDITOR</dd> 
 
<dd>assuming that your EDITOR environment variable is set; if not, replace EDITOR with the name of your editor. Without that profile entry, a response of “e[dit]” at the What now? prompt will require specification of your editor if an <b>-editor mhbuild</b> switch is used.</dd></dl>
<dl> 
<dt>2)</dt> 
<dd>If using <b>repl</b>, source the Bourne-shell compatible functions in <i>/usr/share/doc/nmh/contrib/replaliases</i>.</dd>
</dl> <h3>Translating the Composition File</h3>
<p><b>mhbuild</b> is essentially a filter to aid in the composition of MIME messages. <b>mhbuild</b> will convert an <b>mhbuild</b> “composition file” into a valid MIME message. An <b>mhbuild</b> “composition file” is just a file containing plain text that is interspersed with various <b>mhbuild</b> directives. When this file is processed by <b>mhbuild</b>, the various directives will be expanded to the appropriate content, and will be encoded according to the MIME standards. The resulting MIME message can then be sent by electronic mail.</p>
<p>The formal syntax for a <b>mhbuild</b> composition file is defined at the end of this document, but the ideas behind this format are not complex. Basically, the body contains one or more contents. A content consists of either a directive, indicated with a “#” as the first character of a line; or, plaintext (one or more lines of text). The continuation character, “\“, may be used to enter a single directive on more than one line, e.g.,</p>
 <pre>#image/png \
    /home/foobar/junk/picture.png</pre> <p>There are five kinds of directives: “type” directives, which name the type and subtype of the content; “external-type” directives, which also name the type and subtype of the content; the “message” directive (#forw), which is used to forward one or more messages; the “begin” directive (#begin), which is used to create a multipart content; and the “on/off/pop” directives (#on, #off, #pop) which control whether any other directives are honored at all.</p>
<p>The <b>-directives</b> switch allows control over whether mhbuild will honor any of the “#”-directives. This can also be affected with the #on or #off directives, and #pop, which restores the state of processing to that preceding the most recent #on or #off. (The #on, #off, and #pop directives are always honored, of course.) This allows inclusion of plain text which looks like mhbuild directives, without causing errors:</p>
 <pre>#off
#include &lt;stdio.h&gt;
puts(&quot;hello, world!&quot;);
#pop</pre> <p>Currently the stack depth for the #on/off/pop directives is 32.</p>
<p>The “type” directive is used to directly specify the type and subtype of a content. You may only specify discrete types in this manner (can't specify the types multipart or message with this directive). You may optionally specify the name of a file containing the contents in “native” (decoded) format. If this filename starts with the “|” character, then it represents a command to execute whose output is captured accordingly. For example,</p>
 <pre>#audio/basic |raw2audio -F &lt; /usr/lib/sound/giggle.au</pre> <p>If a filename is not given, <b>mhbuild</b> will look for information in the user's profile to determine how the different contents should be composed. This is accomplished by consulting a composition string, and executing it under <b>/bin/sh</b>, with the standard output set to the content. If the <b>-verbose</b> switch is given, <b>mhbuild</b> will echo any commands that are used to create contents in this way.</p>
<p>The composition string may contain the following escapes:</p>
 <dl> 
<dt>%a</dt> 
<dd>Insert parameters from directive</dd> 
<dt>%f</dt> 
<dd>Insert filename containing content</dd> 
<dt>%F</dt> 
<dd>%f, and stdout is not re-directed</dd> 
<dt>%s</dt> 
<dd>Insert content subtype</dd> 
<dt>%%</dt> 
<dd>Insert character %</dd>
</dl> <p>First, <b>mhbuild</b> will look for an entry of the form:</p>

<p><b>mhbuild-compose-</b><i>type</i><b>/</b><i>subtype</i></p>
<p>to determine the command to use to compose the content. If this isn't found, <b>mhbuild</b> will look for an entry of the form:</p>

<p><b>mhbuild-compose-</b><i>type</i></p>
<p>to determine the composition command. If this isn't found, <b>mhbuild</b> will complain.</p>
<p>An example entry might be:</p>

<p>mhbuild-compose-audio/basic: record | raw2audio -F</p>
<p>Because commands like these will vary, depending on the display environment used for login, composition strings for different contents should probably be put in the file specified by the MHBUILD environment variable, instead of directly in your user profile.</p>
<p>The “external-type” directives are used to provide a MIME reference to a content, rather than enclosing the contents itself (for instance, by specifying an ftp site). Hence, instead of providing a filename as with the type directives, external-parameters are supplied. These look like regular parameters, so they must be separated accordingly. For example,</p>
 <pre>#@application/octet-stream; \
    type=tar; \
    conversions=compress \
    [this is the nmh distribution] \
    {attachment; filename=&quot;nmh.tar.gz&quot;} \
    name=&quot;nmh.tar.gz&quot;; \
    directory=&quot;/pub/nmh&quot;; \
    site=&quot;ftp.math.gatech.edu&quot;; \
    access-type=anon-ftp; \
    mode=&quot;image&quot;</pre> <p>You must give a description string to separate the content parameters from the external-parameters (although this string may be empty). This description string is specified by enclosing it within “[]”. A disposition string, to appear in a “Content-Disposition” header, may appear in the optional “{}”.</p>
<p>These parameters are of the form:</p>
 <pre>access-type=	usually “anon-ftp”, “mail-server”, or “url”
name=	filename
permission=	read-only or read-write
site=	hostname
directory=	directoryname (optional)
mode=	usually “ascii” or “image” (optional)
size=	number of octets
server=	mailbox
subject=	subject to send
body=	command to send for retrieval
url=	URL of content</pre> <p>A minimum “external-type” directive for the <b>url</b> <i>access-type</i> would be as follows:</p>
 <pre>#@application/octet-stream [] access-type=url; \
  url=&quot;http://download.savannah.gnu.org/releases/nmh/nmh-1.5.tar.gz&quot;</pre> <p>Any long URLs will be wrapped according to RFC 2231 rules.</p>
<p>The “message” directive (#forw) is used to specify a message or group of messages to include. You may optionally specify the name of the folder and which messages are to be forwarded. If a folder is not given, it defaults to the current folder. Similarly, if a message is not given, it defaults to the current message. Hence, the message directive is similar to the <b>forw</b> command, except that the former uses the MIME rules for encapsulation rather than those specified in RFC 934. For example,</p>
 <pre>#forw +inbox 42 43 99</pre> <p>If you include a single message, it will be included directly as a content of type “message/rfc822”. If you include more than one message, then <b>mhbuild</b> will add a content of type “multipart/digest” and include each message as a subpart of this content.</p>
<p>If you are using this directive to include more than one message, you may use the <b>-rfc934mode</b> switch. This switch will indicate that <b>mhbuild</b> should attempt to utilize the MIME encapsulation rules in such a way that the “multipart/digest” that is created is (mostly) compatible with the encapsulation specified in RFC 934. If given, then RFC 934 compliant user-agents should be able to burst the message on reception -- providing that the messages being encapsulated do not contain encapsulated messages themselves. The drawback of this approach is that the encapsulations are generated by placing an extra newline at the end of the body of each message.</p>
<p>The “begin” directive is used to create a multipart content. When using the “begin” directive, you must specify at least one content between the begin and end pairs.</p>
 <pre>#begin
This will be a multipart with only one part.
#end</pre> <p>If you use multiple directives in a composition draft, <b>mhbuild</b> will automatically encapsulate them inside a multipart content. Therefore the “begin” directive is only necessary if you wish to use nested multiparts, or create a multipart message containing only one part.</p>
<p>For all of these directives, the user may include a brief description of the content between the “[” character and the “]” character. This description will be copied into the “Content-Description” header when the directive is processed.</p>
 <pre>#forw [important mail from Bob] +bob 1 2 3 4 5</pre> <p>Similarly, a disposition string may optionally be provided between “{” and “}” characters; it will be copied into the “Content-Disposition” header when the directive is processed. If a disposition string is provided that does not contain a filename parameter, and a filename is provided in the directive, it will be added to the “Content-Disposition” header. For example, the following directive:</p>
 <pre>#text/plain; charset=iso-8859-1 &lt;&gt;{attachment} /tmp/summary.txt</pre> <p>creates these message part headers:</p>
 <pre>Content-Type: text/plain; charset=&quot;iso-8859-1&quot;
Content-Disposition: attachment; filename=&quot;summary.txt&quot;</pre> <p>By default, <b>mhbuild</b> will generate a unique “Content-ID:” for each directive, corresponding to each message part; however, the user may override this by defining the ID using the “&lt;” and “&gt;” characters. The <b>-nocontentid</b> switch suppresses creation of all “Content-ID:” headers, even in the top level of the message.</p>
<p>Normally <b>mhbuild</b> will choose an appropriate Content-Transfer-Encoding based on the content and the MIME Content-Type. However, you can override that in an <b>mhbuild</b> directive by specifying “*” and the encoding. Acceptable encoding values are “8bit”, “qp” (for quoted-printable), and “b64” (for base64 encoding). It should be noted that undesired results may occur if 8bit or quoted-printable is selected for binary content, due to the translation between Unix line endings and the line endings use by the mail transport system.</p>
<p>In addition to the various directives, plaintext can be present. Plaintext is gathered, until a directive is found or the draft is exhausted, and this is made to form a text content. If the plaintext must contain a “#” at the beginning of a line, simply double it, e.g.,</p>

<p>##when sent, this line will start with only one #</p>
<p>If you want to end the plaintext prior to a directive, e.g., to have two plaintext contents adjacent, simply insert a line containing a single “#” character, e.g.,</p>
 <pre>this is the first content
#
and this is the second</pre> <p>Finally, if the plaintext starts with a line of the form:</p>

<p>Content-Description: text</p>
<p>then this will be used to describe the plaintext content. You MUST follow this line with a blank line before starting your text.</p>
<p>By default, plaintext is captured as a text/plain content. You can override this by starting the plaintext with “#&lt;” followed by a content-type specification. For example, e.g.,</p>
 <pre>#&lt;text/enriched
this content will be tagged as text/enriched
#
and this content will be tagged as text/plain
#
#&lt;application/x-patch [this is a patch]
and this content will be tagged as application/x-patch</pre> <p>Note that if you use the “#&lt;” plaintext-form, then the content-description must be on the same line which identifies the content type of the plaintext.</p>
<p>When composing a text content, you may indicate the relevant character set by adding the “charset” parameter to the directive.</p>

<p>#&lt;text/plain; charset=iso-8859-5</p>
<p>If a text content contains any 8-bit characters (characters with the high bit set) and the character set is not specified as above, then <b>mhbuild</b> will assume the character set is of the type given by the standard <i><a href="/docs/linux/man/1-locale/">locale</a></i>(1) environment variables. If these environment variables are not set, then the character set will be labeled as “x-unknown”.</p>
<p>If a text content contains only 7-bit characters and the character set is not specified as above, then the character set will be labeled as “us-ascii”.</p>
<p>By default text content with the high bit set is encoded with an 8-bit Content-Transfer-Encoding. If the text has lines longer than the value of <b>-maxunencoded</b> (which defaults to 78) then the text is encoded using the quoted-printable encoding.</p>
<p>The <b>-headerencoding</b> switch will indicate which algorithm to use when encoding any message headers that contain 8-bit characters. The valid arguments are <i>base64</i> for base-64 encoding, <i>quoted</i> for quoted-printable encoding, and <i>utf-8</i> which requires that all 8-bit header field bodies be encoded as UTF-8 (RFC 6530) and that the message be sent to a SMTP server that supports SMTPUTF8 (RFC 6531). The <b>-autoheaderencoding</b> switch instructs <b>mhbuild</b> to automatically pick the encoding, either base64 or quoted-printable, that results in a shorter encoded string.</p>
<p>Putting this all together, here is an example of a more complex message draft, which will expand into a multipart/mixed message containing five parts:</p>
 <pre>To: nobody@nowhere.org
cc:
Subject: Look and listen to me!
--------
The first part will be text/plain
#&lt;text/enriched
The second part will be text/enriched
#
This third part will be text/plain
#audio/basic [silly giggle]  \
    |raw2audio -F &lt; /usr/lib/sounds/giggle.au
#image/gif   [photo of foobar] \
                    /home/foobar/lib/picture.gif</pre> <h3>Transfer Encodings</h3>
<p>After <b>mhbuild</b> constructs the new MIME message by parsing directives, including files, etc., it scans the contents of the message to determine which transfer encoding to use. It will check for 8-bit data, long lines, spaces at the end of lines, and clashes with multipart boundaries. It will then choose a transfer encoding appropriate for each content type.</p> <h3>Invoking mhbuild</h3>
<p>Typically, <b>mhbuild</b> is invoked by the <b>whatnow</b> program. This command will expect the body of the draft to be formatted as an <b>mhbuild</b> composition file. Once you have composed this input file using a command such as <b>comp</b>, <b>forw</b>, or <b>repl</b>, you invoke <b>mhbuild</b> at the “What now” prompt with</p>

<p>What now? mime</p>
<p>prior to sending the draft. This will cause <b>whatnow</b> to execute <b>mhbuild</b> to translate the composition file into MIME format.</p>
<p>Normally it is an error to invoke <b>mhbuild</b> on a file that is already in MIME format. The <b>-auto</b> switch will cause <b>mhbuild</b> to exit without error if the input file already has valid MIME headers. The use of <b>-auto</b> also enables the <b>-nodirectives</b> switch.</p>
<p>Finally, you should consider adding this line to your profile:</p>

<p>lproc: show</p>
<p>This way, if you decide to <b>list</b> after invoking <b>mime</b>, the command</p>

<p>What now? list</p>
<p>will work as you expect.</p>
<p>The <b>-dist</b> switch is intended to be used by <b>dist</b>. It will cause mhbuild to not generate any MIME headers in the composition file (such as “MIME-Version” or “Content-Type”), but it will still encode message headers according to RFC 2047.</p> <h3>User Environment</h3>
<p>Because the environment in which <b>mhbuild</b> operates may vary for a user, <b>mhbuild</b> will look for the environment variable MHBUILD. If present, this specifies the name of an additional user profile which should be read. Hence, when a user logs in on a particular machine, this environment variable should be set to refer to a file containing definitions useful on that machine.</p>
<p>Finally, <b>mhbuild</b> will attempt to consult</p>

<p>/etc/nmh/mhn.defaults</p>
<p>if it exists.</p>
<p>See &quot;Profile Lookup&quot; in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5) for the profile search order, and for how duplicate entries are treated.</p> <h3>Syntax of Composition Files</h3>
<p>The following is the formal syntax of a <b>mhbuild</b> “composition file”.</p>
 <pre>body         ::=     1*(content | EOL)
content      ::=     directive | plaintext
directive    ::=     &quot;#&quot; type &quot;/&quot; subtype
                         0*(&quot;;&quot; attribute &quot;=&quot; value)
                         [ &quot;(&quot; comment &quot;)&quot; ]
                         [ &quot;&lt;&quot; id &quot;&gt;&quot; ]
                         [ &quot;[&quot; description &quot;]&quot; ]
                         [ &quot;{&quot; disposition &quot;}&quot; ]
                         [ &quot;*8bit&quot; | &quot;*qp&quot; | &quot;*b64&quot; ]
                         [ filename ]
                         EOL
                   | &quot;#@&quot; type &quot;/&quot; subtype
                         0*(&quot;;&quot; attribute &quot;=&quot; value)
                         [ &quot;(&quot; comment &quot;)&quot; ]
                         [ &quot;&lt;&quot; id &quot;&gt;&quot; ]
                         [ &quot;[&quot; description &quot;]&quot; ]
                         [ &quot;{&quot; disposition &quot;}&quot; ]
                         [ &quot;*8bit&quot; | &quot;*qp&quot; | &quot;*b64&quot; ]
                         external-parameters
                         EOL
                   | &quot;#forw&quot;
                         [ &quot;&lt;&quot; id &quot;&gt;&quot; ]
                         [ &quot;[&quot; description &quot;]&quot; ]
                         [ &quot;{&quot; disposition &quot;}&quot; ]
                         [ &quot;+&quot;folder ] [ 0*msg ]
                         EOL
                   | &quot;#begin&quot;
                           [ &quot;&lt;&quot; id &quot;&gt;&quot; ]
                           [ &quot;[&quot; description &quot;]&quot; ]
                           [ &quot;{&quot; disposition &quot;}&quot; ]
                           [   &quot;alternative&quot;
                             | &quot;parallel&quot;
                             | something-else    ]
                           EOL
                         1*body
                     &quot;#end&quot; EOL
plaintext    ::=     [ &quot;Content-Description:&quot;
                           description EOL EOL ]
                         1*line
                     [ &quot;#&quot; EOL ]
                   | &quot;#&lt;&quot; type &quot;/&quot; subtype
                         0*(&quot;;&quot; attribute &quot;=&quot; value)
                         [ &quot;(&quot; comment &quot;)&quot; ]
                         [ &quot;[&quot; description &quot;]&quot; ]
                         [ &quot;{&quot; disposition &quot;}&quot; ]
                         [ &quot;*8bit&quot; | &quot;*qp&quot; | &quot;*b64&quot; ]
                         EOL
                         1*line
                     [ &quot;#&quot; EOL ]
line         ::=     &quot;##&quot; text EOL
                     -- interpreted as &quot;#&quot;text EOL
                   | text EOL</pre> <h2>FILES</h2>
<p><b>mhbuild</b> looks for additional user profile files and <i>mhn.defaults</i> in multiple locations: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p>

<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd> 
<dt>$MHBUILD</dt> 
<dd>Additional profile entries.</dd> 
<dt>/etc/nmh/mhn.defaults</dt> 
<dd>System default MIME profile entries.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To determine the user's nmh directory.</dd> 
<dt>Current-Folder:</dt> 
<dd>To find the default current folder.</dd> 
<dt>mhbuild-compose-<i>type*</i>:</dt> 
<dd>Template for composing contents.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mhlist/">mhlist</a></i>(1), <i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1), <i><a href="/docs/linux/man/1-mhstore/">mhstore</a></i>(1)</p>
<p><i>Multipurpose Internet Mail Extensions (MIME) Part One: Format of Internet Message Bodies</i> (RFC 2045)</p>
<p><i>Multipurpose Internet Mail Extensions (MIME) Part Two: Media Types</i> (RFC 2046)</p>
<p><i>Multipurpose Internet Mail Extensions (MIME) Part Three: Message Header Extensions for Non-ASCII Text</i> (RFC 2047)</p>
<p><i>Internet Message Format</i> (RFC 5322)</p>
<p><i>MIME Parameter Value and Encoded Word Extensions: Character Sets, Languages, and Continuations</i> (RFC 2231)</p>
<p><i>Proposed Standard for Message Encapsulation</i> (RFC 934)</p>
<p><i>Definition of the URL MIME External-Body Access-Type</i> (RFC 2017)</p>
<p><i>Overview and Framework for Internationalized Email</i> (RFC 6530)</p>
<p><i>SMTP Extension for Internationalized Email</i> (RFC 6531)</p> <h2>DEFAULTS</h2>
<pre>-noauto
-autoheaderencoding
-contentid
-headers
-maxunencoded 78
-nodisposition
-norfc934mode
-noverbose
-realsize</pre> <h2>DEFAULTS (with -auto)</h2>
<pre>-autoheaderencoding
-contentid
-headers
-maxunencoded 78
-nodisposition
-norfc934mode
-noverbose
-realsize
-nodirectives</pre>
