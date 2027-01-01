---
title: "SoByteStream(3)"
name: "sobytestream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sobytestream/"
description: "SoByteStream – converts scene graph objects to character byte streams"
---

<p>SoByteStream – converts scene graph objects to character byte streams</p> <h2>INHERITS FROM</h2>
<p>SoByteStream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/misc/SoByteStream.h&gt;</code></pre><p>Methods from class SoByteStream:</p><pre><code>SoByteStream()
~SoByteStream()
void convert(SoNode *node, SbBool binaryFormat = TRUE)
void convert(SoPath *path, SbBool binaryFormat = TRUE)
void convert(SoPathList *pathList, SbBool binaryFormat = TRUE)
void * getData()
uint32_t getNumBytes()
static SoPathList * unconvert(SoByteStream *byteStream)
static SoPathList * unconvert(void *data, uint32_t numBytes)</code></pre><h2>DESCRIPTION</h2>
<p>This class creates a byte stream representation of a scene graph, using an <b>SoWriteAction</b> to write path lists to an in-memory buffer. Byte streams are commonly used to transfer data in copy and paste operations. (The <b>SoXtClipboard</b> class passes <b>SoByteStream</b> data during copy and paste.)</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoByteStream</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>~SoByteStream</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>convert</b><b>(SoNode *node, SbBool binaryFormat = TRUE)</b> <br/> <br/> <b>void	</b><b></b><b>convert</b><b>(SoPath *path, SbBool binaryFormat = TRUE)</b> <br/> <br/> <b>void	</b><b></b><b>convert</b><b>(SoPathList *pathList, SbBool binaryFormat = TRUE)</b> <br/> <br/> These convert the passed scene graph object(s) into a byte stream. The caller may specify whether the byte stream is written in binary (TRUE) or ASCII (FALSE) format, and can pass the object(s) by node, path, or pathList.</p>
<p> <br/> <br/> <b>void *	</b><b></b><b>getData</b><b>()</b> <br/> <br/> <b>uint32_t	</b><b></b><b>getNumBytes</b><b>()</b> <br/> <br/> These return the data and number of bytes from the last <b>convert()</b> operation. This byte stream format is well suited to data transfers, like copy and paste.</p>
<p> <br/> <br/> <b>static SoPathList *	</b><b></b><b>unconvert</b><b>(SoByteStream *byteStream)</b> <br/> <br/> <b>static SoPathList *	</b><b></b><b>unconvert</b><b>(void *data, uint32_t numBytes)</b> <br/> <br/> These take byte stream data and unconvert it back to scene graph objects. The objects are returned in a path list.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtClipboard</b></p>
