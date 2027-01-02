---
title: "SoXtResource(3)"
name: "soxtresource"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtresource/"
description: "SoXtResource – used to retrieve X resources for SoXtComponents and widgets"
---

<p>SoXtResource – used to retrieve X resources for SoXtComponents and widgets</p> <h2>INHERITS FROM</h2>
<p>SoXtResource</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtResource.h&gt;</code></pre><p>Methods from class SoXtResource:</p><pre><code>SoXtResource(Widget w)
~SoXtResource()
SbBool getResource(char *resName, char *resClass, SbColor &amp;c)
SbBool getResource(char *resName, char *resClass, short &amp;i)
SbBool getResource(char *resName, char *resClass, unsigned short &amp;u)
SbBool getResource(char *resName, char *resClass, char *&amp;s)
SbBool getResource(char *resName, char *resClass, SbBool &amp;b)
SbBool getResource(char *resName, char *resClass, float &amp;f)</code></pre><h2>DESCRIPTION</h2>
<p>This class provides an easy to use interface for retrieving X resource values for widgets and components. Rather than use standard Xt calls to traverse up a widget hierarchy, this class performs its own traversal so that it may provide special care for widgets which are Inventor components. For instance, the Inventor Material Editor top level widget is a Motif form widget. Its class name is thus XmForm. <b>SoXtResource</b> knows that the editor is an Inventor component, though, so it uses the class name provided by the editor (in this case &quot;SoXtMaterialEditor&quot;) when looking up resource values.</p>
<p>EXAMPLE:</p>
<pre><b></b>
<b>SoXtResource xr( materialEditor-&gt;getWidget() );</b>
<b>xr.getResource(&quot;tile1Color&quot;, &quot;Tile1Color&quot;, color);</b>
<b>xr.getResource(&quot;updateFrequency&quot;, &quot;UpdateFrequency&quot;, freq);</b>
<b></b></pre> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtResource</b><b>(Widget w)</b> <br/> <br/> <b>	</b><b></b><b>~SoXtResource</b><b>()</b> <br/> <br/> Constructor and destructor. The constructor takes the widget for which it will retrieve resource values.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>getResource</b><b>(char *resName, char *resClass, SbColor &amp;c)</b> <br/> <br/> <b>SbBool	</b><b></b><b>getResource</b><b>(char *resName, char *resClass, short &amp;i)</b> <br/> <br/> <b>SbBool	</b><b></b><b>getResource</b><b>(char *resName, char *resClass, unsigned short &amp;u)</b> <br/> <br/> <b>SbBool	</b><b></b><b>getResource</b><b>(char *resName, char *resClass, char *&amp;s)</b> <br/> <br/> <b>SbBool	</b><b></b><b>getResource</b><b>(char *resName, char *resClass, SbBool &amp;b)</b> <br/> <br/> <b>SbBool	</b><b></b><b>getResource</b><b>(char *resName, char *resClass, float &amp;f)</b> <br/> <br/> This returns the X resource value for the specified resource name and class. There is no need to specify the widget hierarchy; this is automatically computed in the constructor.</p>
 <h2>NOTES</h2>
<p>Components will typically look up their own resources during <b>buildWidget()</b>. In order for a component to have its Inventor class name recognized by <b>SoXtResource</b>, it must call <b>SoXtComponent::registerWidget()</b> in its <b>buildWidget()</b> method. (This is done in every Inventor component.)</p> <h2>SEE ALSO</h2>
<p><b>X Resources (Xrm), X Intrinsics (Xt), SoXt, SoXtComponent</b></p>
