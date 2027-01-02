---
title: "rasterizer(1)"
name: "rasterizer"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasterizer/"
description: "rasterizer – SVG conversion"
---

<p>rasterizer – SVG conversion</p>
 <h2>SYNOPSIS</h2>
<pre><code>rasterizer [options] files</code></pre><h2>DESCRIPTION</h2>
<p>Rasterizer is a program to convert SVG files to various formats, namely PNG, JPEG and PDF.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> &lt;dir|file&gt;</dt> 

<dd>output directory. If there is a single input file, this can be a file.</dd></dl>
<dl> 
<dt><b>-m</b> &lt;mimeType&gt;</dt> 

<dd>output mime type. Should be one of <i>image/jpg</i>, <i>image/jpeg</i>, <i>image/jpe</i>, <i>image/png</i>, <i>image/tiff</i> or <i>application/pdf</i>.  </dd></dl>
<dl> 
<dt><b>-w</b> &lt;width&gt;</dt> 

<dd>output width. This is a floating point value.</dd></dl>
<dl> 
<dt><b>-h</b> &lt;height&gt;</dt> 

<dd>output height. This is a floating point value.</dd></dl>
<dl> 
<dt><b>-maxw</b> &lt;width&gt;</dt> 

<dd>Maximum output width. This is a floating point value.</dd></dl>
<dl> 
<dt><b>-maxh</b> &lt;height&gt;</dt> 

<dd>Maximum output height. This is a floating point value.</dd></dl>
<dl> 
<dt><b>-a</b> &lt;area&gt;</dt> 

<dd>output area. The format for &lt;area&gt; is x,y,w,h, where x, y, w and h are floating point values.</dd></dl>
<dl> 
<dt><b>-bg</b> &lt;color&gt;</dt> 

<dd>output color. The format for &lt;color&gt; is a.r.g.b, where a, r, g and b are integer values.</dd></dl>
<dl> 
<dt><b>-cssMedia</b> &lt;media&gt;</dt> 

<dd>CSS media type for which the source SVG files should be converted.</dd></dl>
<dl> 
<dt><b>-cssAlternate</b> &lt;alternate&gt;</dt> 

<dd>CSS alternate stylesheet to use when converting the source SVG files.</dd></dl>
<dl> 
<dt><b>-cssUser</b> &lt;userStylesheet&gt;</dt> 

<dd>CSS user stylesheet URI to apply to converted SVG documents in addition to any other referened or embedded stylesheets.</dd></dl>
<dl> 
<dt><b>-font-family</b> &lt;defaultFontFamily&gt;</dt> 

<dd>Value used as a default when no font-family value is specified.</dd></dl>
<dl> 
<dt><b>-lang</b> &lt;userLanguage&gt;</dt> 

<dd>User language to use when converting SVG documents.</dd></dl>
<dl> 
<dt><b>-q</b> &lt;quality&gt;</dt> 

<dd>Quality for the output image. This is only relevant for the image/jpeg mime type.</dd></dl>
<dl> 
<dt><b>-indexed</b> (1|2|4|8)</dt> 

<dd>Reduces the image to given number of bits per pixel using an adaptive palette, resulting in an Indexed image. This is currently only supported for PNG conversion.</dd></dl>
<dl> 
<dt><b>-dpi</b> &lt;resolution&gt;</dt> 

<dd>Resolution for the output image.</dd></dl>
<dl> 
<dt><b>-validate</b></dt> 

<dd>Controls whether the source SVG files should be validated.</dd></dl>
<dl> 
<dt><b>-onload</b></dt> 

<dd>Controls if the source SVG files must be rasterize after dispatching the 'onload' event.</dd></dl>
<dl> 
<dt><b>-scriptSecurityOff</b> removes any security check on the scripts running</dt> 

<dd>as a result of dispatching the onload event.</dd></dl>
<dl> 
<dt><b>-anyScriptOrigin</b> controls whether scripts can be loaded from</dt> 

<dd>any location. By default, scripts can only be loaded from</dd> 
 
<dd>the same location as the document referencing them.</dd></dl>
<dl> 
<dt><b>-scripts</b> &lt;listOfAllowedScripts&gt; List of script types (i.e.,</dt> 

<dd>values for the type attribute in the &lt;script&gt; tag) which should be loaded.</dd></dl>
<dl> 
<dt><b>-d</b> &lt;dir|file&gt;</dt> 

<dd>output directory. If there is a single input file, this can be a file.</dd></dl>
<dl> 
<dt><b>-m</b> &lt;mimeType&gt;</dt> 

<dd>output mime type.</dd></dl>
<dl> 
<dt><b>-w</b> &lt;width&gt;</dt> 

<dd>output width. This is a floating point value.</dd></dl>
<dl> 
<dt><b>-h</b> &lt;height&gt;</dt> 

