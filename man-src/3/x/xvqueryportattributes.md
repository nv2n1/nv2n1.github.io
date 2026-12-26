---
title: "xvqueryportattributes(3)"
name: "xvqueryportattributes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvqueryportattributes/"
description: "XvQueryPortAttributes – return list of attributes of a video port"
---

<p>XvQueryPortAttributes – return list of attributes of a video port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
XvAttribute* XvQueryPortAttributes(Display *dpy,
                 XvPortID port,  int *p_num_attributes);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port whose adaptor is to be queried for its list of attributes.</dd> 
<dt><i>p_num_attributes</i></dt> 
<dd>A pointer to where the number of attributes returned in the array is written.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvqueryportattributes/">XvQueryPortAttributes</a></b>(3)<b>returns</b>the<b>number</b>of<b>attributes</b> and an array of XvAttributes valid for the given port. The array may be freed with <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3).</p> <h2>RETURN VALUES</h2>
<p>XvAttribute has the following structure:</p>
<pre>    typedef struct {
      int flags;
      int min_value;
      int max_value;
      char *name;
    } XvAttribute;
</pre>
<dl> 
<dt><i>flags</i></dt> 
<dd>May be XvGettable or XvSettable or both OR'd together indicating the particular attribute is readable, writeable or readable and writeable.</dd> 
<dt><i>min_value</i></dt> 
<dd>The minimum attribute values which are valid for the driver.</dd> 
<dt><i></i></dt> 
<dd>The maximum attribute values which are valid for the driver.</dd> 
<dt><i>name</i></dt> 
<dd>A string describing the name of the attribute that may be used to retrieve the Atom for the particular attribute.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvgetportattribute/">XvGetPortAttribute</a></b>(3), <b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3)</p>
