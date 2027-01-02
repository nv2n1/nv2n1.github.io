---
title: "pinot-search(1)"
name: "pinot-search"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pinot-search/"
description: "pinot-search – Query search engines from the command-line"
---

<p>pinot-search – Query search engines from the command-line</p> <h2>SYNOPSIS</h2>
<pre><code>pinot-search [OPTIONS] SEARCHENGINETYPE SEARCHENGINENAME|SEARCHENGINEOPTION QUERYINPUT</code></pre><h2>DESCRIPTION</h2>
<p>ModuleFactory::loadModules: xapian is supported by libxapianbackend.so pinot-search - Query search engines from the command-line</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--datefirst</b></dt> 
<dd>sort by date then by relevance</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-l</b>, <b>--locationonly</b></dt> 
<dd>only show the location of each result</dd> 
<dt><b>-m</b>, <b>--max</b></dt> 
<dd>maximum number of results (default 10)</dd> 
<dt><b>-r</b>, <b>--storedquery</b></dt> 
<dd>query input is the name of a stored query</dd> 
<dt><b>-s</b>, <b>--stemming</b></dt> 
<dd>stemming language (in English)</dd> 
<dt><b>-c</b>, <b>--tocsv</b></dt> 
<dd>file to export results in CSV format to</dd> 
<dt><b>-x</b>, <b>--toxml</b></dt> 
<dd>file to export results in XML format to</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Supported search engine types are: 'opensearch' 'sherlock' 'xapian'</p> <h2>EXAMPLES</h2>
<p>pinot-search opensearch /usr/share/pinot/engines/KrustyDescription.xml &quot;clowns&quot;</p>
<p>pinot-search --max 20 sherlock /usr/share/pinot/engines/Bozo.src &quot;clowns&quot;</p>
<p>pinot-search xapian ~/.pinot/index &quot;label:Clowns&quot;</p>
<p>pinot-search --stemming english xapian somehostname:12345 &quot;clowning&quot;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to fabrice.colin@gmail.com</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt;. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
