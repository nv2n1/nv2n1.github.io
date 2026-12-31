---

title: "mhshow(1)"
name: "mhshow"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhshow/"
description: "mhshow – display nmh MIME messages"
---

<p>mhshow – display nmh MIME messages</p> <h2>SYNOPSIS</h2>
<pre><code>mhshow [-help] [-version] [+folder] [msgs] [-file file] [-part number] ... [-type content] ... [-prefer content] ... [-noprefer] [-concat | -noconcat] [-textonly | -notextonly] [-inlineonly | -noinlineonly] [-header | -noheader] [-form formfile] [-markform formfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mhshow</b> command displays contents of a MIME (multi-media) message, or collection of messages.</p>
<p><b>mhshow</b> manipulates multi-media messages as specified in RFC 2045 to RFC 2049. Currently <b>mhshow</b> only supports encodings in message bodies, and does not support the encoding of message headers as specified in RFC 2047.</p>
<p>By default, <b>mhshow</b> will display only the text parts of a message that are not marked as attachments. This behavior can be changed by the <b>-notextonly</b> and <b>-noinlineonly</b> switches. In addition, by using the <b>-part</b>, <b>-type</b>, and <b>-prefer</b> switches, you may limit and reorder the set of parts to be displayed, based on part number and/or content type. The inclusion of any <b>-part</b> or <b>-type</b> switches will override the default settings of <b>-textonly</b> and <b>-inlineonly</b>.</p>
<p>The <b>-header</b> switch controls whether <b>mhshow</b> will print a message separator header before each message that it displays. The header format can be controlled using <b>-headerform</b>, to specify a file containing <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) instructions. A copy of the built-in default headerform can be found in /etc/nmh/mhshow.header, for reference. In addition to the normal set of <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) instructions, a &quot;%{folder}&quot; escape provides a string representing the current folder.</p>
<p>By default, <b>mhshow</b> will concatenate all content under one pager. If you want each part to be displayed separately, you can override the default behavior with <b>-noconcat.</b></p>
<p>The <b>-file</b> <i>file</i> switch directs <b>mhshow</b> to use the specified file as the source message, rather than a message from a folder. If you specify this file as “-”, then <b>mhshow</b> will accept the source message on the standard input. Note that the file, or input from standard input, should be a validly formatted message, just like any other <b>nmh</b> message. It should <i>not</i> be in mail drop format (to convert a file in mail drop format to a folder of <b>nmh</b> messages, see <i><a href="/docs/linux/man/1-inc/">inc</a></i>(1)).</p>
<p>The <b>-part</b> switch can be given (one or more times) to restrict the set of subparts that will be displayed. (Obviously with no <b>-part</b> switches, all parts will be considered.) If a <b>-part</b> switch specifies a specific subpart (i.e., a &quot;leaf&quot; in the tree of MIME parts), then that part will always be displayed. If a <b>-part</b> switch references a multipart/alternative part, then (in the absence of a <b>-type</b> switch) only the default subpart of that multipart will be displayed.</p>
<p>A part specification consists of a series of numbers separated by dots. For example, in a multipart content containing three parts, these would be named as 1, 2, and 3, respectively. If part 2 was also a multipart content containing two parts, these would be named as 2.1 and 2.2, respectively. Note that the <b>-part</b> switch is effective only for messages containing a multipart content. If a message has some other kind of content, or if the part is itself another multipart content, the <b>-part</b> switch will not prevent the content from being acted upon.</p>
<p>The <b>-type</b> switch can also be used to restrict (or, when used in conjunction with <b>-part</b>, to further restrict) the display of parts according to content type. One or more <b>-type</b> switches part will only select the first match from a multipart/alternative, even if there is more than one subpart that matches (one of) the given content type(s).</p>
<p>Using either <b>-part</b> or <b>-type</b> switches alone will cause either switch to select the part(s) they match. Using them together will select only the part(s) matched by both (sets of) switches. In other words, the result is the intersection, and not the union, of their separate match results.</p>
<p>A content specification consists of a content type and a subtype. The initial list of “standard” content types and subtypes can be found in RFC 2046.</p>
<p>A list of commonly used contents is briefly reproduced here:</p>
 <pre>Type	Subtypes
