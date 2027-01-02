---
title: "daps-init(1)"
name: "daps-init"
section: "1"
letter: "d"
url: "/docs/linux/man/1-daps-init/"
description: "daps-init – A command to set up a DAPS documentation directory."
---

<p>daps-init – A command to set up a DAPS documentation directory.</p> <h2>SYNOPSIS</h2>
<pre><code>daps-init {--docdir PATH_TO_DOC_DIR} [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>daps-init is used to create a DAPS documentation project from scratch. It automatically sets up the key files and directory structure needed and creates an example DocBook 4 or 5 document which can be used to explore DAPS' functionality.</p>
<p>Specifying the project directory with --docdir is mandatory, all other options are optional. Specifying a name for the document with --name is recommended—it will be used in filenames. Setting the title of the document with --title is also recommended.</p> <h2>OPTIONS</h2>
<p>--docdir <i>DIR</i></p>
<p>Path to the project directory under which the DAPS environment will be set up. If the directory does not exists, it will be created. Mandatory.</p>
<p>--dapsroot <i>DIR</i></p>
<p>Specify the path to the directory where daps-init can find the template files (directory init-templates/). This is only necessary if you have installed DAPS in a custom directory. Default: /usr/share/daps</p>
<p>--date <i>YYYY-MM-DD</i></p>
<p>Specify a date in the format YYYY-MM-DD. Will be used to set the publication date of the document. (&lt;date/&gt; in the document's info section). Default: Current date (&lt;?dbtimestamp format=\&quot;B d, Y\&quot;?&gt;)</p>
<p>--docbook4</p>
<p>Create a document in DocBook 4 format (default).</p>
<p>--docbook5</p>
<p>Create a document in DocBook 5 format.</p>
<p>--name <i>NAME</i></p>
<p>String that will be used in filenames (e.g. when generating PDF or HTML output). Only use letters, digits, dashes and underscores [A-Za-z0-9-_]. Default: daps-example</p>
<p>--productname &quot;<i>PRODUCT</i>&quot;</p>
<p>Specify a name for the product the document describes. Will be used in the subtitle of the document (&lt;productname/&gt; in the document's info section).</p>
<p>--productnumber &quot;<i>PRODUCT_VERSION</i>&quot;</p>
<p>Specify a version for the product the document describes. Will be used in the subtitle of the document (&lt;productnumber/&gt; in the document's info section). Requires --productname.</p>
<p>--rootelement article|book</p>
<p>DocBook root element of the example document. Currently supported are &quot;book&quot; and &quot;article&quot; (default).</p>
<p>--title &quot;<i>TITLE</i>&quot;</p>
<p>Title of the document. Default: &quot;DAPS Example&quot;</p> <h2>SEE ALSO</h2>
<p><b>https://opensuse.github.io/daps/</b></p>
<p>DAPS project homepage</p> <h2>AUTHOR</h2>
<p><b>Frank Sundermeyer</b> &lt;fsundermeyer@opensuse.org&gt;</p>
<p>Developer</p>
