---

title: "urxvt-searchable-scrollback(1)"
name: "urxvt-searchable-scrollback"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-searchable-scrollback/"
description: "searchable-scrollback – incremental scrollback search"
---

<p>searchable-scrollback – incremental scrollback search</p> <h2>DESCRIPTION</h2>
<p>Adds regex search functionality to the scrollback buffer, triggered by the &quot;searchable-scrollback:start&quot; action (bound to &quot;M-s&quot; by default). While in search mode, normal terminal input/output is suspended and a regex is displayed at the bottom of the screen.</p>
<p>Inputting characters appends them to the regex and continues incremental search. In addition, the following bindings are recognized:</p>
<dl> 
<dt>&quot;BackSpace&quot;</dt> 
<dd>Remove a character from the regex.</dd> 
<dt>&quot;Insert&quot;</dt> 
<dd>Append the value of the PRIMARY selection to the regex.</dd> 
<dt>&quot;Up&quot;</dt> 
<dd>Search for a match upwards.</dd> 
<dt>&quot;Down&quot;</dt> 
<dd>Search for a match downwards.</dd> 
<dt>&quot;Prior&quot;</dt> 
<dd>Scroll up.</dd> 
<dt>&quot;Next&quot;</dt> 
<dd>Scroll down.</dd> 
<dt>&quot;End&quot;</dt> 
<dd>Scroll to the bottom.</dd> 
<dt>&quot;Escape&quot;</dt> 
<dd>Leave the mode and return to the point where search was started.</dd> 
<dt>&quot;Enter&quot; or &quot;Return&quot;</dt> 
<dd>Leave the mode maintaining the current position in the scrollback. Additionally, if the &quot;Shift&quot; modifier is active, store the first match in the current line into the primary selection.</dd>
</dl>
<p>The regex defaults to &quot;(?i)&quot;, resulting in a case-insensitive search. To get a case-sensitive search you can delete this prefix using &quot;BackSpace&quot; or simply use an uppercase character which removes the &quot;(?i)&quot; prefix.</p>
<p>See perlre for more info about perl regular expression syntax.</p>
