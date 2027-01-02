---
title: "wml::std::info(3)"
name: "wml-std-info"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-info/"
description: "wml::std::info – Page Information"
---

<p>wml::std::info – Page Information</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::info
 &lt;info style={comment,table,meta,oneline} domainname="..."
       copyright="..." created="..." keywords="..." description="..."&gt;
 &lt;info:document-url [baseurlvar=VARNAME] [basedirvar=VARNAME]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This include file provides the &quot;&lt;info&gt;&quot; tag to insert page filename, author, copyright, generator (WML version) and modification time information in various formats and styles.</p>
<p>Additionally it defines a &quot;&lt;document-url&gt;&quot; tag which inserts the absolute URL of the generated page. This URL is constructed out of the URL base given in the variables named &quot;BASE_URL&quot; and &quot;BASE_DIR&quot; (or the specified one with attributes &quot;baseurlvar&quot; and &quot;baseurldir&quot;). Usually you define these in your <i>.wmlrc</i> file at the base directory of your WML page area:</p>

<pre>  -D BASE_URL=http://www.mysite.dom/~myself
  -D BASE_DIR~.
</pre> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>wml</b>(1)</p>
