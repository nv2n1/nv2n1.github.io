---
title: "SoOutput(3)"
name: "sooutput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sooutput/"
description: "SoOutput – used to write Inventor data files"
---

<p>SoOutput – used to write Inventor data files</p> <h2>INHERITS FROM</h2>
<p>SoOutput</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoOutput.h&gt;
typedef void * SoOutputReallocCB(void *ptr, size_t newSize)</code></pre><p>Methods from class SoOutput:</p><pre><code>SoOutput()
~SoOutput()
void setFilePointer(FILE *newFP)
FILE * getFilePointer() const
SbBool openFile(const char *fileName)
closeFile()
void setBuffer(void *bufPointer, size_t initSize, SoOutputReallocCB *reallocFunc, int32_t offset = 0)
SbBool getBuffer(void *&amp;bufPointer, size_t &amp;nBytes) const
size_t getBufferSize() const
void resetBuffer()
void setBinary(SbBool flag)
SbBool isBinary() const
void setHeaderString(const SbString &amp;str)
void resetHeaderString()
static SbString getDefaultASCIIHeader()
static SbString getDefaultBinaryHeader()
void setFloatPrecision(int precision)</code></pre><h2>DESCRIPTION</h2>
<p>This class is used for writing Inventor data files. It supports both ASCII (default) and binary formats and provides some convenience functions for handling files. It can also write to a buffer in memory as well as to a file pointer. A user-defined header can be specified for the output file. An instance of <b>SoOutput</b> is contained in an <b>SoWriteAction</b>; this is typically the only instance needed.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoOutput</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>~SoOutput</b><b>()</b> <br/> <br/> Constructor and destructor. The default <b>SoOutput</b> writes to <b>stdout</b>. The destructor closes any files opened by the <b>SoOutput</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setFilePointer</b><b>(FILE *newFP)</b> <br/> <br/> Sets file pointer to write to.</p>
<p> <br/> <br/> <b>FILE *	</b><b></b><b>getFilePointer</b><b>() const</b> <br/> <br/> Returns the file pointer in use, or NULL if using a buffer.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>openFile</b><b>(const char *fileName)</b> <br/> <br/> Opens named file, sets file pointer to result. This returns FALSE on error.</p>
<p> <br/> <br/> <b>	</b><b></b><b>closeFile</b><b>()</b> <br/> <br/> Closes current file if opened with <b>openFile()</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBuffer</b><b>(void *bufPointer, size_t initSize, SoOutputReallocCB *reallocFunc, int32_t offset = 0)</b> <br/> <br/> Sets up memory buffer to write to, initial size, reallocation function (which is called if there is not enough room in the buffer), and offset in the buffer at which to begin writing. If the reallocation function returns NULL, writing will be disabled.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>getBuffer</b><b>(void *&amp;bufPointer, size_t &amp;nBytes) const</b> <br/> <br/> Returns pointer to memory buffer being written to and the new size of the buffer. Returns FALSE if not writing into a buffer.</p>
<p> <br/> <br/> <b>size_t	</b><b></b><b>getBufferSize</b><b>() const</b> <br/> <br/> The total number of bytes allocated to a memory buffer may be larger than the number of bytes written. This returns that total number.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>resetBuffer</b><b>()</b> <br/> <br/> Resets buffer for output again. Output starts over at beginning of buffer.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBinary</b><b>(SbBool flag)</b> <br/> <br/> Sets whether output should be ASCII (default) or binary.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isBinary</b><b>() const</b> <br/> <br/> Returns current state of binary flag.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setHeaderString</b><b>(const SbString &amp;str)</b> <br/> <br/> Sets the header for output files. This is useful, for example, if you have a file format that is a superset of the Inventor file format and you want Inventor to read the files. It is highly recommend that in your new header you simply append to the header of the Inventor file format you are extending. For example, if a new file format is based on the Inventor 2.1 file format, register a header similar to: <b>&quot;#Inventor V2.1 ascii MY FILE FORMAT EXTENSION&quot;</b> Then all Inventor 2.1 applications (and later) can read the file.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>resetHeaderString</b><b>()</b> <br/> <br/> Resets the header for output files to be the default header.</p>
<p> <br/> <br/> <b>static SbString	</b><b></b><b>getDefaultASCIIHeader</b><b>()</b> <br/> <br/> Returns the string representing the default ASCII header.</p>
<p> <br/> <br/> <b>static SbString	</b><b></b><b>getDefaultBinaryHeader</b><b>()</b> <br/> <br/> Returns the string representing the default binary header.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setFloatPrecision</b><b>(int precision)</b> <br/> <br/> Sets the precision for writing floating point numbers, i.e. the number of significant digits. Floating point numbers are written using %.xg format, where 'x' is the value of the precision argument.</p>
 <h2>SEE ALSO</h2>
<p><b>SoInput, SoWriteAction, SoTranSender</b></p>
