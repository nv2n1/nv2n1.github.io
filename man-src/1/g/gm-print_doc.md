---
title: "gm-print_doc(1)"
name: "gm-print_doc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gm-print_doc/"
description: "gm-print_doc – prints documents from within GNUmed"
---

<p><b>gm-print_doc</b> - prints documents from within GNUmed</p>

 <h2>SYNOPSIS</h2>
<pre><code>gm-print_doc DOCUMENT_TYPE FILE(S) ...</code></pre><h2>DESCRIPTION</h2>
<p><b>gm-print_doc</b> is a helper script which GNUmed uses to print documents.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>DOCUMENT_TYPE</b></dt> 
<dd>The type of document to print. GNUmed will use this option to indicate that the documents to print are of a certain logical type. This script can use this tag to decide what to do about a particular print job. <p>Example: medication_list</p> </dd> 
<dt><b>FILE(S)</b></dt> 
<dd>Those are the files which GNUmed wants printed. Note that they can be of any mimetype as long as the target printing system knows how to deal with them. <p>Typically, though, they will be PDF files.</p>   </dd>
</dl> <h2>SEE ALSO</h2>
<p>http://www.gnumed.de</p>

 <h2>AUTHOR</h2>
<p>This manual page was written by Karsten Hilbert &lt;karsten.hilbert@gmx.net&gt; for the Debian GNU/Linux system (but may be used by others).</p>

 <h2>REVISION</h2>
<p>$Id: gm-print_doc.1,v 1.1 2009-12-23 13:23:26 ncq Exp $</p>
