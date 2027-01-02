---
title: "ecppc(1)"
name: "ecppc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecppc/"
description: "ecppc – compiler for ecpp(7)"
---

<p>ecppc – compiler for ecpp(7)</p>
 <h2>SYNOPSIS</h2>
<p>ecppc [-bhszvtM] [-s-] [-o filename] [-n name] [-m mimetype] [--mimetypes filename] [-I dir] [-l log-category] filename</p><p>ecppc -bb filename ...</p><p>ecppc [OPTION]</p><h2>DESCRIPTION</h2>
<p><b>ecppc</b> is the compiler for the ecpp-language. <b>ecpp</b> is a template language, which lets the user embed C++-code into HTML for use in tntnet(8). <b>ecppc</b> generates a C++-class from a ecpp template. It can also compile binary data into a C++-class, which makes it possible to integrate them in a tntnet application.</p>
 <h2>OPTIONS</h2>
<p><b>-b</b> <br/> This enables binary-mode. Ecppc does not look for ecpp-tags, but creates a <br/> class, which just copies the data</p>

<p><b>-bb</b> <br/> This enables multi-binary-mode. Every binary-file has some overhead, when <br/> packed into a tntnet-application. This overhead can be quite significant, when <br/> binary-files are small, like small icons in a web application. To reduce this <br/> overhead, multiple binaries can be packed into a single class, which removes <br/> the per-binary overhead completely.</p>

<p>When the component is called, it uses the path-info-parameter <br/> (request.getPathInfo()) from the request, to decide, which binary to send. If <br/> no filename matches the path-info, processing is declined. The binaries need <br/> not be of same mime-type, since the mime-type is looked automatically from the <br/> mime-database by file- extension of the source-file.</p>

<p><b>-i</b> <i>filename</i> <br/> In multi binary mode (option <b>-bb</b>) filenames can be read from the file <br/> specified with this option. This can be useful when the command line gets too <br/> long or just for convenience.</p>

<p><b>-I</b> <i>dir</i> <br/> Search include-files in directory. This option can be passed multiple times. <br/> All specified directories are searched in turn for include-files.</p>

<p><b>-l</b> <i>log-category</i> <br/> Set log category. Default is <i>component.componentname</i>.</p>

<p><b>-L</b> <br/> Disable generation of #line-directives</p>

<p><b>-m</b> <i>mimetype</i> <br/> Set mimetype of output. This is the mimetype, sent by the component to the <br/> browser in the Content-Type- header. Without this parameter the mimetype is <br/> looked up from the mime-database of your system using the file-extension of <br/> the source-file.</p>

<p><b>--mimetypes</b> <i>file</i> <br/> Read mimetypes from file (default: /etc/mime.types).</p>

<p><b>-M</b> <br/> This disables normal processing and prints just the ecpp-dependencies from <br/> this component. The output can be included into a Makefile. Ecpp-dependencies <br/> are introduces by the &lt;%include&gt;-tag.</p>

<p><b>-C, --cmake</b> <br/> Prints ecpp dependencies in a syntax, which <b>cmake</b> understands.</p>

<p><b>-n</b> <i>name</i> <br/> Set the name of the component. Normally this is derived from the <br/> source-file-name by removing the path and .ecpp-extension.</p>

<p><b>-o</b> <i>filename</i> <br/> Write the generated file to the specified file instead of deriving the <br/> filename from the source-file-name. The outputfilename is normally the <br/> source-file where the extension is replaced by .cpp.</p>

<p><b>-p</b> <br/> Keep path name when deriving name of component from input file name.</p>

<p><b>-s</b> <br/> Generate singleton. Normally ecppc decides automatically, if the template is <br/> suitable for a singleton. This option force ecppc to generate a singleton.</p>

<p><b>-s-</b> <br/> Do not generate a singleton.</p>

<p><b>-v</b> <br/> Enable verbose mode. This prints additional information about the processing <br/> on the standard-output.</p>

<p><b>-z</b> <br/> Compress the data in the component. Compressed data is automatically <br/> decopressed on first use. This reduces the code-size, but slightly slows down <br/> the first call of the component.</p>

<p><b>-h, --help</b> <br/> display this information</p>

<p><b>-V, --version</b> <br/> display program version</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tommi Mäkitalo ⟨tommi@tntnet.org⟩.</p>
 <h2>SEE ALSO</h2>
<p>tntnet(8), ecpp(7)</p>
