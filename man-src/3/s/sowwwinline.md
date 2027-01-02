---
title: "SoWWWInline(3)"
name: "sowwwinline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sowwwinline/"
description: "SoWWWInline – node that refers to children through a URL"
---

<p>SoWWWInline – node that refers to children through a URL</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoWWWInline</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoWWWInline.h&gt;
typedef void SoWWWInlineFetchURLCB(const SbString &amp;url, void *userData, SoWWWInline *node)</code></pre><p>enum BboxVisibility { SoWWWInline::NEVER Do not show bounding box SoWWWInline::UNTIL_LOADED Show bounding box (if specified) until data is loaded SoWWWInline::ALWAYS Show bounding box along with data }</p><p>Fields from class SoWWWInline:</p><p>SoSFString name SoSFVec3f bboxCenter SoSFVec3f bboxSize SoSFNode alternateRep</p><p>Methods from class SoWWWInline:</p><pre><code>SoWWWInline()
static SoType getClassTypeId()
void setFullURLName(const SbString &amp;url)
const SbString &amp; getFullURLName()
SoGroup * copyChildren() const
void requestURLData()
SbBool isURLDataRequested() const
SbBool isURLDataHere() const
void cancelURLDataRequest()
void setChildData(SoNode *urlData)
SoNode * getChildData() const
static void setFetchURLCallBack(SoWWWInlineFetchURLCB *f, void *userData)
static void setBoundingBoxVisibility(BboxVisibility b)
static BboxVisibility getBoundingBoxVisibility()
static void setBoundingBoxColor(SbColor &amp;c)
static const SbColor &amp; getBoundingBoxColor()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This node refers to children through a URL (Universal Resource Locator). The application is responsible for actually fetching data from the URL for an SoWWWInline node to display.</p> <h2>FIELDS</h2><p><b>SoSFString	</b><b></b><b>name</b> <br/> <br/> Specifies the URL which the application should fetch as child data to this node (e.g. &quot;http://bogus.com/homeWorld.wrl.gz&quot;).</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>bboxCenter</b> <br/> <br/> Defines the center of the bounding box surrounding the URL child data.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>bboxSize</b> <br/> <br/> Defines the size of the bounding box surrounding the URL child data.</p>
<p> <br/> <br/> <b>SoSFNode	</b><b></b><b>alternateRep</b> <br/> <br/> Specifies child data that can be used instead of fetching data from the URL. On read, if this field is set and there is no fetch URL callback registered, the alternateRep will be used as the child data. Otherwise, it is the applications responsibility to set the child data (see <b>setChildData()</b>).</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoWWWInline</b><b>()</b> <br/> <br/> Creates an inline node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setFullURLName</b><b>(const SbString &amp;url)</b> <br/> <br/> <b>const SbString &amp;	</b><b></b><b>getFullURLName</b><b>()</b> <br/> <br/> If the name field contains a relative URL (e.g. &quot;foo.wrl&quot; instead of &quot;http://bogus.com/foo.wrl&quot;), the inline cannot resolve the URL reference. This method allows the application to tell the anchor what it's full URL should be. <b>getFullURLName()</b> returns the fullURL set here, or if not set, returns the contents of the name field.</p>
<p> <br/> <br/> <b>SoGroup *	</b><b></b><b>copyChildren</b><b>() const</b> <br/> <br/> Return a copy of the hidden children as a Group. The children are set by the application through <b>setChildData()</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>requestURLData</b><b>()</b> <br/> <br/> Request that URL data be fetched. This will invoke the application callback to actually fetch the data and can be called before the inline does this for itself (see <b>setFetchURLCallBack()</b>).</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isURLDataRequested</b><b>() const</b> <br/> <br/> <b>SbBool	</b><b></b><b>isURLDataHere</b><b>() const</b> <br/> <br/> Return whether URL data has been requested and whether that data is here (i.e. whether <b>setChildData()</b> has been called.)</p>
<p> <br/> <br/> <b>void	</b><b></b><b>cancelURLDataRequest</b><b>()</b> <br/> <br/> Cancel the active URL data fetch request.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setChildData</b><b>(SoNode *urlData)</b> <br/> <br/> <b>SoNode *	</b><b></b><b>getChildData</b><b>() const</b> <br/> <br/> Set/get the child data the inline should display. The application should set child data after it has fetched data for an inline node.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setFetchURLCallBack</b><b>(SoWWWInlineFetchURLCB *f, void *userData)</b> <br/> <br/> Application callbacks invoked when the inline needs its URL data fetched. This happens the first time the inline is rendered, or if it needs to compute a bounding box and the bboxSize field is not set, or when <b>requestURLData()</b> is called.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setBoundingBoxVisibility</b><b>(BboxVisibility b)</b> <br/> <br/> <b>static BboxVisibility	</b><b></b><b>getBoundingBoxVisibility</b><b>()</b> <br/> <br/> This allows the application to specify when bounding boxes are displayed. The bounding box can be rendered along with the children (<b>ALWAYS</b>), only until the child data is loaded (<b>UNTIL_LOADED</b>), or not at all (<b>NEVER</b>). Default is <b>UNTIL_LOADED</b></p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setBoundingBoxColor</b><b>(SbColor &amp;c)</b> <br/> <br/> <b>static const SbColor &amp;	</b><b></b><b>getBoundingBoxColor</b><b>()</b> <br/> <br/> This allows the application to specify the color of bounding boxes displayed.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> This renders the child data if it has been set by the application. It will render a wireframe bounding box as specified by the <b>bboxCenter</b> and <b>bboxSize</b> fields, and the setting passed to <b>setBoundingBoxVisibility()</b>. If no fetch URL callback is set and the <b>alternateRep</b> is not NULL, the <b>alternateRep</b> will be rendered until child data has been set.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>WWWInline {</b>
name	&quot;&lt;Undefined file&gt;&quot;
bboxCenter	0 0 0
bboxSize	0 0 0
alternateRep	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoWWWAnchor, SoFile</b></p>
