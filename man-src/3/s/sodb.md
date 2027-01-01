---
title: "SoDB(3)"
name: "sodb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodb/"
description: "SoDB – scene graph database class"
---

<p>SoDB – scene graph database class</p> <h2>INHERITS FROM</h2>
<p>SoDB</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoDB.h&gt;
typedef void SoDBHeaderCB(void *userData, SoInput *in)</code></pre><p>Methods from class SoDB:</p><pre><code>static void init()
static const char * getVersion()
static SbBool read(SoInput *in, SoNode *&amp;rootNode)
static SbBool read(SoInput *in, SoPath *&amp;path)
static SoSeparator * readAll(SoInput *in)
static SbBool isValidHeader(const char *testString)
static SbBool registerHeader(const SbString &amp;headerString, SbBool isBinary, float ivVersion, SoDBHeaderCB *preCB, SoDBHeaderCB *postCB, void *userData)
static SbBool getHeaderData(const SbString &amp;headerString, SbBool &amp;isBinary, float &amp;ivVersion, SoDBHeaderCB *&amp;preCB, SoDBHeaderCB *&amp;postCB, void *&amp;userData, SbBool substringOK = FALSE)
static int getNumHeaders()
static SbString getHeaderString(int i)
static SoField * createGlobalField(const SbName &amp;name, SoType type)
static SoField * getGlobalField(const SbName &amp;name)
static void renameGlobalField(const SbName &amp;oldName, const SbName &amp;newName)
static void setRealTimeInterval(const SbTime &amp;deltaT)
static const SbTime &amp; getRealTimeInterval()
static void setDelaySensorTimeout(const SbTime &amp;t)
static const SbTime &amp; getDelaySensorTimeout()
static int doSelect(int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *userTimeOut)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SoDB</b> class holds all scene graphs, each representing a 3D scene used by an application. A scene graph is a collection of SoNode objects which come in several varieties (see <b>SoNode</b>). Application programs must initialize the database by calling <b>SoDB::init()</b> before calling any other database routines and before constructing any nodes, paths, functions, or actions. Note that <b>SoDB::init()</b> is called by <b>SoInteraction::init()</b>, <b>SoNodeKit::init()</b>, and <b>SoXt::init()</b>, so if you are calling any of these methods, you do not need to call <b>SoDB::init()</b> directly. All methods on this class are static.</p>
<p>Typical program database initialization and scene reading is as follows: <b></b></p>
<pre>#include &lt;Inventor/SoDB.h&gt;
#include &lt;Inventor/SoInput.h&gt;
#include &lt;Inventor/nodes/SoSeparator.h&gt;
SoSeparator  *rootSep;
SoInput      in;
SoDB::init();
rootSep = SoDB::readAll(&amp;in);
if (rootSep == NULL)
    printf(&quot;Error on read...\n&quot;);
 ...</pre> <h2>METHODS</h2><p><b>static void	</b><b></b><b>init</b><b>()</b> <br/> <br/> Initializes the database. This must be called before calling any other database routines, including the construction of any nodes, paths, engines, or actions.</p>
