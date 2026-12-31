---

title: "mhstore(1)"
name: "mhstore"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhstore/"
description: "mhstore – store contents of nmh MIME messages into files"
---

<p>mhstore – store contents of nmh MIME messages into files</p> <h2>SYNOPSIS</h2>
<pre><code>mhstore [-help] [-version] [+folder] [msgs] [-file file] [-outfile outfile] [-part number] ... [-type content] ... [-prefer content] ... [-noprefer] [-auto | -noauto] [-clobber always | auto | suffix | ask | never] [-verbose | -noverbose]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mhstore</b> command allows you to store the contents of a collection of MIME (multi-media) messages into files or other messages.</p>
<p><b>mhstore</b> manipulates multi-media messages as specified in RFC 2045 to RFC 2049.</p>
<p>By default, <b>mhstore</b> will store all the parts of each message. Each part will be stored in a separate file. The header fields of the message are not stored. By using the <b>-part</b>, <b>-type</b>, and <b>-prefer</b> switches, you may limit and reorder the set of parts to be stored, based on part number and/or content type.</p>
<p>The <b>-file</b> <i>file</i> switch directs <b>mhstore</b> to use the specified file as the source message, rather than a message from a folder. If you specify this file as “-”, then <b>mhstore</b> will accept the source message on the standard input. Note that the file, or input from standard input, should be a validly formatted message, just like any other <b>nmh</b> message. It should <i>not</i> be in mail drop format (to convert a file in mail drop format to a folder of <b>nmh</b> messages, see <i><a href="/docs/linux/man/1-inc/">inc</a></i>(1)).</p>
<p>A part specification consists of a series of numbers separated by dots. For example, in a multipart content containing three parts, these would be named as 1, 2, and 3, respectively. If part 2 was also a multipart content containing two parts, these would be named as 2.1 and 2.2, respectively. Note that the <b>-part</b> switch is effective only for messages containing a multipart content. If a message has some other kind of content, or if the part is itself another multipart content, the <b>-part</b> switch will not prevent the content from being acted upon.</p>
<p>The <b>-type</b> switch can also be used to restrict (or, when used in conjunction with <b>-part</b>, to further restrict) the selection of parts according to content type. One or more <b>-type</b> switches part will only select the first match from a multipart/alternative, even if there is more than one subpart that matches (one of) the given content type(s).</p>
<p>Using either <b>-part</b> or <b>-type</b> switches alone will cause either to select the part(s) they match. Using them together will select only the part(s) matched by both (sets of) switches. In other words, the result is the intersection, and not the union, of their separate match results.</p>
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
<p>The <b>-prefer</b> switch will alter the part-ordering of multipart/alternative MIME sections in order to override the sender-imposed default ordering. The <b>-prefer</b> switch is functionally most important for <b>mhshow</b>, but is also implemented in <b>mhlist</b> and <b>mhstore</b> to make common part-numbering possible across all three programs. The last of multiple <b>-prefer</b> switches will have the highest priority. This allows the command line switches to override profile entries. See <i><a href="/docs/linux/man/1-mhlist/">mhlist</a></i>(1) and <i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1) for more information on <b>-prefer</b>.</p>
<p>The <b>-noprefer</b> switch will cancel any previous <b>-prefer</b> switches.</p> <h3>Storing the Contents</h3>
<p><b>mhstore</b> will store the contents of the named messages in “native” (decoded) format. Two things must be determined: the directory in which to store the content, and the filenames. Files are written in the directory given by the “nmh-storage” profile entry, e.g.,</p>

<p>nmh-storage: /tmp</p>
<p>If this entry isn't present, the current working directory is used.</p>
<p>If the <b>-outfile</b> switch is given, its argument is used for the filename to store all of the content, with “-” indicating standard output. If the <b>-auto</b> switch is given, then <b>mhstore</b> will check if the message contains information indicating the filename that should be used to store the content. This information should be specified as the “filename” attribute in the “Content-Disposition” header or as the “name” attribute in the “Content-Type” header for the content you are storing. For security reasons, this filename will be ignored if it begins with the character `/', `.', `|', or `!', or if it contains the character `%'. We also recommend using a “nmh-storage” profile entry or a <b>-clobber</b> switch setting other than the default of “always” to avoid overwriting existing files.</p>
<p>If the <b>-auto</b> switch is not given (or is being ignored for security reasons) then <b>mhstore</b> will look in the user's profile for a “formatting string” to determine how the different contents should be stored. First, <b>mhstore</b> will look for an entry of the form:</p>

