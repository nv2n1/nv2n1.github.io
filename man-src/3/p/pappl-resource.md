---
title: "pappl-resource(3)"
name: "pappl-resource"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pappl-resource/"
description: "pappl-resource – pappl resource functions"
---

<p>pappl-resource – pappl resource functions</p> <h2>LIBRARY</h2>
<p>Printer Application Framework (libpappl, &quot;pkg-config --cflags --libs pappl&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pappl/pappl.h&gt;
typedef struct _pappl_printer_s pappl_printer_t;
typedef struct _pappl_system_s pappl_system_t;
void
papplPrinterAddLink(pappl_printer_t *printer, const char *label, const char *path_or_url, bool secure);
void
papplSystemAddLink(pappl_system_t *system, const char *label, const char *path_or_url, bool secure);
void
papplSystemAddResourceCallback(pappl_system_t *system, const char *path, const char *format, pappl_resource_cb_t cb, void *data);
void
papplSystemAddResourceData(pappl_system_t *system, const char *path, const char *format, const void *data, size_t datalen);
void
papplSystemAddResourceDirectory(pappl_system_t *system, const char *basepath, const char *directory);
void
papplSystemAddResourceFile(pappl_system_t *system, const char *path, const char *format, const char *filename);
void
papplSystemAddResourceString(pappl_system_t *system, const char *path, const char *format, const char *data);
void
papplSystemAddStringsData(pappl_system_t *system, const char *path, const char *language, const char *data);
void
papplSystemAddStringsFile(pappl_system_t *system, const char *path, const char *language, const char *filename);
void
papplSystemRemoveResource(pappl_system_t *system, const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>PAPPL</b> resource functions manage resource files, callbacks, and links in the printer application.</p> <h2>FUNCTIONS</h2> <h3>papplPrinterAddLink</h3>
<p>Add a printer link to the navigation header.</p>

<pre>void papplPrinterAddLink (
    pappl_printer_t *printer,
    const char *label,
    const char *path_or_url,
    pappl_loptions_t options
);</pre>
<p>This function adds a navigation link for a printer. The &quot;path_or_url&quot; argument specifies a absolute path such as &quot;/ipp/print/example/page&quot; or an absolute URL such as &quot;https://www.example.com/&quot;. The &quot;options&quot; argument specifies where the link is shown and whether the link should redirect an absolute path to the secure (&quot;https://.../path&quot;) web interface.</p> <h3>papplPrinterRemoveLink</h3>
<p>Remove a printer link from the navigation header.</p>

<pre>void papplPrinterRemoveLink (
    pappl_printer_t *printer,
    const char *label
);</pre>
<p>This function removes the named link for the printer.</p> <h3>papplSystemAddLink</h3>
<p>Add a link to the navigation header.</p>

<pre>void papplSystemAddLink (
    pappl_system_t *system,
    const char *label,
    const char *path_or_url,
    pappl_loptions_t options
);</pre>
<p>This function adds a navigation link for the system. The &quot;path_or_url&quot; argument specifies a absolute path such as &quot;/page&quot; or an absolute URL such as &quot;https://www.example.com/&quot;. The &quot;options&quot; argument specifies where the link is shown and whether the link should redirect an absolute path to the secure (&quot;https://.../path&quot;) web interface.</p> <h3>papplSystemAddResourceCallback</h3>
<p>Add a dynamic resource that uses a <br/> callback function.</p>

<pre>void papplSystemAddResourceCallback (
    pappl_system_t *system,
    const char *path,
    const char *format,
    pappl_resource_cb_t cb,
    void *data
);</pre>
<p>This function adds a dynamic resource at the specified path. When a client GET or POST request is received at the specified path, the &quot;cb&quot; function will be called with the client pointer and &quot;data&quot; pointer to respond to it.</p>
<p>Resource callbacks are most often used to implement custom web pages.</p>
<dl> 
<dt>5</dt> 
<dd>Note: Any custom web page that is added prior to calling the</dd> 
<dt>5</dt> 
<dd><i>papplSystemRun</i> function will replace the corresponding standard web</dd> 
<dt>5</dt> 
<dd>page at the same path.</dd>
</dl> <h3>papplSystemAddResourceData</h3>
<p>Add a static data resource.</p>

<pre>void papplSystemAddResourceData (
    pappl_system_t *system,
    const char *path,
    const char *format,
    const void *data,
    size_t datalen
);</pre>
<p>This function adds a static resource at the specified path. The provided data is not copied to the resource and must remain stable for as long as the resource is added to the system.</p>
<dl> 
<dt>5</dt> 
<dd>Note: Any resource that is added prior to calling the <i>papplSystemRun</i></dd> 
<dt>5</dt> 
<dd>function will replace the corresponding standard resource at the same path.</dd>
</dl> <h3>papplSystemAddResourceDirectory</h3>
<p>Add external files in a directory as <br/> resources.</p>

<pre>void papplSystemAddResourceDirectory (
    pappl_system_t *system,
    const char *basepath,
    const char *directory
);</pre>
<p>This function adds static resources from the specified directory under the specified path. The directory is scanned and only those files present at the time of the call are available, and those files must remain stable for as long as the resources are added to the system..</p>
<dl> 
<dt>5</dt> 
<dd>Note: Any resource that is added prior to calling the <i>papplSystemRun</i></dd> 
<dt>5</dt> 
<dd>function will replace the corresponding standard resource at the same path.</dd>
</dl> <h3>papplSystemAddResourceFile</h3>
<p>Add an external file as a resource.</p>

<pre>void papplSystemAddResourceFile (
    pappl_system_t *system,
    const char *path,
    const char *format,
    const char *filename
);</pre>
<p>This function adds a static resource at the specified path. The provided file is not copied to the resource and must remain stable for as long as the resource is added to the system.</p>
<dl> 
<dt>5</dt> 
<dd>Note: Any resource that is added prior to calling the <i>papplSystemRun</i></dd> 
<dt>5</dt> 
<dd>function will replace the corresponding standard resource at the same path.</dd>
</dl> <h3>papplSystemAddResourceString</h3>
<p>Add a static data resource as a C string.</p>

<pre>void papplSystemAddResourceString (
    pappl_system_t *system,
    const char *path,
    const char *format,
    const char *data
);</pre>
<p>This function adds a static resource at the specified path. The provided data is not copied to the resource and must remain stable for as long as the resource is added to the system.</p>
<dl> 
<dt>5</dt> 
<dd>Note: Any resource that is added prior to calling the <i>papplSystemRun</i></dd> 
<dt>5</dt> 
<dd>function will replace the corresponding standard resource at the same path.</dd>
</dl> <h3>papplSystemAddStringsData</h3>
<p>Add a static localization file resource.</p>

<pre>void papplSystemAddStringsData (
    pappl_system_t *system,
    const char *path,
    const char *language,
    const char *data
);</pre>
<p>This function adds a static localization resource at the specified path. Localization files use the NeXTStep strings (&quot;text/strings&quot;) format defined in PWG Candidate Standard 5100.13-2013. The provided data is not copied to the resource and must remain stable for as long as the resource is added to the system.</p>
<dl> 
<dt>5</dt> 
<dd>Note: Any resource that is added prior to calling the <i>papplSystemRun</i></dd> 
<dt>5</dt> 
<dd>function will replace the corresponding standard resource at the same path.</dd>
</dl> <h3>papplSystemAddStringsFile</h3>
<p>Add an external localization file resource.</p>

<pre>void papplSystemAddStringsFile (
    pappl_system_t *system,
    const char *path,
    const char *language,
    const char *filename
);</pre>
<p>This function adds a static localization resource at the specified path. Localization files use the NeXTStep strings (&quot;text/strings&quot;) format defined in PWG Candidate Standard 5100.13-2013. The provided file is not copied to the resource and must remain stable for as long as the resource is added to the system.</p>
<dl> 
<dt>5</dt> 
<dd>Note: Any resource that is added prior to calling the <i>papplSystemRun</i></dd> 
<dt>5</dt> 
<dd>function will replace the corresponding standard resource at the same path.</dd>
</dl> <h3>papplSystemRemoveLink</h3>
<p>Remove a link from the navigation header.</p>

<pre>void papplSystemRemoveLink (
    pappl_system_t *system,
    const char *label
);</pre>
<p>This function removes the named link for the system.</p> <h3>papplSystemRemoveResource</h3>
<p>Remove a resource at the specified path.</p>

<pre>void papplSystemRemoveResource (
    pappl_system_t *system,
    const char *path
);</pre>
<p>This function removes a resource at the specified path.</p> <h2>SEE ALSO</h2>
<p><b>pappl</b>(1), <b>pappl-client</b>(3), <b>pappl-device</b>(3), <b>pappl-job</b>(3), <b>pappl-log</b>(3), <b>pappl-mainline</b>(3), <b>pappl-makeresheader</b>(1), <b>pappl-printer</b>(3), <b>pappl-resource</b>(3), <b>pappl-system</b>(3), https://www.msweet.org/pappl</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 by Michael R Sweet.</p>
<p><b>PAPPL</b> is licensed under the Apache License Version 2.0 with an (optional) exception to allow linking against GPL2/LGPL2 software (like older versions of CUPS), so it can be used <i>freely</i> in any project you'd like. See the files &quot;LICENSE&quot; and &quot;NOTICE&quot; in the source distribution for more information.</p>
