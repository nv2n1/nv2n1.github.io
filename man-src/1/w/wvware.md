---
title: "wvware(1)"
name: "wvware"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wvware/"
description: "wvWare – convert msword documents"
---

<p>wvWare – convert msword documents</p> <h2>SYNOPSIS</h2>
<pre><code>wvWare [-c charset] [--charset charset] [-p password] [--password password] [-x config.xml] [--config config.xml] [-d dir] [--dir dir] filename</code></pre><h2>DESCRIPTION</h2>
<p><i>wvWare converts word documents into other formats</i> such as PS,PDF,HTML,LaTeX,DVI,ABW</p> <h3>OPTIONS</h3>
<dl> 
<dt><i>-c charset, --charset charset</i></dt> 
<dd>word 97 documents are stored in one of two formats, either in 8 bit windows codepages or in 16 bit unicode. The unicode can be converted easily into utf-8, and the codepages are promoted to unicode and converted from there, except for the western european codepage which is always converted to iso-5589-15 if possible. This is the default behaviour. While it is possible to convert into other formats or to force a conversion to a particular format, it is not recommended as you don't get a guarantee that the output will be correct. For instance, if you convert an English document into koi8-r encoding then it will be wrong, but if you are sure then you can override the default output format. The charsets that are available depend on your system: systems using the gnu libc 2 and above can convert to just about anything; systems that at, wv configure time, prove to be inadequate for charset conversion use wv's internal conversion formats which are a small subset of the possible conversions, namely: utf-8 iso-5589-15 koi8-r tis-620</dd> 
<dt><i>-p password, --password password</i></dt> 
<dd>Due to heroic work done by a great team of workers, the wv library can decrypt password protected word 97 and older versions of word documents given the correct password.</dd> 
<dt><i>-d dir, --dir dir</i></dt> 
<dd>If dir is used then any created graphics will be placed in this directory. The default is the directory in which the word document resides.</dd> 
<dt><i>-b name, --basename name</i></dt> 
<dd>Use <i>name</i> as the base name for image files.</dd> 
<dt><i>-a format, --auto-eps format</i></dt> 
<dd>Depending on whether images of type <i>format</i> can be automatically converted to encapsulated PostScript, print &quot;yes&quot; or &quot;no&quot; and exit. Encapsulated PostScript is required for LaTeX, PostScript, and PDF output. Currently possible values for <i>format</i> are &quot;wmf&quot;, &quot;png&quot;, and &quot;jpg&quot;.</dd> 
<dt><i>-s format, --suppress format</i></dt> 
<dd>Suppress automatic conversion of images of type <i>format</i> to encapsulated PostScript. Currently possible values for <i>format</i> are &quot;wmf&quot;, &quot;emf&quot;, &quot;png&quot;, &quot;jpg&quot;, and &quot;pict&quot;.</dd> 
<dt><i>-1, --nographics</i></dt> 
<dd>Suppress output of embedded images.</dd> 
<dt><i>-x config.xml, --config config.xml</i></dt> 
<dd>Use this to give the location of the config file. If not used, the config file is searched for by first checking the current directory, and then by looking in the install location (/usr/local/lib/wv/wvHtml.xml by default)</dd> 
<dt><i>-X, --xml</i></dt> 
<dd>Produce XHTML-like XML output (as defined in /usr/local/lib/wv/wvXml.xml).</dd> 
<dt><i>-v, --version</i></dt> 
<dd>Print wvWare's version number and exit.</dd> 
<dt><i>-?, --help</i></dt> 
<dd>Print a help message and exit.</dd>
</dl> <h2>MORE INFORMATION</h2>
<p>http://wvware.sourceforge.net</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wvabw/">wvAbw</a>(1),</b> <b><a href="/docs/linux/man/1-wvhtml/">wvHtml</a>(1),</b> <b><a href="/docs/linux/man/1-wvlatex/">wvLatex</a>(1),</b> <b><a href="/docs/linux/man/1-wvcleanlatex/">wvCleanLatex</a>(1),</b> <b><a href="/docs/linux/man/1-wvps/">wvPS</a>(1),</b> <b><a href="/docs/linux/man/1-wvdvi/">wvDVI</a>(1),</b> <b><a href="/docs/linux/man/1-wvpdf/">wvPDF</a>(1),</b> <b><a href="/docs/linux/man/1-wvrtf/">wvRTF</a>(1),</b> <b><a href="/docs/linux/man/1-wvtext/">wvText</a>(1),</b> <b><a href="/docs/linux/man/1-wvwml/">wvWml</a>(1),</b> <b><a href="/docs/linux/man/1-wvmime/">wvMime</a>(1),</b> <b><a href="/docs/linux/man/1-catdoc/">catdoc</a>(1),</b> <b>word2x(1)</b></p> <h2>AUTHOR</h2><p> Dom Lachowicz (current author and maintainer) <br/> Caolan McNamara (original author) <br/> WEB: http://wvware.sourceforge.net <br/> MAIL: cinamod@hotmail.com</p>
