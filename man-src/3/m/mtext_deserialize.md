---
title: "mtext_deserialize(3)"
name: "mtext_deserialize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_deserialize/"
description: "mtext_deserialize –"
---

<p>mtext_deserialize –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MText* mtext_deserialize (MText * mt)</code></pre><h2>DESCRIPTION</h2>
<pre>@brief Deserialize text properties in an M-text.
The mtext_deserialize() function deserializes M-text @b mt.  @b mt
must be an XML having the following DTD.
</pre>

<pre>&lt;!DOCTYPE mtext [
  &lt;!ELEMENT mtext (property*,body+)&gt;
  &lt;!ELEMENT property EMPTY&gt;
  &lt;!ELEMENT body (#PCDATA)&gt;
  &lt;!ATTLIST property key CDATA #REQUIRED&gt;
  &lt;!ATTLIST property value CDATA #REQUIRED&gt;
  &lt;!ATTLIST property from CDATA #REQUIRED&gt;
  &lt;!ATTLIST property to CDATA #REQUIRED&gt;
  &lt;!ATTLIST property control CDATA #REQUIRED&gt;
 ]&gt;
</pre>

<pre>This function depends on the libxml2 library.  If the m17n library
is configured without libxml2, this function always fail.
@par Return value:
If the operation was successful, mtext_deserialize() returns the
resulting M-text.  Otherwise it returns @c NULL and assigns an error
code to the external variable #merror_code.
@par See Also:
mtext_serialize(), #Mtext_prop_deserializer   
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
