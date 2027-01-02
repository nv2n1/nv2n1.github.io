---
title: "Pandoc::Filter::ImagesFromCode(3)"
name: "pandoc-filter-imagesfromcode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pandoc-filter-imagesfromcode/"
description: "Pandoc::Filter::ImagesFromCode – transform code blocks into images"
---

<p>Pandoc::Filter::ImagesFromCode – transform code blocks into images</p> <h2>DESCRIPTION</h2>
<p>This Pandoc::Filter transforms CodeBlock elements into Image elements. Content of transformed code section and resulting image files are written to files.</p>
<p>Attribute &quot;title&quot; is mapped to the image title and attribute &quot;caption&quot; to an image caption, if available.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>from</dt> 
<dd>File extension of input files extracted from code blocks. Defaults to &quot;code&quot;.</dd> 
<dt>to</dt> 
<dd>File extension of created image files. Can be a fixed string or a code reference that gets the document output format (for instance latex or &quot;html&quot;) as argument to produce different image formats depending on output format.</dd> 
<dt>name</dt> 
<dd>Code reference that maps the CodeBlock element to a filename (without directory and extension). By default the element's &quot;id&quot; is used if it contains characters no other than &quot;a-zA-Z0-9_-&quot;. Otherwise the name is the MD5 hash of the element's content.</dd> 
<dt>dir</dt> 
<dd>Directory where to place input and output files, relative to the current directory. This directory (default &quot;.&quot;) is prepended to all image references in the target document.</dd> 
<dt>run</dt> 
<dd>Command to transform input files to output files. Variable references &quot;$...$&quot; can be used to refer to current values of &quot;from&quot;, &quot;to&quot;, &quot;name&quot;, &quot;dir&quot;, &quot;infile&quot; and &quot;outfile&quot;. Example:  <pre>  run =&gt; ['ditaa', '-o', '$infile$', '$outfile$'],
    </pre> </dd> 
<dt>capture</dt> 
<dd>Capture output of command and write it to &quot;outfile&quot;. Disabled by default.</dd> 
<dt>force</dt> 
<dd>Apply transformation also if input and output file already exists unchanged. Disabled by default.</dd>
</dl>
