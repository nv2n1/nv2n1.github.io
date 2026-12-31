---

title: "sendfiles(1)"
name: "sendfiles"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sendfiles/"
description: "sendfiles – send multiple files by MIME message with nmh"
---

<p>sendfiles – send multiple files by MIME message with nmh</p> <h2>SYNOPSIS</h2>
<pre><code>sendfiles [-help] [-version] [-compress bzip2 | compress | gzip | lzma | none]
[-from sender]
-to recipient -subject subject | recipient subject
file/directory1 [file/directory2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>The shell script <b>sendfiles</b> is used to send a collection of files and directories via electronic mail.</p>
<p><b>sendfiles</b> will archive the files and directories you name with the <b>tar</b> command, and then mail the compressed archive to the “recipient” with the given “subject”.</p>
<p>The <b>-to</b> switch specifies the recipient. The <b>-subject</b> switch specifies the subject. Alternatively, these two required values can be provided without their corresponding switch names.</p>
<p>The <b>-from</b> switch can, and should, be used to specify the sender's mailbox (name and email address). Alternatively, the <b>PERSON</b> environment variable can be used for the same purpose. If neither is used, <b>sendfiles</b> will supply a “From:” header field using the sender's local mailbox, see <i>localmbox</i> in <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5).</p>
<p>The <b>-compress</b> command line switch can be used to override the run-time determination of the compression program by <b>sendfiles</b>. <b>-compress</b> <i>none</i> (alternatively, <b>-none</b>) disables compression.</p> <h3>Extracting the Received Files</h3>
<p>When the message is received, invoke <b>mhstore</b> once for the received message. The default is for <b>mhstore</b> to write the archive to a file where you can subsequently uncompress and untar it. For instance:</p>
 <pre>$ mhlist -verbose 9
 msg part  type/subtype             size description
   9       application/octet-stream 118K
             (extract with uncompress | tar xvpf -)
             type=tar
             conversions=compress
$ mhstore 9
$ uncompress &lt; 9.tar.Z | tar xvpf -</pre> <p>Alternately, by using the <b>-auto</b> switch, <b>mhstore</b> will automatically do the extraction for you:</p>
 <pre>$ mhlist -verbose 9
 msg part  type/subtype             size description
   9       application/octet-stream 118K
             (extract with uncompress | tar xvpf -)
             type=tar
             conversions=compress
$ mhstore -auto 9
-- tar listing appears here as files are extracted</pre> <p>As the second <b>tar</b> listing is generated, the files are extracted. A prudent user will never put <b>-auto</b> in the <i>.mh_profile</i> file. The correct procedure is to first use <b>mhlist</b> to find out what will be extracted. Then <b>mhstore</b> can be invoked with <b>-auto</b> to perform the extraction.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1), <i><a href="/docs/linux/man/1-mhlist/">mhlist</a></i>(1), <i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1), <i><a href="/docs/linux/man/1-mhstore/">mhstore</a></i>(1), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5)</p>
<p><i>Proposed Standard for Message Encapsulation</i> (RFC 934)</p> <h2>DEFAULTS</h2>
<pre>`<b>-delay 0</b>'
`<b>-from localmbox</b>'</pre> <h2>CONTEXT</h2>
<p>None</p>
