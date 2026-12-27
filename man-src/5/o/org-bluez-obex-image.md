---
title: "org.bluez.obex.Image(5)"
name: "org-bluez-obex-image"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-obex-image/"
description: "org.bluez.obex.Image – BlueZ D-Bus OBEX Image API documentation"
---

<p>org.bluez.obex.Image - BlueZ D-Bus OBEX Image API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez.obex</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.obex.Image1 [experimental]</dd> 
<dt><b>Object path</b></dt> 
<dd>[Session object path]</dd>
</dl><h3>Methods</h3> <h3>object, dict Get(string targetfile, string handle, dict description)</h3>
<p>Retrieves the image corresponding to the handle and the description, as one of the descriptions retrieved by GetImageProperties, and store it in a local file.</p>
<p>If the &quot;transform&quot; property description exists it should be set to one of the value listed by GetImageProperties for this description.</p>
<p>If description is an empty dict, the native image will be retrieved.</p> <p>Possible errors:</p>
<dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl>
<h3>array{dict} Properties(string handle)</h3>
<p>Retrieves the image properties corresponding to the handle.</p>
<p>The first dict entry is mandatory and correspond to 'handle' and 'name' of the image.</p>
<p>The second dict entry is mandatory and correspond to the native description ('type':'native') of the image.</p>
<p>The following dict entries are optional and correspond to variant descriptions of the image. If the 'transform' entry exists in the description, it lists the available possible image transformations and should be set to one of them before using the description as parameter to <b>GetImage</b>.</p>
<p>Possible property values:</p> <dl> 
<dt><b>string type</b></dt> 
<dd>Type of dict properties. Mandatory for each dict. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;native&quot;</b></dt> 
 
<dt><b>&quot;variant&quot;</b></dt> 

</dl>
<dl> 
<dt><b>string encoding</b></dt> 
<dd>File encoding format. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;BMP&quot;</b></dt> 
 
<dt><b>&quot;GIF&quot;</b></dt> 
 
<dt><b>&quot;JPEG&quot;</b></dt> 
 
<dt><b>&quot;JPEG2000&quot;</b></dt> 
 
<dt><b>&quot;PNG&quot;</b></dt> 
 
<dt><b>&quot;WBMP&quot;</b></dt> 

</dl>
<dl> 
<dt><b>string pixel</b></dt> 
<dd>File encoding format size of form &quot;&lt;width&gt;*&lt;height&gt;&quot;.</dd> 
<dt><b>uint64 size</b></dt> 
<dd>File size.</dd> 
<dt><b>uint64 maxsize</b></dt> 
<dd>File maximum size.</dd> 
<dt><b>string transformation</b></dt> 
<dd>List of available transformations separated by space. <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>&quot;crop&quot;</b></dt> 
 
<dt><b>&quot;fill&quot;</b></dt> 
 
<dt><b>&quot;stretch&quot;</b></dt> 

</dl>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl><h3>object, dict GetThumbnail(string targetfile, string handle)</h3>
<p>Retrieves the image thumbnail corresponding to the handle and store it in a local file.</p>
<p>Possible errors:</p> <dl> 
<dt><b>org.bluez.obex.Error.InvalidArguments</b></dt> 
 
<dt><b>org.bluez.obex.Error.Failed</b></dt> 

</dl>
