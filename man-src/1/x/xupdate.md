---
title: "xupdate(1)"
name: "xupdate"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xupdate/"
description: "xupdate – Process XUpdate commands over an XML document"
---

<p>xupdate – Process XUpdate commands over an XML document</p> <h2>SYNOPSIS</h2>
<p>xupdate [options] &lt;xupdate-file&gt; &lt;input-file&gt;</p><pre><code> Options:
   -u | --usage        print brief help on usage
   -h | --help         print documentation
   -n | --namespace prefix=namespace-uri
                       associate a namespace with a prefix for use
                       in XPath selections in XUpdate file
                       (this option may occur several times)
   -k | --keep-ws      preserve whitespace in the XUpdate file
   -s | --strip-ws     strip ignorable whitespace from the input file
   -V | --version      print current version and revision
   -i | --indent       indent the output XML
   -j | --extra-indent like -i, but also adds a leading and a trailing
                       linebreak to every text node.
 but also put an extra newline after
 every start-tag and before every end-tag</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Print a brief help message on usage and exits.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--namespace</b> prefix=namespace-uri</dt> 
<dd>Associate a namespace with a prefix. The prefix may be used in the XPath selections in the XUpdate file to address nodes of the source document that belong to the given namespace. This is especially useful for mapping the default namespace to a prefix because XPath by definition doesn't honour default namespaces. This option may occur several times.</dd> 
<dt><b>--keep-ws</b></dt> 
<dd>Preserves any whitespace in XUpdate file. The default behaviour is to remove all ignorable whitespace and any leading or trailing whitespace in all XUpdate command elements in the XUpdate file.</dd> 
<dt><b>--strip-ws</b></dt> 
<dd>Remove &quot;ignorable&quot; whitespace from the input file. The default behaviour is to keep any whitespace unless the --extra-indent (-j) option is used. Note that the whitespace being present or not may affect results returned by some XPath expressions (such as /foo/bar/<b>text()</b>[2]).</dd> 
<dt><b>--version</b></dt> 
<dd>Print version and revision number of <b>This program</b> command and version number of XML::XUpdate library used.</dd> 
<dt><b>--indent</b></dt> 
<dd>Indent the resulting document on output.</dd> 
<dt><b>--extra-indent</b></dt> 
<dd>Indent the resulting document on output as --indent, but also add a leading and a trailing linebreak to every text node.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print some debugging information about commands being applied.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>This program</b> will parse the given XUpdate file and the input file and print the input file updated accordingly. XUpdate file format is described in XUpdate Working Draft from 2000-09-14 (http://www.xmldb.org/xupdate/xupdate-wd.html).</p> <h2>AUTHOR</h2>
<p>Petr Pajas, pajas@matfyz.cz</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2003 Petr Pajas, All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
