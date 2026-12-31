---

title: "mime-construct(1)"
name: "mime-construct"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mime-construct/"
description: "mime-construct – construct and optionally mail MIME messages"
---

<p>mime-construct – construct and optionally mail MIME messages</p> <h2>SYNOPSIS</h2>
<p>mime-construct switch...</p><p>Sorry, it's hard to provide a meaningful synopsis. See the examples.</p><h2>DESCRIPTION</h2>
<p><b>mime-construct</b> constructs and (by default) mails MIME messages. It is entirely driven from the command line, it is designed to be used by other programs, or people who act like programs.</p> <h2>OPTIONS</h2> <h3>Global Settings</h3>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Turn debugging on.</dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and die.</dd> 
<dt><b>--output</b></dt> 
<dd>Don't mail the generated message, print it to stdout instead. This loses <b>--bcc</b> info.</dd> 
<dt><b>--subpart</b></dt> 
<dd>Generate a subpart which can be used in another MIME message, rather than a top-level MIME message itself. This turns on <b>--output</b> and changes some internal semantics a bit. See the examples.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit successfully, if this is the only arg. Otherwise, print the version and die.</dd>
</dl> <h3>Main Header</h3>
<p>These arguments add text to the top-level header of the message, or control who it gets sent to.</p>
<dl> 
<dt><b>--bcc</b> <i>address</i></dt> 
<dd>Add <i>address</i> to the recipient list. This doesn't actually add anything to the header, of course. If you're not actually mailing the message (if you use <b>--output</b> or <b>--subpart</b>) <b>--bcc</b> will have no effect.</dd> 
<dt><b>--cc</b> <i>address</i></dt> 
<dd>Add an address to the <b>Cc:</b> list.</dd> 
<dt><b>--embedded-to</b></dt> 
<dd>Send the message to the recipients already listed in the header, in addition to those given with <b>--to</b>, <b>--cc</b>, and <b>--bcc</b>. This makes sense if you use the <b>--header</b> switch to add your own <b>To:</b> or <b>Cc:</b>. In this case you probably don't want to use <b>--to</b> or <b>--cc</b> because they would create new headers rather than adding to the ones already in the message. <p>This switch passes the <b>-t</b> switch to sendmail (<b>mime-construct</b> doesn't try to parse the headers you provide), so it doesn't really do anything if you're not mailing the message.</p> </dd> 
<dt><b>--header</b> <i>str</i></dt> 
<dd>Add arbitrary text to the header. The <i>str</i> can be anything you like, including multiple lines. You can create invalid messages this way. If you include a blank line in the <i>str</i> you'll really screw up the message.</dd> 
<dt><b>--multipart</b> <i>str</i></dt> 
<dd>This specifies the multipart content type and options. The default is &quot;multipart/mixed&quot;. Don't include a &quot;boundary&quot; setting, that's supplied by <b>mime-construct</b>. <p>It's okay if you specify the <b>--multipart</b> type but the message turns out to be a single part, the type you supply will just be ignored.</p> </dd> 
<dt><b>--prelude</b> <i>str</i></dt> 
<dd>This adds <i>str</i> to the multipart prelude text. If you specify <b>--prelude</b> multiple times the <i>str</i>s will all be concatenated. <p>There isn't any default for this text. It seems to me that nowadays adding an explanation of MIME to the beginning of a message is like explaining how to use a seat buckle to people who are riding in an airplane.</p> <p>It's okay if you specify the <b>--prelude</b> but the message turns out to be a single part, the prelude you supply will just be ignored.</p> </dd> 
<dt><b>--subject</b> <i>str</i></dt> 
<dd>Specify the subject for the message.</dd> 
<dt><b>--to</b> <i>address</i></dt> 
<dd>Add an address to the <b>To:</b> list.</dd>
</dl> <h3>Per-part Header</h3>
<p>These switches control the per-part headers. If the message turns out not to be multipart they actually add data to the top level header.</p>
<p>Each of these applies only to the next part output. After each part is output they are reset to their default values. It doesn't make sense to use them without a following part, so <b>mime-construct</b> will sputter and die if you try to do that.</p>
<dl> 
<dt><b>--attachment</b> <i>name</i></dt> 
<dd>This adds a &quot;Content-Disposition: attachment&quot; header with the given <i>name</i> as the value of the &quot;filename&quot; attribute. It's just a convenience, since <b>mime-construct</b> is often used to send files as attachments. <p>Using <b>--attachment</b> <i>name</i> does not cause <b>mime-construct</b> to read any data from the file called <i>name</i>! It just uses that name in the header. The actual data which will go into this part of the message comes from one of the regular part output switches (given below).</p> <p>You might prefer to use the <b>--file-attach</b> switch, which does read from the <i>name</i>d file.</p> </dd> 
<dt><b>--encoding</b> <i>type</i></dt> 
<dd>This specifies the type of encoding you want this part to use. You normally shouldn't use this switch, though. If this switch isn't used <b>mime-construct</b> will choose an appropriate encoding. <p>The data you supply mustn't be encoded already, <b>mime-construct</b> will encode it according to the <i>type</i> you specify here. Valid encodings are <b>7bit</b>, <b>8bit</b>, <b>binary</b>, <b>quoted-printable</b>, and <b>base64</b>. It's easy to generate an illegal MIME message by specifying the encoding yourself.</p> </dd> 
<dt><b>--part-header</b> <i>str</i></dt> 
<dd>Add arbitrary text to the per-part header. The <i>str</i> can be anything you like, including multiple lines. You can create invalid messages this way. If you include a blank line in the <i>str</i> you'll really screw up the message.</dd> 
<dt><b>--type</b> <i>type</i></dt> 
<dd>Specify the content type for this part. If you don't specify a <b>--type</b> it defaults to &quot;text/plain&quot;. The <i>type</i> you supply can contain not only the type proper but also options. The whole thing will just be plopped onto the end of &quot;Content-Type:&quot; and stuck into the header. <p>You might prefer to use the <b>--file-auto</b> or <b>--file-attach</b> switches, which set the <b>--type</b> automatically based on a file's name.</p> </dd>
</dl> <h3>Part Output</h3>
<p>These switches add data to the body of the message. You use one of these for each for each part of a multipart message (or just one of them if the message isn't to be multipart).</p>
<dl> 
<dt><b>--file</b> <i>path</i></dt> 
 
<dt><b>--file-auto</b> <i>path</i></dt> 
 
<dt><b>--file-attach</b> <i>path</i></dt> 
 
<dt><b>--attach</b> <i>path</i></dt> 
 
<dt><b>--string</b> <i>str</i></dt> 
 
<dt><b>--body</b> <i>str</i></dt> 
<dd>Use the contents of the file <i>path</i> or the literal string <i>str</i> as the body of this part. <p><b>--file-auto</b> causes the Content-Type to be set based on the file's name, if possible.</p> <p><b>--file-attach</b> does that and sets the <b>--attachment</b> name as well.</p> <p>Be sure to include the trailing newline on <i>str</i> unless there really isn't supposed to be one. If you leave the trailing newline off the part will have to be encoded in &quot;base64&quot; (because &quot;quoted-printable&quot; has an artificial limitation which prevents it from being able to encode such a data stream).</p> <p><b>--attach</b> is an alias for <b>--file-attach</b>, and <b>--body</b> is an alias for <b>--string</b>.</p> </dd> 
<dt><b>--subpart-file</b> <i>path</i></dt> 
 
<dt><b>--subpart-string</b> <i>str</i></dt> 
<dd>Use either the contents of <i>path</i> or <i>str</i> itself as the body of this part, but treat it as a subpart. This means that the data contains both some headers and some text. It also means that you can't use <b>--type</b> or <b>--encoding</b> for this part. <p>Normally the <i>path</i> or <i>str</i> will have been generated by a different invocation of <b>mime-construct</b> which was given the <b>--subpart</b> switch.</p> </dd>
</dl>
<p>Arguments to switches which take a file name (such as <b>--file</b> and <b>--subpart-file</b>) can have some magic. If there is no file with the <i>path</i> supplied a regular Perl <b>open()</b> is done on it. See &quot;EXAMPLES&quot;.</p> <h2>EXAMPLES</h2>
<p>The examples assume that $nl contains a newline. The other variables used are I hope self-explanatory.</p>
<p>Send a simple message.</p>

<pre>    mime-construct --to &quot;$recip&quot; --subject 'hi there' --string &quot;$body&quot;
</pre>
<p>Send a message which is read from stdin.</p>

<pre>    fortune | mime-construct --to &quot;$recip&quot; --subject fortune --file -
</pre>
<p>Send a plain text part and attach a file, setting the file's content type and <b>--attachment</b> name automatically.</p>

<pre>    mime-construct --to &quot;$recip&quot; --subject &quot;$file&quot; \
        --string &quot;Here's the file I told you about.$nl&quot; \
        --file-attach &quot;$file&quot;
</pre>
<p>Most people think of attachments as multipart messages, but they don't have to be. This generates a zip of all the files in the current directory and sends them as an attachment but as a single part message.</p>

<pre>    zip -q - * |
        mime-construct --to &quot;$recip&quot; --subject 'zipped directory' \
            --attachment dir.zip --type application/zip --file -
</pre>
<p>You can use the full expressiveness of Perl's <b>open()</b> when constructing file names. Eg, you can run processes XXX bad examples, there's no file names</p>

<pre>    mime-construct --to &quot;$recip&quot; --subject &quot;$subject&quot; \
     --string &quot;Here are those two files you wanted.$nl&quot; \
     --type application/x-gzip --attachment file1.gz --file 'gzip -c file1 |' \
     --type application/x-gzip --attachment file1.gz --file 'gzip -c file2 |'
</pre>
<p>or read from alternate file descriptors (&quot;&lt;&amp;=4&quot; to read from file descriptor 4) or whatever. See perlopentut for a tutorial.</p>
<p>Here's an example of using a separate invocation of <b>mime-construct</b> to create a subpart. This creates a message which has two parts at the top level. The first part is some text, the second part is a digest. The digest itself is a multipart message which contains a number of message/rfc822 parts.</p>

<pre>    msg_args=
    for msg in $msg_list
    do
        msg_args=&quot;$msg_args --type message/rfc822 --file $msg&quot;
    done
    set fnord
    for recip in $recip_list
    do
        set &quot;$@&quot; --bcc $recip
    done
    shift
    mime-construct --subpart --multipart multipart/digest $msg_args |
        mime-construct \
            --header &quot;To: Digest recipients:;$nl&quot; \
            --subject 'Foo digest' \
            &quot;$@&quot; \
            --file &quot;$introduction&quot; \
            --subpart-file -
</pre>
<p>Here is how to send an encrypted messages (multipart/encrypted, as defined in RFC 1847). You use <b>mime-construct</b> &quot;--subpart&quot; to generate the real message you want to send (which can be kind of MIME message -- non-text, multi-part, what have you), then encrypt that and use another <b>mime-construct</b> to construct and send the multipart/encrypted message which contains it.</p>

<pre>    enc_type=application/pgp-encrypted
    enc_params=&quot;Version: 1$nl&quot;
    mime-construct --subpart --file body --file-auto image.jpg |
      gpg --encrypt --armor -r &quot;$recip&quot; |
      mime-construct --output \
        --to &quot;$recip&quot; \
        --subject &quot;$subject&quot; \
        --multipart &quot;multipart/encrypted; protocol=\&quot;$enc_type\&quot;&quot; \
        --type &quot;$enc_type&quot; \
        --string &quot;$enc_params&quot; \
        --type application/octet-stream \
        --file -
</pre> <h2>BUGS</h2>
<p>The body of the message is always held in memory, so you can expect problems if you work with bodies which are large compared to the amount of memory you've got.</p> <h2>AVAILABILITY</h2>
<p>The code is licensed under the GNU GPL. Check http://www.argon.org/~roderick/ for updated versions.</p> <h2>AUTHOR</h2>
<p>Roderick Schertler &lt;roderick@argon.org&gt;</p>
