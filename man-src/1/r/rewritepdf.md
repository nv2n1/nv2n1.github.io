---
title: "rewritepdf(1)"
name: "rewritepdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rewritepdf/"
description: "rewritepdf – Rebuild a PDF file"
---

<p>rewritepdf – Rebuild a PDF file</p> <h2>SYNOPSIS</h2>
<pre><code> rewritepdf [options] infile.pdf [outfile.pdf] [password(s)]\n";
 Options:
   -c --cleanse        seek and destroy unreferenced metadata in the document
   -C --clearannots    remove all annotations (including forms)
   -d --decode         uncompress any encoded elements
   -f --filter=name    compress all elements with this filter (can use more than once)
   -X --decrypt        remove encryption from the document
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print diagnostic messages
   -h --help           verbose help message
   -V --version        print CAM::PDF version
   -p --pass opass upass              set a new owner and user password
   -P --prefs print modify copy add   set boolean permissions for the document</code></pre><p>The optional password arguments are needed to open password-protected PDF files. Here's an example of password-protecting and then unprotecting it in sequence:</p><pre><code>  rewritepdf --pass SecretPass SecretPass orig.pdf passworded.pdf
  rewritepdf --decrypt passworded.pdf unprotected.pdf SecretPass</code></pre><p>If you want to prevent people from being able to perform the latter step, then tighten your permissions:</p><pre><code>  rewritepdf -p Secret Secret -P 1 0 0 0 orig.pdf passworded.pdf</code></pre><p>which means that users can print the passworded PDF, but not change it, copy-and-paste from it, or append to it.</p><h2>DESCRIPTION</h2>
<p>Read and write a PDF document, and possibly modify it along the way.</p>
<p>The &quot;--cleanse&quot; option could possibly break some PDFs which use undocumented or poorly documented PDF features. Namely, some PDFs implicitly store their &quot;FontDescriptor&quot; objects just before their Font objects, without explicitly referring to the former. Cleansing removes the former, causing Acrobat Reader to choke.</p>
<p>We recommend that you avoid the &quot;--decode&quot; and &quot;--filter&quot; options, as we're not sure they work right any longer.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
