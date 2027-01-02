---
title: "wml_p8_htmlstrip(1)"
name: "wml_p8_htmlstrip"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wml_p8_htmlstrip/"
description: "htmlstrip – Strip HTML markup code"
---

<p>htmlstrip – Strip HTML markup code</p> <h2>SYNOPSIS</h2>
<pre><code>htmlstrip [-o outputfile] [-O level] [-b blocksize] [-v] [--nosharp] [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p>HTMLstrip reads <i>inputfile</i> or from &quot;stdin&quot; and strips the contained HTML markup. Use this program to shrink and compactify your HTML files in a safe way.</p> <h3>Recognized Content Types</h3>
<p>There are three disjunct types of content which are recognized by HTMLstrip while parsing:</p>
<dl> 
<dt>HTML Tag (tag)</dt> 
<dd>This is just a single HTML tag, i.e. a string beginning with a opening angle bracket directly followed by an identifier, optionally followed by attributes and ending with a closing angle bracket.</dd> 
<dt>Preformatted (pre)</dt> 
<dd>This is any contents enclosed in one of the following container tags:  <pre>  1. &lt;nostrip&gt;
  2. &lt;pre&gt;
  3. &lt;xmp&gt;
    </pre> <p>The non-HTML-3.2-conforming &quot;&lt;nostrip&gt;&quot; tag is special here: It acts like &quot;&lt;pre&gt;&quot; as a protection container for HTMLstrip but is also stripped from the output. Use this as a pseudo-block which just preserves its body for the HTMLstrip processing but itself is removed from the output.</p> </dd> 
<dt>Plain Text (txt)</dt> 
<dd>This is anything not falling into one of the two other categories, i.e any content both outside of preformatted areas and outside of HTML tags.</dd>
</dl> <h3>Supported Stripping Levels</h3>
<p>The amount of stripping can be controlled by a optimization level, specified via option <b>-O</b> (see below). Higher levels also include all of the lower levels. The following stripping is done on each level:</p>
<dl> 
<dt><b>Level 0:</b></dt> 
<dd>No real stripping, just removing the sharp/comment-lines (&quot;#...&quot;) [txt,tag]. Such lines are a standard feature of WML, so this is always done <b>unless</b> --nosharp was given.</dd> 
<dt><b>Level 1:</b></dt> 
<dd>Minimal stripping: Same as level 0 plus stripping of blank and empty lines [txt].</dd> 
<dt><b>Level 2:</b></dt> 
<dd>Good stripping: Same as level 1 plus compression of multiple whitespaces (more then one in sequence) to single whitespaces [txt,tag] and stripping of trailing whitespaces at the of of a line [txt,tag,pre]. <p><b>This level is the default</b> because while providing good optimization the HTML markup is not destroyed and remains human readable.</p> </dd> 
<dt><b>Level 3:</b></dt> 
<dd>Best stripping: Same as level 2 plus stripping of leading whitespaces on a line [txt]. This can also be recommended when you still want to make sure that the HTML markup is not destroyed in any case. But the resulting code is a little bit ugly because of the removed whitespaces.</dd> 
<dt><b>Level 4:</b></dt> 
<dd>Expert stripping: Same as level 3 plus stripping of HTML comment lines (``&quot;&lt;!-- ... --&gt;&quot;'') and crunching of HTML tag endsi [tag]. <b>BE</b> <b>CAREFUL HERE:</b> Comment lines are widely used for hiding some Java or JavaScript code for browsers which are not capable of ignoring those stuff. When using this optimization level make sure all your JavaScript code is hided correctly by adding HTMLstrip's &quot;&lt;nostrip&gt;&quot; tags around the comment delimiters.</dd> 
<dt><b>Level 5:</b></dt> 
<dd>Crazy stripping: Same as level 4 plus wrapping lines around to fit in an 80 column view window. This saves some newlines but both leads to really unreadable markup code and opens the window for a lot of problems when this code is used to layout the page in a browser. <b>Use with care. This is only</b> <b>experimental!</b></dd>
</dl>
<p>Additionally the following global strippings are done:</p>
<dl> 
<dt>&quot;^\n&quot;:</dt> 
<dd>A leading newline is always stripped.</dd> 
<dt>&quot;&lt;suck&gt;&quot;:</dt> 
<dd>The &quot;&lt;suck&gt;&quot; tag just absorbs itself and all whitespaces around it. This is like the backslash for line-continuation, but is done in Pass 8, i.e. really at the end. Use this inside HTML tag definitions to absorb whitespaces, for instance around %body when used inside &quot;&lt;table&gt;&quot; structures which at some point are newline-sensitive in Netscape Navigator.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>outputfile</i></dt> 
<dd>This redirects the output to <i>outputfile</i>. Usually the output will be send to &quot;stdout&quot; if no such option is specified or <i>outputfile</i> is &quot;&quot;-&quot;&quot;.</dd> 
<dt><b>-O</b> <i>level</i></dt> 
<dd>This sets the optimization/stripping level, i.e. how much HTMLstrip should compress the contents.</dd> 
<dt><b>-b</b> <i>blocksize</i></dt> 
<dd>For efficiency reasons, input is divided into blocks of 16384 chars. If you have some performance problems, you may try to change this value. Any value between 1024 and 32766 is allowed. With a value of 0, input is not divided into blocks.</dd> 
<dt><b>-v</b></dt> 
<dd>This sets verbose mode where some processing information will be given on the console.</dd>
</dl> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre>
