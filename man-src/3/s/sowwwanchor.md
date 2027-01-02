---
title: "SoWWWAnchor(3)"
name: "sowwwanchor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sowwwanchor/"
description: "SoWWWAnchor – separator group node with a URL hyperlink"
---

<p>SoWWWAnchor – separator group node with a URL hyperlink</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoSeparator &gt; SoLocateHighlight &gt; SoWWWAnchor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoWWWAnchor.h&gt;
typedef void SoWWWAnchorCB(const SbString &amp;url, void *userData, SoWWWAnchor *node)</code></pre><p>enum Mapping { SoWWWAnchor::NONE Do not add information to the URL SoWWWAnchor::POINT Add object-space coordinates to URL }</p><p>Fields from class SoWWWAnchor:</p><p>SoSFString name SoSFString description SoSFEnum map</p><p>Fields from class SoLocateHighlight:</p><p>SoSFColor color SoSFEnum style SoSFEnum mode</p><p>Fields from class SoSeparator:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Methods from class SoWWWAnchor:</p><pre><code>SoWWWAnchor()
static SoType getClassTypeId()
void setFullURLName(const SbString &amp;url)
const SbString &amp; getFullURLName()
static void setFetchURLCallBack(SoWWWAnchorCB *f, void *userData)
static void setHighlightURLCallBack(SoWWWAnchorCB *f, void *userData)</code></pre><p>Methods from class SoSeparator:</p><pre><code>static void setNumRenderCaches(int howMany)
static int getNumRenderCaches()</code></pre><p>Methods from class SoGroup:</p><pre><code>void addChild(SoNode *child)
void insertChild(SoNode *child, int newChildIndex)
SoNode * getChild(int index) const
int findChild(const SoNode *child) const
int getNumChildren() const
void removeChild(int index)
void removeChild(SoNode *child)
void removeAllChildren()
void replaceChild(int index, SoNode *newChild)
void replaceChild(SoNode *oldChild, SoNode *newChild)</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
SbBool set(const char *fieldDataString)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>This node defines a separator group which has a URL (Universal Resource Locator) hyperlink. When clicked on, this node invokes an application callback to fetch the URL. The application may fetch the data itself, or call a World Wide Web browser like the HTML based <b>Netscape Navigator</b> or the VRML based <b>WebSpace Navigator</b> to load the URL.</p> <h2>FIELDS</h2><p><b>SoSFString	</b><b></b><b>name</b> <br/> <br/> URL which the application will be called back to fetch when this node is activated by a left mouse click (e.g. &quot;http://www.sgi.com/Technology/Inventor&quot;).</p>
<p> <br/> <br/> <b>SoSFString	</b><b></b><b>description</b> <br/> <br/> A description of the URL which may make more sense to users than the URL itself (e.g. &quot;The Open Inventor Home Page&quot;).</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>map</b> <br/> <br/> Specifies what additional information should be added to the end of the URL when passed back to the application for fetching. If set to <b>POINT</b>, then the x,y,z location of the object space intersection point when the mouse was clicked will be suffixed to the URL. Since the comma character does not transmit through some web browsers, it is written in hex form (e.g. if the intersection point is 17,4.5,1 the URL passed to the application callback would be &quot;http://www.sgi.com/Technology/Inventor?17%2c4.5%2c1&quot;).</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoWWWAnchor</b><b>()</b> <br/> <br/> Creates an anchor node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setFullURLName</b><b>(const SbString &amp;url)</b> <br/> <br/> <b>const SbString &amp;	</b><b></b><b>getFullURLName</b><b>()</b> <br/> <br/> If the name field contains a relative URL (e.g. &quot;foo.wrl&quot; instead of &quot;http://bogus.com/foo.wrl&quot;), the anchor cannot resolve the URL reference. This method allows the application to tell the anchor what it's full URL should be. <b>getFullURLName()</b> returns the fullURL set here, or if not set, returns the contents of the name field.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setFetchURLCallBack</b><b>(SoWWWAnchorCB *f, void *userData)</b> <br/> <br/> Application callbacks invoked when the mouse is clicked on an anchor so that the application can fetch the URL or call Netscape or WebSpace to fetch the URL.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setHighlightURLCallBack</b><b>(SoWWWAnchorCB *f, void *userData)</b> <br/> <br/> Application callbacks invoked when the mouse is moved over an anchor so that the app can provide feedback such as changing the cursor, or displaying the anchor description and name.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoHandleEventAction</b> <br/> <br/> When the left mouse is clicked over a child of this anchor node, the application is called back to fetch the URL (see setFetchURLCallBack()).</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>WWWAnchor {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
mode	AUTO
style	EMISSIVE
color	0.3 0.3 0.3
name	&quot;&lt;Undefined URL&gt;&quot;
description	&quot;&quot;
map	NONE
}</pre> <h2>SEE ALSO</h2>
<p><b>SoWWWInline</b></p>
