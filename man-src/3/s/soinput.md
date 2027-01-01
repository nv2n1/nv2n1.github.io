---
title: "SoInput(3)"
name: "soinput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soinput/"
description: "SoInput – used to read Inventor data files"
---

<p>SoInput – used to read Inventor data files</p> <h2>INHERITS FROM</h2>
<p>SoInput</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoInput.h&gt;</code></pre><p>Methods from class SoInput:</p><pre><code>SoInput()
~SoInput()
static void addDirectoryFirst(const char *dirName)
static void addDirectoryLast(const char *dirName)
static void addEnvDirectoriesFirst(const char *envVarName)
static void addEnvDirectoriesLast(const char *envVarName)
static void removeDirectory(const char *dirName)
static void clearDirectories()
static const SbStringList &amp; getDirectories()
void setFilePointer(FILE *newFP)
SbBool openFile(const char *fileName, SbBool okIfNotFound = FALSE)
SbBool pushFile(const char *fileName)
closeFile()
SbBool isValidFile()
FILE * getCurFile() const
const char * getCurFileName() const
void setBuffer(void *bufPointer, size_t bufSize)
SbString getHeader()
float getIVVersion()</code></pre><h2>DESCRIPTION</h2>
<p>This class is used by the <b>SoDB</b> reading routines when reading Inventor data files. It supports both ASCII (default) and binary Inventor formats. Users can also register additional valid file headers. When reading, <b>SoInput</b> skips over Inventor comments (from '#' to end of line) and can stack input files. When EOF is reached, the stack is popped. This class can also be used to read from a buffer in memory.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoInput</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>~SoInput</b><b>()</b> <br/> <br/> Constructor and destructor. The default <b>SoInput</b> reads from <b>stdin</b>. The destructor closes any files opened by the <b>SoInput</b>.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>addDirectoryFirst</b><b>(const char *dirName)</b> <br/> <br/> <b>static void	</b><b></b><b>addDirectoryLast</b><b>(const char *dirName)</b> <br/> <br/> <b>static void	</b><b></b><b>addEnvDirectoriesFirst</b><b>(const char *envVarName)</b> <br/> <br/> <b>static void	</b><b></b><b>addEnvDirectoriesLast</b><b>(const char *envVarName)</b> <br/> <br/> The <b>SoInput</b> class maintains a global list of directories that is searched to find files when opening them. Directories are searched in order. Each of these routines adds directories to the list, either at the beginning (&quot;First&quot;) or the end (&quot;Last&quot;). The last two routines add directories named in the value of the given environment variable. Directories may be separated by colons or whitespace in the variable's value.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>removeDirectory</b><b>(const char *dirName)</b> <br/> <br/> Removes named directory from the list.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>clearDirectories</b><b>()</b> <br/> <br/> Clears the list of directories (including the current directory).</p>
<p> <br/> <br/> <b>static const SbStringList &amp;	</b><b></b><b>getDirectories</b><b>()</b> <br/> <br/> Returns the list of directories as an <b>SbStringList</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setFilePointer</b><b>(FILE *newFP)</b> <br/> <br/> Sets file pointer to read from. Clears the stack of input files if necessary.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>openFile</b><b>(const char *fileName, SbBool okIfNotFound = FALSE)</b> <br/> <br/> Opens named file, sets file pointer to result. Clears the stack of input files if necessary. This returns FALSE on error; if <b>okIfNotFound</b> is FALSE (the default), this prints an error message if the file could not be found.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>pushFile</b><b>(const char *fileName)</b> <br/> <br/> Opens named file, pushing the resulting file pointer onto the stack. Returns FALSE on error.</p>
<p> <br/> <br/> <b>	</b><b></b><b>closeFile</b><b>()</b> <br/> <br/> Closes all files on stack opened with <b>openFile()</b> or <b>pushFile()</b>.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isValidFile</b><b>()</b> <br/> <br/> Returns TRUE if the currently open file is a valid Inventor file; that is, it begins with a valid Inventor header, or one that has been registered with <b>SoDB::registerHeader</b>.</p>
<p> <br/> <br/> <b>FILE *	</b><b></b><b>getCurFile</b><b>() const</b> <br/> <br/> Returns a pointer to the current file, or NULL if reading from a buffer.</p>
<p> <br/> <br/> <b>const char *	</b><b></b><b>getCurFileName</b><b>() const</b> <br/> <br/> Returns full name (including directory path) of current file, or NULL if reading from a buffer.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBuffer</b><b>(void *bufPointer, size_t bufSize)</b> <br/> <br/> Sets an in-memory buffer to read from, along with its size.</p>
<p> <br/> <br/> <b>SbString	</b><b></b><b>getHeader</b><b>()</b> <br/> <br/> Returns the header of the file being read.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getIVVersion</b><b>()</b> <br/> <br/> Returns the Inventor file version of the file being read (e.g. 2.1). If the file has a header registered through <b>SoDB::registerHeader()</b>, the returned version is the Inventor version registered with the header.</p>
 <h2>SEE ALSO</h2>
<p><b>SoDB, SoOutput, SoTranReceiver</b></p>
