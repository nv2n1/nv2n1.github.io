---
title: "pinot-index(1)"
name: "pinot-index"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pinot-index/"
description: "pinot-index – Index documents from the command-line"
---

<p>pinot-index – Index documents from the command-line</p> <h2>SYNOPSIS</h2>
<pre><code>pinot-index [OPTIONS] --db DATABASE URLS</code></pre><h2>DESCRIPTION</h2>
<p>ModuleFactory::loadModules: xapian is supported by libxapianbackend.so pinot-index - Index documents from the command-line</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--backend</b></dt> 
<dd>name of back-end to use (default xapian)</dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>check whether the given URL is in the index</dd> 
<dt><b>-d</b>, <b>--db</b></dt> 
<dd>path to, or name of, index to use (mandatory)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-i</b>, <b>--index</b></dt> 
<dd>index the given URL</dd> 
<dt><b>-o</b>, <b>--override</b></dt> 
<dd>MIME type detection override, as TYPE:EXT</dd> 
<dt><b>-s</b>, <b>--showinfo</b></dt> 
<dd>show information about the document</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Supported back-ends are: 'xapian'</p> <h2>EXAMPLES</h2>
<p>pinot-index --check --showinfo --backend xapian --db ~/.pinot/daemon ../Bozo.txt</p>
<p>pinot-index --index --db Docs https://github.com/FabriceColin/pinot</p>
<p>pinot-index --index --db Docs --override text/x-rst:rst /usr/share/doc/python-kitchen-1.1.1/docs/index.rst</p>
<p>Indexing documents to My Web Pages or My Documents with pinot-index is not recommended</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to fabrice.colin@gmail.com</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt;. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
