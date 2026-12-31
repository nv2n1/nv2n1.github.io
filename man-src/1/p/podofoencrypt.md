---

title: "podofoencrypt(1)"
name: "podofoencrypt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podofoencrypt/"
description: "podofoencrypt – encrypt PDF files and set PDF security settings"
---

<p>podofoencrypt – encrypt PDF files and set PDF security settings</p> <h2>SYNOPSIS</h2>
<pre><code>podofoencrypt [--rc4v1] [--rc4v2] [--aes] [-u &lt;userpassword&gt;] -o &lt;ownerpassword&gt; &lt;inputfile&gt; &lt;outputfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>podofoencrypt</b> is one of the command line tools from the PoDoFo library that provide several useful operations to work with PDF files. It can encrypt PDF files using RC4 or AES encoding and can set PDF security settings.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Display the help text</p>
<p>Algorithm:</p>

<p><b>--rc4v1</b></p><p>Use rc4v1 encryption</p>
<p><b>--rc4v2</b></p>
<p>Use rc4v2 encryption (Default value)</p>
<p><b>--aes</b></p>
<p>Use aes encryption (currently not supported)</p> <p>Passwords:</p>

<p><b>-u &lt;password&gt;</b></p><p>An optional user password</p>
<p><b>-o &lt;password&gt;</b></p>
<p>The required owner password</p> <p>Permissions:</p> <p><b>--print</b></p> <p>Allow printing the document</p> <p><b>--edit</b></p> <p>Allow modification of the document besides annotations, form fields or changing pages</p> <p><b>--copy</b></p> <p>Allow extraction of text and graphics</p> <p><b>--editnotes</b></p> <p>Add or modify text annotations or form fields (if ePdfPermissions_Edit is set also allow the creation of interactive form fields including signature)</p> <p><b>--fillandsign</b></p> <p>Fill in existing form or signature fields</p> <p><b>--accessible</b></p> <p>Extract text and graphics to support user with disabillities</p> <p><b>--assemble</b></p> <p>Assemble the document: insert, create, rotate delete pages or add bookmarks</p> <p><b>--highprint </b></p> <p>Print a high resolution version of the document</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-podofobox/">podofobox</a></b>(1), <b>podofocolor</b>(1), <b><a href="/docs/linux/man/1-podofocountpages/">podofocountpages</a></b>(1), <b><a href="/docs/linux/man/1-podofocrop/">podofocrop</a></b>(1), <b>podofogc</b>(1), <b><a href="/docs/linux/man/1-podofoimg2pdf/">podofoimg2pdf</a></b>(1), <b><a href="/docs/linux/man/1-podofoimgextract/">podofoimgextract</a></b>(1), <b><a href="/docs/linux/man/1-podofoincrementalupdates/">podofoincrementalupdates</a></b>(1), <b><a href="/docs/linux/man/1-podofoimpose/">podofoimpose</a></b>(1), <b><a href="/docs/linux/man/1-podofomerge/">podofomerge</a></b>(1), <b><a href="/docs/linux/man/1-podofopages/">podofopages</a></b>(1), <b><a href="/docs/linux/man/1-podofopdfinfo/">podofopdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-podofotxt2pdf/">podofotxt2pdf</a></b>(1), <b><a href="/docs/linux/man/1-podofotxtextract/">podofotxtextract</a></b>(1), <b><a href="/docs/linux/man/1-podofouncompress/">podofouncompress</a></b>(1), <b><a href="/docs/linux/man/1-podofoxmp/">podofoxmp</a></b>(1)</p> <h2>AUTHORS</h2>
<p>PoDoFo is written by Dominik Seichter &lt;domseichter@web.de&gt; and others.</p>
<p>This manual page was written by Oleksandr Moskalenko &lt;malex@debian.org&gt; for the Debian Project (but may be used by others).</p>
