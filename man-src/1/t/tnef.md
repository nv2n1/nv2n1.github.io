---

title: "tnef(1)"
name: "tnef"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tnef/"
description: "tnef – This manual page documents the tnef filter."
---

<pre>tnef - decode Microsoft's Transport Neutral Encapsulation Format</pre> <h2>SYNOPSIS</h2>
<p>tnef [options] [FILE]</p><p>tnef {--help | --version}</p><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>tnef</b> filter. <b>tnef</b> decodes e-mail attachments encoded in Microsoft's Transport Neutral Encapsulation Format (hereafter, TNEF), which &quot;wraps&quot; Microsoft e-mail attachments.</p>
<p>Unfortunately, these &quot;wrapped&quot; attachments are inaccessible to any e-mail client that does not understand TNEF. Fortunately, the <b>tnef</b> filter can be used by any MIME-aware client to unpack these attachments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> FILE, <b>--file</b>=FILE</dt> 
<dd>use FILE as input ('-' denotes stdin). When this option is omitted, <b>tnef</b> reads data from stdin.</dd> 
<dt><b>-C</b> DIR, --<b>directory</b>=DIR</dt> 
<dd>unpack file attachments into DIR.</dd> 
<dt><b>-x SIZE, --maxsize=SIZE</b></dt> 
<dd>limit maximum size of extracted archive (bytes)</dd> 
<dt><b>-t, --list</b></dt> 
<dd>list attached files, do not extract. For each file in the datafile the file name and full path will be printed. <p>If the verbose option is also provided then this option acts as the --list-with-mime-types option and also prints the file length (in bytes) and the date of the file before the other data.</p>  </dd> 
<dt><b>--list-with-mime-types</b></dt> 
<dd>same as list option but also prints MIME type and content ID of each file after filename and file path.  </dd> 
<dt><b>-w, --interactive, --confirmation</b></dt> 
<dd>ask for confirmation for every action.</dd> 
<dt><b>--overwrite</b></dt> 
<dd>when extracting attachments, overwrite existing files.</dd> 
<dt><b>--number-backups</b></dt> 
<dd>when extracting attachments, if file FOO will be overwritten, create FOO.n instead.</dd> 
<dt><b>--use-paths</b></dt> 
<dd>honor file pathnames specified in the TNEF attachment. For security reasons, paths to attached files are ignored by default.</dd> 
<dt><b>--save-body FILE</b></dt> 
<dd>Save message body data found in the TNEF data. By default <b>tnef</b> only extracts the attached files and not the message body. <p>There can be up to three message bodies in the file, plain text, HTML encoded, and RTF encoded. Which are saved is specified by the --body-pref option. By default the message bodies are written to a file named message with an extension based upon the type (txt, html, rtf).</p> </dd> 
<dt><b>--body-pref PREF</b></dt> 
<dd>Specifies which of the possibly three message body formats will be saved. PREF can be up to three characters long and each character must be one of 'r', 'h', or 't' specifying RTF, HTML or text. The order is the order that the data will be checked, the first type found will be saved. If PREF is the special value of 'all' then any and all message body data found will be saved. The default is 'rht'.</dd> 
<dt><b>--save-rtf FILE</b></dt> 
<dd>DEPRECATED. Equivalent to --save-body=FILE --body-pref=r</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show usage message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>display version and copyright.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>produce verbose output.</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug output. (This will produce a very large amount of output.)</dd>
</dl> <h2>KNOWN LIMITATIONS</h2>
<p><b>tnef</b> ignores the OEMCodePage data in the data file. It assumes Unicode data.</p> <h2>EXAMPLE</h2>
<p>The following example demonstrates typical <b>tnef</b> usage with a popular Unix mail client called &quot;mutt&quot;.</p> <h3>Step 1 — Configure ~/.mailcap</h3>
<p>Mutt can't use <b>tnef</b> for its intended purpose until an appropriate content type definition exists in ~/.mailcap. Here's a sample definition:</p>

<p>application/ms-tnef; tnef -w %s</p>
<p>This mailcap entry says that whenever the MIME content type:</p>

<p>application/ms-tnef</p>
<p>is encountered, use this command to decode it:</p>

<p>tnef -w %s</p>
<p>The latter command string invokes <b>tnef</b>, specifying both the <b>-w</b> option and the attachment (created as a temporary file) as command line arguments.</p> <h3>Step 2 — Add The Filter To $PATH</h3>
<p>Mutt can't invoke <b>tnef</b> if the filter isn't accessible via $PATH.</p> <h3>Step 3 — Test Mutt</h3>
<p>Use mutt to read a message that includes a TNEF attachment. Mutt will note that an attachment of type &quot;application/ms-tnef is unsupported&quot;.</p>
<p>Press the &quot;v&quot; key to open mutt's &quot;view attachment&quot; menu.</p>
<p>Move the cursor over the TNEF attachment and press the enter key to &quot;view&quot; the attachment. Mutt will launch <b>tnef</b> and invoke it using the command line syntax specified in ~/.mailcap (step 1). <b>tnef</b> then decodes all file(s) included in the TNEF attachment, prompting for confirmation prior to creating an individual file (refer to <b>-w</b> option above). <b>-w</b> is useful here because it gives the end user a chance to view the filename(s) included in the mail message.</p>
<p>Note that Mutt's attachment menu also supports a pipe option, which permits the user to pipe attachments to an external filter (how convenient). So, to list the contents of a TNEF attachment prior to decoding it, press the &quot;|&quot; key and enter this command:</p>

<p>tnef -t</p> <h2>SEE ALSO</h2>
<p><b>metamail</b>(1), <b><a href="/docs/linux/man/4-mailcap/">mailcap</a></b>(4), <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1), other email clients.</p> <h2>AUTHOR</h2>
<p>Mark Simpson &lt;verdammelt@gmail.com&gt;</p> <h2>REPORTING BUGS</h2>
<p>Please report issues via this project's issue tracker on GitHub: https://github.com/verdammelt/tnef/issues</p>
 <h2>OTHER REFERENCES</h2>
<p>This web page:</p>

<pre>https://www.dwheeler.com/essays/microsoft-outlook-tnef.html</pre>
<p>describes how to configure Microsoft email clients so that the TNEF format is disabled when sending messages to non-TNEF-compatible clients.</p>
