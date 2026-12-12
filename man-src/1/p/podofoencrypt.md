---

title: "podofoencrypt(1)"
name: "podofoencrypt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podofoencrypt/"
description: "podofoencrypt – encrypt PDF files and set PDF security settings"
---

<p> podofoencrypt &#8211; encrypt PDF files and set PDF security settings</p>
<h2>SYNOPSIS</h2>
<p> <code>podofoencrypt</code> [&#8211;rc4v1] [&#8211;rc4v2] [&#8211;aes] [-u &lt;userpassword&gt;] -o &lt;ownerpassword&gt; &lt;inputfile&gt; &lt;outputfile&gt; </p>
<h2>DESCRIPTION</h2>
<p> <code>podofoencrypt</code> is one of the command line tools from the PoDoFo library that provide several useful operations to work with PDF files. It can encrypt PDF files using RC4 or AES encoding and can set PDF security settings. </p>
<h2>OPTIONS</h2>
<p> <code>--help</code></p>
<dl>
<dd> Display the help text</dd></dl>
<p> Algorithm: </p>
<dl>
<dd> <code>--rc4v1</code></dd>
<dl>
<dd> Use rc4v1 encryption</dd></dl>
<p> <code>--rc4v2</code></p>
<dl>
<dd> Use rc4v2 encryption (Default value)</dd></dl>
<p> <code>--aes</code></p>
<dl>
<dd> Use aes encryption (currently not supported)</dd></dl>
</dl>
<p> Passwords: </p>
<dl>
<dd> <code>-u &lt;password&gt;</code></dd>
<dl>
<dd> An optional user password</dd></dl>
<p> <code>-o &lt;password&gt;</code></p>
<dl>
<dd> The required owner password</dd></dl>
</dl>
<p> Permissions:</p>
<dl>
<dd>
<p> <code>--print</code></p>
</dd><dl>
<dd>
<p> Allow printing the document</dd></dl>
<p> <code>--edit</code></p>
<dl>
<dd>
<p> Allow modification of the document besides annotations, form fields or changing pages</dd></dl>
<p> <code>--copy</code></p>
<dl>
<dd>
<p> Allow extraction of text and graphics</dd></dl>
<p> <code>--editnotes</code></p>
<dl>
<dd>
<p> Add or modify text annoations or form fields (if ePdfPermissions_Edit is set also allow to create interactive form fields including signature)</dd></dl>
<p> <code>--fillandsign</code></p>
<dl>
<dd>
<p> Fill in existing form or signature fields</dd></dl>
<p> <code>--accessible</code></p>
<dl>
<dd>
<p> Extract text and graphics to support user with disabillities</dd></dl>
<p> <code>--assemble</code></p>
<dl>
<dd>
<p> Assemble the document: insert, create, rotate delete pages or add bookmarks</dd></dl>
<p> <code>--highprint </code></p>
<dl>
<dd>
<p> Print a high resolution version of the document </p>
</dd></dl>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-podofobox/">podofobox</a></code>(1), <code>podofocolor</code>(1), <code><a href="/docs/linux/man/1-podofocountpages/">podofocountpages</a></code>(1), <code><a href="/docs/linux/man/1-podofocrop/">podofocrop</a></code>(1), <code>podofogc</code>(1), <code><a href="/docs/linux/man/1-podofoimg2pdf/">podofoimg2pdf</a></code>(1), <code><a href="/docs/linux/man/1-podofoimgextract/">podofoimgextract</a></code>(1), <code><a href="/docs/linux/man/1-podofoincrementalupdates/">podofoincrementalupdates</a></code>(1), <code><a href="/docs/linux/man/1-podofoimpose/">podofoimpose</a></code>(1), <code><a href="/docs/linux/man/1-podofomerge/">podofomerge</a></code>(1), <code><a href="/docs/linux/man/1-podofopages/">podofopages</a></code>(1), <code><a href="/docs/linux/man/1-podofopdfinfo/">podofopdfinfo</a></code>(1), <code><a href="/docs/linux/man/1-podofotxt2pdf/">podofotxt2pdf</a></code>(1), <code><a href="/docs/linux/man/1-podofotxtextract/">podofotxtextract</a></code>(1), <code><a href="/docs/linux/man/1-podofouncompress/">podofouncompress</a></code>(1), <code><a href="/docs/linux/man/1-podofoxmp/">podofoxmp</a></code>(1) </p>
<h2>AUTHORS</h2>
<p> PoDoFo is written by Dominik Seichter &lt;domseichter [at] web.de&gt; and others. </p>
<p> This manual page was written by Oleksandr Moskalenko &lt;malex [at] debian.org&gt; for the Debian Project (but may be used by others). </p>