<dd>output height. This is a floating point value.</dd></dl>
<dl> 
<dt><b>-maxw</b> &lt;width&gt;</dt> 

<dd>Maximum output width. This is a floating point value.</dd></dl>
<dl> 
<dt><b>-maxh</b> &lt;height&gt;</dt> 

<dd>Maximum output height. This is a floating point value.</dd></dl>
<dl> 
<dt><b>-a</b> &lt;area&gt;</dt> 

<dd>output area. The format for &lt;area&gt; is x,y,w,h, where x, y, w and h are floating point values.</dd></dl>
<dl> 
<dt><b>-bg</b> &lt;color&gt;</dt> 

<dd>output color. The format for &lt;color&gt; is a.r.g.b, where a, r, g and b are integer values.</dd></dl>
<dl> 
<dt><b>-cssMedia</b> &lt;media&gt;</dt> 

<dd>CSS media type for which the source SVG files should be converted.</dd></dl>
<dl> 
<dt><b>-cssAlternate</b> &lt;alternate&gt;</dt> 

<dd>CSS alternate stylesheet to use when converting the source SVG files.</dd></dl>
<dl> 
<dt><b>-cssUser</b> &lt;userStylesheet&gt;</dt> 

<dd>CSS user stylesheet URI to apply to converted SVG documents in addition to any other referened or embedded stylesheets.</dd></dl>
<dl> 
<dt><b>-font-family</b> &lt;defaultFontFamily&gt;</dt> 

<dd>Value used as a default when no font-family value is specified.</dd></dl>
<dl> 
<dt><b>-lang</b> &lt;userLanguage&gt;</dt> 

<dd>User language to use when converting SVG documents.</dd></dl>
<dl> 
<dt><b>-q</b> &lt;quality&gt;</dt> 

<dd>Quality for the output image. This is only relevant for the image/jpeg mime type.</dd></dl>
<dl> 
<dt><b>-indexed</b> (1|2|4|8)</dt> 

<dd>Reduces the image to given number of bits per pixel using an adaptive palette, resulting in an Indexed image. This is currently only supported for PNG conversion.</dd></dl>
<dl> 
<dt><b>-dpi</b> &lt;resolution&gt;</dt> 

<dd>Resolution for the output image.</dd></dl>
<dl> 
<dt><b>-validate</b></dt> 

<dd>Controls whether the source SVG files should be validated.</dd></dl>
<dl> 
<dt><b>-onload</b></dt> 

<dd>Controls if the source SVG files must be rasterize after dispatching the 'onload' event.</dd></dl>
<dl> 
<dt><b>-scriptSecurityOff</b></dt> 
<dd>removes any security check on the scripts running as a result of dispatching the onload event. Always enabled, as in most cases, <b>rasterizer</b> just fails to run without this option. See <i>-scriptSecurityOn</i>  </dd> 
<dt><b>-scriptSecurityOn</b></dt> 
<dd>If this is the <i>first</i> argument on the command-line, turn security back on. You'll most likely be hit by the possible bug mentioned below.  </dd> 
<dt><b>-anyScriptOrigin</b></dt> 
<dd>controls whether scripts can be loaded from any location. By default, scripts can only be loaded from the same location as the document referencing them.</dd> 
<dt><b>-scripts &lt;listOfAllowedScripts&gt;</b></dt> 
<dd>List of script types (i.e., values for the type attribute in the &lt;script&gt; tag) which should be loaded.  </dd>
</dl> <h2>BUGS</h2>
<p>If <b>rasterizer</b> fails with an error in the spirit of:</p>
<p>Exception in thread &quot;main&quot; java.security.AccessControlException: access denied (java.util.PropertyPermission java.security.policy write) <br/> at java.security.AccessControlContext.checkPermission(AccessControlContext.java:323) <br/> at java.security.AccessController.checkPermission(AccessController.java:546) <br/> at java.lang.SecurityManager.checkPermission(SecurityManager.java:532) <br/> at java.lang.System.setProperty(System.java:727)</p>
<p>Run it with the <i>-scriptSecurityOff</i> option on. It seems in some cases the security design is slighlty too strong. This might become the default some day.</p>
 <h2>JAVA-WRAPPERS NOTE</h2>
<p>This program is a shell script wrapper based on <b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7). You therefore benefit from several features; please see the <b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7) manual page for more information about them.</p>

 <h2>AUTHORS</h2>
<p><b>rasterizer</b> is part of <b>batik</b>, written by the Apache Software Foundation.</p>
<p>This manual page was written by Vincent Fourmond &lt;fourmond@debian.org&gt; for the Debian Project, but may be used by others.</p>
 <h2>SEE ALSO</h2>
<p>The web page of <b>batik</b>, http://xml.apache.org/batik</p>
<p><b><a href="/docs/linux/man/7-java-wrappers/">java-wrappers</a></b>(7)</p>