<p> <br/> <br/> <b>static const char *	</b><b></b><b>getVersion</b><b>()</b> <br/> <br/> Returns a character string identifying the version of the Inventor library in use.</p>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>read</b><b>(SoInput *in, SoNode *&amp;rootNode)</b> <br/> <br/> <b>static SbBool	</b><b></b><b>read</b><b>(SoInput *in, SoPath *&amp;path)</b> <br/> <br/> Reads a graph from the file specified by the given <b>SoInput</b>, returning a pointer to the resulting root node in <b>rootNode</b>, or a pointer to the resulting path in <b>path</b>. The programmer is responsible for determining which routine to use, based on the contents of the input. These routines return FALSE if any error occurred during reading.</p>
<p>If the passed <b>SoInput</b> was used to open a file and the name of the file contains a directory, <b>SoDB</b> automatically adds the directory to the end of the current directory search path in the <b>SoInput</b>. This means that nested files named in <b>SoFile</b> nodes may be found relative to that directory. The directory is removed from the search path when reading is complete.</p>
<p> <br/> <br/> <b>static SoSeparator *	</b><b></b><b>readAll</b><b>(SoInput *in)</b> <br/> <br/> Reads all graphs and paths from the file specified by the given <b>SoInput</b>. If there is only one graph in the file and its root is an <b>SoSeparator</b>, a pointer to the root is returned. In all other cases, this creates an <b>SoSeparator</b>, adds the root nodes of all graphs read as children of it, and returns a pointer to it. This returns NULL on error. This processes directory paths in the same way as the other reading routines.</p>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>isValidHeader</b><b>(const char *testString)</b> <br/> <br/> This returns TRUE if the given character string is one of the valid Inventor file headers, (e.g. <b>&quot;#Inventor V2.0 binary&quot;</b>), or if the string has been registered as a valid header through the <b>registerHeader</b> method.</p>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>registerHeader</b><b>(const SbString &amp;headerString, SbBool isBinary, float ivVersion, SoDBHeaderCB *preCB, SoDBHeaderCB *postCB, void *userData)</b> <br/> <br/> Registers the given string as a valid header for input files. The string must be 80 characters or less, and start with the comment character <b>'#'</b>. If the passed <b>isBinary</b> flag is true, any file with this header will be read as a binary file. Usually, a user-defined header represents a file format that is a superset of the Inventor file format. The <b>ivVersion</b> number indicates which Inventor file version this header corresponds to. The user-defined callback functions <b>preCB</b> and <b>postCB</b> are called before and after a file with this header is read. The <b>userData</b> is passed to both callback functions. The method returns TRUE if the header is successfully registered. Note, nothing prevents you from registering the same string multiple times.</p>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>getHeaderData</b><b>(const SbString &amp;headerString, SbBool &amp;isBinary, float &amp;ivVersion, SoDBHeaderCB *&amp;preCB, SoDBHeaderCB *&amp;postCB, void *&amp;userData, SbBool substringOK = FALSE)</b> <br/> <br/> Passes back the data registered with the given header string, including the flag specifying whether the string is for a binary file, pointers to the callback functions invoked before and after reading the file, and a pointer to the user data passed to the callback functions. If the given header string does not match any of the registered headers, and the <b>substringOK</b> flag is TRUE, then the method will search for a registered header that is a substring of the given string. The method returns TRUE if a matching registered header, or subheader, was found.</p>
<p> <br/> <br/> <b>static int	</b><b></b><b>getNumHeaders</b><b>()</b> <br/> <br/> Returns the number of valid headers, including standard Inventor headers, and user-registered headers.</p>
<p> <br/> <br/> <b>static SbString	</b><b></b><b>getHeaderString</b><b>(int i)</b> <br/> <br/> Returns the i'th header.</p>
<p> <br/> <br/> <b>static SoField *	</b><b></b><b>createGlobalField</b><b>(const SbName &amp;name, SoType type)</b> <br/> <br/> The database maintains a namespace for global fields, making sure that there is at most one instance of a global field with any given name in the database. This routine is used to create new global fields. If there is no global field with the given name, it will create a new global field with the given name and type. If there is already a global field with the given name and type, it will return it. If there is already a global field with the given name but a different type, this returns NULL.</p>
<p>All global fields must be derived from <b>SoField</b>; typically the result of this routine is cast into the appropriate type; for example:</p>
<pre><b></b>
<b>SoSFInt32 *longField =</b>
<b>    (SoSFInt32 *) SoDB::createGlobalField(&quot;Frame&quot;,</b>
<b>                                         SoSFInt32::getClassTypeId());</b></pre>
<p> <br/> <br/> <b>static SoField *	</b><b></b><b>getGlobalField</b><b>(const SbName &amp;name)</b> <br/> <br/> Returns the global field with the given name, or NULL if there is none. The type of the field may be checked using the <b>SoField::isOfType()</b>, <b>SoField::getClassTypeId()</b>, and <b>SoField::getTypeId()</b> methods.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>renameGlobalField</b><b>(const SbName &amp;oldName, const SbName &amp;newName)</b> <br/> <br/> Renames the global field named <b>oldName</b>. Renaming a global field to an empty name (&quot;&quot;) deletes it. If there is already a global field with the new name, that field will be deleted (the <b>getGlobalField</b> method can be used to guard against this).</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setRealTimeInterval</b><b>(const SbTime &amp;deltaT)</b> <br/> <br/> The database automatically creates one global field when <b>SoDB::init()</b> is called. The <b>realTime</b> global field, which is of type <b>SoSFTime</b>, can be connected to engines and nodes for real-time animation. The database will automatically update the <b>realTime</b> global field 12 times per second, using a timer sensor. Typically, there will be a node sensor on the root of the scene graph which schedules a redraw whenever the scene graph changes; by updating the <b>realTime</b> global field periodically, scene graphs that are connected to <b>realTime</b> (and are therefore animating) will be redrawn. The rate at which the database updates <b>realTime</b> can be controlled with this routine. Passing in a zero time will disable automatic update of <b>realTime</b>. If there are no enabled connections from the <b>realTime</b> field to any other field, the sensor is automatically disabled. .p Note that the SoSceneManager class automatically updates realTime immediately after redrawing, which will result in as high a frame rate as possible if the scene is continuously animating. The SoDB::setRealTimeInterval method ensures that engines that do not continuously animate (such as SoTimeCounter) will eventually be scheduled.</p>
<p> <br/> <br/> <b>static const SbTime &amp;	</b><b></b><b>getRealTimeInterval</b><b>()</b> <br/> <br/> Returns how often the database is updating <b>realTime</b>.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setDelaySensorTimeout</b><b>(const SbTime &amp;t)</b> <br/> <br/> This sets the timeout value for sensors that are delay queue sensors (one-shot sensors, data sensors). Delay queue sensors are triggered whenever there is idle time. If a long period of time elapses without any idle time (as when there are continuous events to process), these sensors may not be triggered. Setting this timeout value ensures that if the specified length of time elapses without any idle time, the delay queue sensors will be processed anyway.</p>
<p> <br/> <br/> <b>static const SbTime &amp;	</b><b></b><b>getDelaySensorTimeout</b><b>()</b> <br/> <br/> Returns the current delay queue timeout value.</p>
<p> <br/> <br/> <b>static int	</b><b></b><b>doSelect</b><b>(int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *userTimeOut)</b> <br/> <br/> In order to keep timer and idle sensors running as expected, it is necessary that an Inventor application not block waiting for input. If the Inventor application uses the Xt utility library, this can be handled automatically. However, if the application is using its own event loop, this function is provided as a wrapper around <b><a href="/docs/linux/man/2-select/">select</a>(2)</b> that will handle Inventor tasks if necessary instead of blocking.</p>
 <h2>SEE ALSO</h2>
<p><b>SoBase, SoNode, SoEngine, SoField, SoInput, SoFile, SoPath, SoOneShotSensor, SoDataSensor, SoXt</b></p>