----	--------
text	plain, enriched
multipart	mixed, alternative, digest, parallel
message	rfc822, external-body
application	octet-stream, postscript
image	jpeg, gif, png
audio	basic
video	mpeg</pre> <p>A legal MIME message must contain a subtype specification.</p>
<p>To specify a content, regardless of its subtype, just use the name of the content, e.g., “audio”. To specify a specific subtype, separate the two with a slash, e.g., “audio/basic”. Note that regardless of the values given to the <b>-type</b> switch, a multipart content (of any subtype listed above) is always acted upon. Further note that if the <b>-type</b> switch is used, and it is desirable to act on a message/external-body content, then the <b>-type</b> switch must be used twice: once for message/external-body and once for the content externally referenced.</p>
<p>In the absence of <b>-prefer</b>, <b>mhshow</b> will select the &quot;best&quot; displayable subpart from multipart/alternative content. The <b>-prefer</b> switch can be used (one or more times, in order of ascending preference) to let MH know which content types from a multipart/alternative MIME part are preferred by the user, in order to override the default selection for display. For example, mail is often sent containing both plaintext and HTML-formatted versions of the same content, and the HTML version is usually indicated to be the &quot;best&quot; format for viewing. Using “-prefer text/plain” will cause the plaintext version to be displayed if possible, but still allow display of the HTML part if there is no plaintext subpart available. Using “-prefer text/plain -prefer image/png” would add a preference for PNG images, which might or might not ever appear in the same multipart/alternative section with text/plain. Implementation note: RFC 2046 requires that the subparts of a multipart/alternative be ordered according to &quot;faithfulness to the original content&quot;, and MH by default selects the subpart ranked most &quot;faithful&quot; by that ordering. The <b>-prefer</b> switch reorders the alternative parts (only internally, never changing the message file) to move the user's preferred part(s) to the &quot;most faithful&quot; position. Thus, when viewed by <b>mhlist</b>, the ordering of multipart/alternative parts will appear to change when invoked with or without various <b>-prefer</b> switches. Since the last of multiple <b>-prefer</b> options &quot;wins&quot;, a <b>-prefer</b> on the command line will override any in a profile entry.</p>
<p>The <b>-noprefer</b> switch will cancel any previous <b>-prefer</b> switches.</p> <h3>Unseen Sequence</h3>
<p>If the profile entry “Unseen-Sequence” is present and non-empty, then <b>mhshow</b> will remove each of the messages shown from each sequence named by the profile entry.</p> <h3>Showing the Contents</h3>
<p>The headers of each message are displayed with the <i>mhlproc</i> (usually <b>mhl</b>), using the standard format file, <i>mhl.headers</i>. You may specify an alternative format file with the <b>-form</b> <i>formfile</i> switch. If the format file <i>mhl.null</i> is specified, then the display of the message headers is suppressed.</p>
<p>Next, the contents are extracted from the message and are stored in a temporary file. Usually, the name of the temporary file is the word “mhshow” followed by a string of characters. Occasionally, the method used to display a content (described next), requires that the file end in a specific suffix. For example, the <b>soffice</b> command (part of the StarOffice package) can be used to display Microsoft Word content, but it uses the suffix to determine how to display the file. If no suffix is present, the file is not correctly loaded. Similarly, older versions of the <b>gs</b> command append a “.ps” suffix to the filename if one was missing. As a result, these cannot be used to read the default temporary file.</p>
<p>To get around this, your profile can contain lines of the form:</p>

<p>mhshow-suffix-&lt;type&gt;/&lt;subtype&gt;: &lt;suffix&gt;</p>
<p>or</p>

<p>mhshow-suffix-&lt;type&gt;: &lt;suffix&gt;</p>
<p>to specify a suffix which can be automatically added to the temporary file created for a specific content type. For example, the following lines might appear in your profile:</p>
 <pre>mhshow-suffix-text: .txt
mhshow-suffix-application/msword: .doc
mhshow-suffix-application/PostScript: .ps</pre> <p>to automatically append a suffix to the temporary files.</p>
<p>The matching with the content type identifier is case-insensitive, both in mhshow-suffix-&lt;type&gt; and mhshow-show-&lt;type&gt; (below) profile entries.</p>
<p>The method used to display the different contents in the messages bodies will be determined by a “display string”. To find the display string, <b>mhshow</b> will first search your profile for an entry of the form:</p>

<p>mhshow-show-&lt;type&gt;/&lt;subtype&gt;</p>
<p>If this isn't found, <b>mhshow</b> will search for an entry of the form:</p>

<p>mhshow-show-&lt;type&gt;</p>
<p>to determine the display string.</p>
<p>If a display string is found, any escapes (given below) will be expanded. The result will be executed under “/bin/sh”, with the standard input set to the content.</p>
<p>The display string may contain the following escapes:</p>
 <pre>%a	   Insert parameters from Content-Type field
