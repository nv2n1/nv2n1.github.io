---
title: "wml_p7_htmlfix(1)"
name: "wml_p7_htmlfix"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wml_p7_htmlfix/"
description: "htmlfix – Fixup HTML markup code"
---

<p>htmlfix – Fixup HTML markup code</p> <h2>SYNOPSIS</h2>
<pre><code>htmlfix [-o outputfile] [-F fixes] [-S fixes] [-v] [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>htmlfix</i> program reads <i>inputfile</i> or from &quot;stdin&quot; and performs the following actions (name of each fixup is within parentheses):</p>
<dl> 
<dt>(<b>imgsize</b>) : <b>Adding WIDTH and HEIGHT attributes to IMG tags</b></dt> 
<dd>For all &quot;IMG&quot; tags which don't already have both &quot;WIDTH&quot; and &quot;HEIGHT&quot; attributes (matched case insensitive), the size of the image (taken from the &quot;SRC&quot; attribute) is determined and the missing ``&quot;width=X&quot;'' and/or ``&quot;height=Y&quot;'' is added to the list of attributes. The intention is to speedup the layouting of the final webpage. <p>Don't intermix this with a size checker: <i>htmlfix</i> will only <i>add</i> missing width/height attributes and don't adjust ones with wrong dimensions. This is because else the user wouln't be able to scale images (used a lot by webdesigners via 1pt dot-images).</p> <p>There is a special case: When the &quot;WIDTH&quot; or &quot;HEIGHT&quot; attribute already exists and has a value of ``&quot;*&quot;'' this asterisk is replaced by the physical value instead of appending a new attribute. Use when you want the attributes at a certain position, i.e. use this variant as a placeholder.</p> <p>HTMLfix supports one additionl feature in conjunction with &quot;WIDTH&quot; and &quot;HEIGHT&quot;: &quot;SCALE=&quot;<i>factor</i> and &quot;SCALE=&quot;<i>percent</i>&quot;%&quot;. This can be used to scale the given or determined width and height values by multiplying with <i>factor</i> or multiplying with <i>percent</i>/100.</p> </dd> 
<dt>(<b>imgalt</b>) : <b>Adding ALT attribute to IMG tags</b></dt> 
<dd>For all &quot;IMG&quot; tags which don't already have a &quot;ALT&quot; tag an &quot;ALT=&quot;&quot;&quot; attribute is added. The intention is to both make HTML checkers like <b>weblint</b>(1) happy and to demystify the final webpage for <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1) users.</dd> 
<dt>(<b>summary</b>) : <b>Adding SUMMARY attribute to TABLE tags</b></dt> 
<dd>This attribute helps non-visual rendering of tables by adding a hint on its contents, and it makes <b><a href="/docs/linux/man/1-tidy/">tidy</a></b>(1) quiet.</dd> 
<dt>(<b>center</b>) : <b>Changing proprietary CENTER tag to standard DIV tag</b></dt> 
<dd>All proprietary (Netscape) &quot;CENTER&quot; tags are replaced by the HTML 3.2 conforming construct ``&quot;&lt;DIV ALIGN=CENTER&gt;&quot;''.</dd> 
<dt>(<b>space</b>) : <b>Fix trailing spaces in tags</b></dt> 
<dd>Appendix C of the XHTML Specification recommends putting a space before closing simple tags to help rendering by old browsers. This space is automatically added when this fixup is used. On the other hand, all spaces before a right-angle bracker are suppressed.</dd> 
<dt>(<b>quotes</b>) : <b>Adding missing quotes for attributes</b></dt> 
<dd>All attributes of the form ``&quot;...=xyz&quot;'' are replaced by ``&quot;...=&quot;xyz&quot;&quot;''. Furthermore all (color) attributes of the form ``&quot;...=&quot;XXYYZZ&quot;&quot;'' (XX,YY,ZZ elements of set {0,..,9,a,..,f} are fixed to ``&quot;...=&quot;#XXYYZZ&quot;&quot;''.</dd> 
<dt>(<b>indent</b>) : <b>Indenting paragraphs</b></dt> 
<dd>Paragraphs enclosed in &quot;&lt;indent [num=N] [size=S]&gt;&quot;...&quot;&lt;/indent&gt;&quot; containers are indented by N*S spaces. When N=0 then the whitespace block in front of the paragraph is removed. Default is a 4 space indentation (N=1, S=4).</dd> 
<dt>(<b>comment</b>) : <b>Out-commenting tags</b></dt> 
<dd>Sometimes it is useful to temporarily out-comment a tag instead of completely removing it. This can be done by just adding a sharp (``&quot;#&quot;'') character directly to the end of the tagname. The result is that the complete tag is commented out. For container-tags you have to comment out the end-tag explicitly, too. Example: ``&lt;&quot;a# href=&quot;...&quot;&quot;&gt;''.</dd> 
<dt>(<b>tagcase</b>) : <b>Markup-code case-conversion</b></dt> 
<dd>Some people like their HTML markup code either to be all uppercase or all lowercase. This tag case-conversion is supported by the internal &quot;&lt;tagconv case=...&gt;&quot;...&quot;&lt;/tagconv&gt;&quot; container tag from HTMLfix. Use &quot;case=upper&quot; to translate the HTML tags in its body to uppercase (default) or &quot;case=lower&quot; to translate them to lowercase.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>outputfile</i></dt> 
<dd>This redirects the output to <i>outputfile</i>. Usually the output will be send to &quot;stdout&quot; if no such option is specified or <i>outputfile</i> is &quot;&quot;-&quot;&quot;.</dd> 
<dt><b>-F</b> <i>fixes</i></dt> 
<dd>This option specifies which specifix fixups are performed. Its argument is a comma separated list of fixup names, and by default all fixups are performed.</dd> 
<dt><b>-S</b> <i>fixes</i></dt> 
<dd>This option does the inverse job, it skips specified fixups.</dd> 
<dt><b>-v</b></dt> 
<dd>This sets verbose mode where some processing information will be given on the console.</dd>
</dl> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre>
