---
title: "amraw(8)"
name: "amraw"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amraw/"
description: "amraw – Amanda Application open and read data"
---

<p>amraw – Amanda Application open and read data</p> <h2>DESCRIPTION</h2>
<p>Amraw is an Amanda Application API script. It should not be run by users directly. It uses dd to backup and restore data.</p>
<p>Amraw can backup only one directory entry, it can be a single file, a raw device, anything that amanda can open and read.</p>
<p>The <b>diskdevice</b> in the disklist (DLE) must be the filename amraw open and read.</p>
<p>Restore is done in place, an open is done and the data is written to it. A file owned by root and permission 0600 is create if the directory entry doesn't exist before the restore.</p>
<p>Only full backup is allowed</p> <h2>PROPERTIES</h2>
<p>This section lists the properties that control amgtar's functionality. See <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7) for information on application properties and how they are configured.</p>
<p>DIRECTORY</p> <p>Used only for restore command, can be a device name or file, the data will be restored to it.</p> <h2>EXAMPLE</h2>
<pre>  define application-tool app_amraw {
    plugin &quot;amraw&quot;
  }</pre>
<p>A dumptype using this application might look like:</p>

<pre>  define dumptype amraw {
    global
    program &quot;APPLICATION&quot;
    application &quot;app_amraw&quot;
  }</pre><p>Note that the <i>program</i> parameter must be set to <i>&quot;APPLICATION&quot;</i> to use the <i>application</i> parameter.</p><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/7-amanda-applications/">amanda-applications</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