%{parameter} Insert the parameter value from the Content-Type field
%f	   Insert filename containing content
%F	   %f, and stdin is terminal not content
%l	   display listing prior to displaying content
%s	   Insert content subtype
%d	   Insert content description
%%	   Insert the character %</pre> <p><b>mhshow</b> will execute at most one display string at any given time, and wait for the current display string to finish execution before executing the next display string.</p>
<p>The {parameter} escape is typically used in a command line argument that should only be present if it has a non-null value. It is highly recommended that the entire escape be wrapped in double quotes. Shell parameter expansion can construct the argument only when it is non-null, e.g.,</p>
 <pre>mhshow-show-text/html: charset=&quot;%{charset}&quot;;
  w3m ${charset:+-I $charset} -T text/html %F</pre> <p>That example also shows the use of indentation to signify continuation: the two text lines combine to form a single entry. Note that when dealing with text that has been converted internally by <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3), the “charset” parameter will reflect the target character set of the text, rather than the original character set in the message.</p>
<p>Note that if the content being displayed is multipart, but not one of the subtypes listed above, then the f- and F-escapes expand to multiple filenames, one for each subordinate content. Furthermore, stdin is not redirected from the terminal to the content.</p>
<p>If a display string is not found, <b>mhshow</b> behaves as if these profile entries were supplied and supported:</p>
 <pre>mhshow-show-text/plain: %lmoreproc %F
mhshow-show-message/rfc822: %lshow -file %F</pre> <p>Note that “moreproc” is not supported in user profile display strings.</p>
<p>If a subtype of type text doesn't have a profile entry, it will be treated as text/plain.</p>
<p><b>mhshow</b> has default methods for handling multipart messages of subtype mixed, alternative, parallel, and digest. Any unknown subtype of type multipart (without a profile entry), will be treated as multipart/mixed.</p>
<p>If none of these apply, then <b>mhshow</b> will check to see if the message has an application/octet-stream content with parameter “type=tar”. If so, <b>mhshow</b> will use an appropriate command. If not, <b>mhshow</b> will complain.</p>
<p>Example entries might be:</p>
 <pre>mhshow-show-audio/basic: raw2audio 2&gt;/dev/null | play
mhshow-show-image: xv %f
mhshow-show-application/PostScript: lpr -Pps</pre> <p>If an f- or F-escape is not quoted with single quotes, its expansion will be wrapped with single quotes.</p>
<p>Finally, <b>mhshow</b> will process each message serially -- it won't start showing the next message until all the commands executed to display the current message have terminated.</p> <h3>Showing Alternate Character Sets</h3>
<p>If <b>mhshow</b> was built with <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3), then all text/plain parts of the message(s) will be displayed using the character set of the current locale. See <i><a href="/docs/linux/man/1-mhparam/">mhparam</a></i>(1) for how to determine whether your <b>nmh</b> installation includes <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3) support. To convert text parts other than text/plain, or if <b>mhshow</b> was not built with <i>iconv</i>, an external program can be used, as described next.</p>
<p>Because a content of type text might be in a non-ASCII character set, when <b>mhshow</b> encounters a “charset” parameter for this content, it checks if your terminal can display this character set natively. <b>mhshow</b> checks this by examining the current character set defined by the <i><a href="/docs/linux/man/1-locale/">locale</a></i>(1) environment variables. If the value of the locale character set is equal to the value of the charset parameter, then <b>mhshow</b> assumes it can display this content without any additional setup. If the locale is not set properly, <b>mhshow</b> will assume a value of “US-ASCII”. If the character set cannot be displayed natively, then <b>mhshow</b> will look for an entry of the form:</p>

<p>mhshow-charset-&lt;charset&gt;</p>
<p>which should contain a command creating an environment to render the character set. This command string should containing a single “%s”, which will be filled-in with the command to display the content.</p>
<p>Example entries might be:</p>

<p>mhshow-charset-iso-8859-1: xterm -fn '-*-*-medium-r-normal-*-*-120-*-*-c-*-iso8859-*' -e %s</p>
<p>or</p>

<p>mhshow-charset-iso-8859-1: '%s'</p>
<p>The first example tells <b>mhshow</b> to start <b>xterm</b> and load the appropriate character set for that message content. The second example tells <b>mhshow</b> that your pager (or other program handling that content type) can handle that character set, and that no special processing is needed beforehand.</p>
<p>Note that many pagers strip off the high-order bit, or have problems displaying text with the high-order bit set. However, the pager <b>less</b> has support for single-octet character sets. For example, messages encoded in the ISO-8859-1 character set can be viewed using <b>less</b>, with these environment variable settings:</p>
 <pre>LESSCHARSET latin1
LESS        -f</pre> <p>The first setting tells <b>less</b> to use the ISO-8859-1 definition to determine whether a character is “normal”, “control“, or “binary”. The second setting tells <b>less</b> not to warn you if it encounters a file that has non-ASCII characters. Then, simply set the <i>moreproc</i> profile entry to <b>less</b>, and it will get called automatically. (To handle other single-octet character sets, look at the <i><a href="/docs/linux/man/1-less/">less</a></i>(1) manual entry for information about the LESSCHARDEF environment variable.)</p> <h3>External Access</h3>
<p>For contents of type message/external-body, <b>mhshow</b> supports these access-types:</p>
<ul> <li>afs</li> <li>anon-ftp</li> <li>ftp</li> <li>local-file</li> <li>mail-server</li> <li>url</li>
</ul>
<p>For the “anon-ftp” and “ftp” access types, <b>mhshow</b> will look for the “nmh-access-ftp” profile entry, e.g.,</p>