<p>mhstore-store-&lt;type&gt;/&lt;subtype&gt;</p>
<p>to determine the formatting string. If this isn't found, <b>mhstore</b> will look for an entry of the form:</p>

<p>mhstore-store-&lt;type&gt;</p>
<p>to determine the formatting string.</p>
<p>If the formatting string starts with a “+” character, then content is stored in the named folder. A formatting string consisting solely of a “+” character is interpreted to be the current folder.</p>
<p>If the formatting string consists solely of a “-” character, then the content is sent to the standard output.</p>
<p>If the formatting string starts with a `|', then it represents a command for <b>mhstore</b> to execute which should ultimately store the content. The content will be passed to the standard input of the command. Before the command is executed, <b>mhstore</b> will change to the appropriate directory, and any escapes (given below) in the formatting string will be expanded. The use of the “%a” sequence is not recommended because the user has no control over the Content-Type parameter data.</p>
<p>Otherwise, the formatting string will represent a pathname in which to store the content. If the formatting string starts with a `/', then the content will be stored in the full path given, else the file name will be relative to the value of “nmh-storage” or the current working directory. Any escapes (given below) will be expanded, except for the a-escape. Note that if “nmh-storage” is not an absolute path, it will be relative to the folder that contains the message(s).</p>
<p>A command or pathname formatting string may contain the following escapes. If the content isn't part of a multipart (of any subtype listed above) content, the p-escapes are ignored.</p>
 <pre>%a	Parameters from Content-Type  (only valid with command)
%m	Insert message number
%P	Insert part number with leading dot
%p	Insert part number without leading dot
%t	Insert content type
%s	Insert content subtype
%%	Insert character %</pre> <p>If no formatting string is found, <b>mhstore</b> will check to see if the content is application/octet-stream with parameter “type=tar”. If so, <b>mhstore</b> will choose an appropriate filename. If the content is not application/octet-stream, then <b>mhstore</b> will check to see if the content is a message. If so, <b>mhstore</b> will use the value “+”. As a last resort, <b>mhstore</b> will use the value “%m%P.%s”.</p>
<p>Example profile entries might be:</p>
 <pre>mhstore-store-text: %m%P.txt
mhstore-store-text: +inbox
mhstore-store-audio/basic: | raw2audio -e ulaw -s 8000 -c 1 &gt; %m%P.au
mhstore-store-image/jpeg: %m%P.jpg
mhstore-store-application/PostScript: %m%P.ps</pre> <p>The <b>-verbose</b> switch directs <b>mhstore</b> to print out the names of files that it stores. For backward compatibility, it is the default. The <b>-noverbose</b> switch suppresses these printouts.</p> <h3>Overwriting Existing Files</h3>
<p>The <b>-clobber</b> switch controls whether <b>mhstore</b> should overwrite existing files. The allowed values for this switch and corresponding behavior when <b>mhstore</b> encounters an existing file are:</p>
 <pre>always    Overwrite existing file (default)
auto      Create new file of form name-n.extension
suffix    Create new file of form name.extension.n
ask       Prompt the user to specify whether or not to overwrite
          the existing file