<p>nmh-access-ftp: myftp.sh</p>
<p>to determine the pathname of a program to perform the FTP retrieval.</p>
<p>This program is invoked with these arguments:</p>
 <pre>domain name of FTP-site
username
password
remote directory
remote filename
local filename
“ascii” or “binary”</pre> <p>The program should terminate with an exit status of zero if the retrieval is successful, and a non-zero exit status otherwise.</p>
<p>For the “url” access-type, <b>mhshow</b> will look for the “nmh-access-url” profile entry. See <i><a href="/docs/linux/man/1-mhstore/">mhstore</a></i>(1) for more details.</p> <h3>User Environment</h3>
<p>Because the display environment in which <b>mhshow</b> operates may vary for different machines, <b>mhshow</b> will look for the environment variable MHSHOW. If present, this specifies the name of an additional user profile which should be read. Hence, when a user logs in on a particular display device, this environment variable should be set to refer to a file containing definitions useful for the given display device. Normally, only entries that deal with the methods to display different content type and subtypes</p>
 <pre>mhshow-show-&lt;type&gt;/&lt;subtype&gt;
mhshow-show-&lt;type&gt;</pre> <p>need be present in this additional profile. Finally, <b>mhshow</b> will attempt to consult</p>

<p>/etc/nmh/mhn.defaults</p>
<p>which is created automatically during <b>nmh</b> installation.</p>
<p>See &quot;Profile Lookup&quot; in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5) for the profile search order, and for how duplicate entries are treated.</p> <h3>Content-Type Marker</h3>
<p><b>mhshow</b> will display a marker containing information about the part being displayed next. The default marker can be changed using the <b>-markform</b> switch to specify a file containing <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) instructions to use when displaying the content marker. A copy of the default markform can be found in /etc/nmh/mhshow.marker, for reference. In addition to the normal set of <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) instructions, the following <i>component</i> escapes are supported:</p>
 <pre><i>Escape	Returns	Description</i>
part	string	MIME part number
content-type	string	MIME Content-Type of part
description	string	Content-Description header
disposition	string	Content disposition (attachment or inline)
ctype-&lt;PARAM&gt;	string	Value of &lt;PARAM&gt; from Content-Type header
cdispo-&lt;PARAM&gt;	string	Value of &lt;PARAM&gt; from
		Content-Disposition header
%(size)	integer	The size of the decoded part, in bytes
%(unseen)	boolean	Returns true for suppressed parts</pre><p>In this context, the %(unseen) function indicates whether <b>mhshow</b> has decided to not display a particular part due to the <b>-textonly</b> or <b>-inlineonly</b> switches.</p><p>All MIME parameters and the “Content-Description” header will have RFC 2231 decoding applied and be converted to the local character set.</p><h2>FILES</h2>
<p><b>mhshow</b> looks for all format files and mhn.defaults in multiple locations: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory, as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p>

<pre>^$HOME/.mh_profile~^The user profile
^$MHSHOW~^Additional profile entries
^/etc/nmh/mhn.defaults~^System default MIME profile entries
^/etc/nmh/mhl.headers~^The headers template
^/etc/nmh/mhshow.marker~^Example content marker
^/etc/nmh/mhshow.header~^Example message separator header</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^Unseen-Sequence:~^To name sequences denoting unseen messages
^mhlproc:~^Default program to display message headers
^nmh-access-ftp:~^Program to retrieve contents via FTP
^nmh-access-url:~^Program to retrieve contents via HTTP
^mhshow-charset-&lt;charset&gt;~^Template for environment to render character sets
^mhshow-show-&lt;type&gt;*~^Template for displaying contents
^moreproc:~^Default program to display text/plain content</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3), <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1), <i><a href="/docs/linux/man/1-mhl/">mhl</a></i>(1), <i><a href="/docs/linux/man/1-mhlist/">mhlist</a></i>(1), <i><a href="/docs/linux/man/1-mhparam/">mhparam</a></i>(1), <i><a href="/docs/linux/man/1-mhstore/">mhstore</a></i>(1), <i><a href="/docs/linux/man/1-sendfiles/">sendfiles</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to cur
`<b>-concat</b>'
`<b>-textonly</b>'
`<b>-inlineonly</b>'
`<b>-form mhl.headers</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The last message selected will become the current message.</p>