never     Do not overwrite existing file</pre> <p>With <i>auto</i> and <i>suffix</i>, <i>n</i> is the lowest unused number, starting from one, in the same form. If a filename does not have an extension (following a `.'), then <i>auto</i> and <i>suffix</i> create a new file of the form <i>name-n</i> and <i>name.n</i>, respectively. With <i>never</i> and <i>ask</i>, the exit status of <b>mhstore</b> will be the number of files that were requested but not stored.</p>
<p>With <i>ask</i>, if standard input is connected to a terminal, the user is prompted to respond <i>yes</i>, <i>no</i>, or <i>rename</i>, to whether the file should be overwritten. The responses can be abbreviated. If the user responds with <i>rename</i>, then <b>mhstore</b> prompts the user for the name of the new file to be created. If it is a relative path name (does not begin with `/'), then it is relative to the current directory. If it is an absolute or relative path to a directory that does not exist, the user will be prompted whether to create the directory. If standard input is not connected to a terminal, <i>ask</i> behaves the same as <i>always</i>.</p> <h3>External Access</h3>
<p>For contents of type message/external-body, <i>mhstore</i> supports these access-types:</p>
<ul> <li>afs</li> <li>anon-ftp</li> <li>ftp</li> <li>local-file</li> <li>mail-server</li> <li>url</li>
</ul>
<p>For the “anon-ftp” and “ftp” access types, <b>mhstore</b> will look for the “nmh-access-ftp” profile entry, e.g.,</p>

<p>nmh-access-ftp: myftp.sh</p>
<p>to determine the pathname of a program to perform the FTP retrieval. This program is invoked with these arguments:</p>
 <pre>domain name of FTP-site
username
password
remote directory
remote filename
local filename
“ascii” or “binary”</pre> <p>The program should terminate with an exit status of zero if the retrieval is successful, and a non-zero exit status otherwise.</p>
<p>For the “url” access types, <b>mhstore</b> will look for the “nmh-access-url” profile entry, e.g.,</p>

<p>nmh-access-url: curl -L</p>
<p>to determine the program to use to perform the HTTP retrieval. This program is invoked with one argument: the URL of the content to retrieve. The program should write the content to standard out, and should terminate with a status of zero if the retrieval is successful and a non-zero exit status otherwise.</p> <h3>User Environment</h3>
<p>Because the environment in which <b>mhstore</b> operates may vary for different machines, <b>mhstore</b> will look for the environment variable MHSTORE . If present, this specifies the name of an additional user profile which should be read. Hence, when a user logs in on a particular machine, this environment variable should be set to refer to a file containing definitions useful for that machine. Finally, <b>mhstore</b> will attempt to consult</p>

<p>/etc/nmh/mhn.defaults</p>
<p>which is created automatically during <b>nmh</b> installation.</p>
<p>See &quot;Profile Lookup&quot; in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5) for the profile search order, and for how duplicate entries are treated.</p> <h2>EXAMPLES</h2> <h3>Decoding RFC 2047-encoded file names</h3>
<p>The improper RFC 2047 encoding of file name parameters can be replaced with correct RFC 2231 encoding using <b>mhfixmsg</b>, either permanently or ephemerally, e.g.,</p>
 <pre>mhfixmsg -outfile - | mhstore -auto -clobber ask -file -</pre> <p>The <b>-clobber</b><i>ask</i> is not necessary, though recommended to avoid silently overwriting an existing file.</p> <h2>FILES</h2>
<p><b>mhstore</b> looks for additional profile files in multiple locations: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p>

<pre>^$HOME/.mh_profile~^The user profile
^$MHSTORE~^Additional profile entries
^/etc/nmh/mhn.defaults~^System default MIME profile entries</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^nmh-access-ftp:~^Program to retrieve contents via FTP
^nmh-access-url:~^Program to retrieve contents via HTTP
^nmh-storage~^Directory to store contents
^mhstore-store-&lt;type&gt;*~^Template for storing contents</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1), <i><a href="/docs/linux/man/1-mhfixmsg/">mhfixmsg</a></i>(1), <i><a href="/docs/linux/man/1-mhlist/">mhlist</a></i>(1), <i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1), <i><a href="/docs/linux/man/1-sendfiles/">sendfiles</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to cur
`<b>-noauto</b>'
`<b>-clobber always</b>'
`<b>-verbose</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The last message selected will become the current message.</p> <h2>BUGS</h2>
<p>Partial messages contained within a multipart content are not reassembled.</p>
