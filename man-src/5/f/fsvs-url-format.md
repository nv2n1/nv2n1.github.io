---
title: "fsvs-url-format(5)"
name: "fsvs-url-format"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fsvs-url-format/"
description: "Format of URLs –"
---

<p>Format of URLs –</p>
<p>FSVS can use more than one URL; the given URLs are <i>overlaid</i> according to their priority. FSVS can use more than one URL; the given URLs are <i>overlaid</i> according to their priority.</p>
<p>For easier managing they get a name, and can optionally take a target revision.</p>
<p>Such an <i>extended URL</i> has the form</p>

<pre>   ['name:'{name},]['target:'{t-rev},]['prio:'{prio},]URL
</pre>
<p> <br/> where URL is a standard URL known by subversion -- something like http://....<i>, svn://...</i> or svn+ssh://...<i>.</i></p>
<p>The arguments before the URL are optional and can be in any order; the URL must be last.</p>
<p>Example:</p>

<pre>   name:perl,prio:5,svn://...
</pre>
<p> <br/> or, using abbreviations,</p>

<pre>   N:perl,P:5,T:324,svn://...
</pre>
<p>Please mind that the full syntax is in lower case, whereas the abbreviations are capitalized! <br/> Internally the <i>: is looked for, and if the part before this character is a known keyword, it is used.</i> <br/> <i> As soon as we find an unknown keyword we treat it as an URL, ie. stop processing.</i></p>
<p>The priority is in reverse numeric order - the lower the number, the higher the priority. (See <b>url__current_has_precedence()</b><b> )</b></p> <h2>Why a priority?</h2>
<p>When we have to overlay several URLs, we have to know <b>which</b> URL takes precedence - in case the same entry is in more than one. <b>(Which is </b><b>not</b><b> recommended!)</b><b></b></p> <h2>Why a name?</h2>
<p>We need a name, so that the user can say <b>'commit all outstanding</b> <br/> <b> changes to the repository at URL x'</b>, without having to remember the full URL. After all, this URL should already be known, as there's a list of URLs to update from.</p>
<p>You should only use alphanumeric characters and the underscore here; or, in other words, \w<b> or </b>[a-zA-Z0-9_]. (Whitespace, comma and semicolon get used as separators.)</p> <h2>What can I do with the target revision?</h2>
<p>Using the target revision you can tell fsvs that it should use the given revision number as destination revision - so update would go there, but not further. Please note that the given revision number overrides the -r<b> parameter; this sets the destination for all URLs.</b></p>
<p>The default target is HEAD<b>.</b></p>
<p><b>Note:</b></p>
<p>In subversion you can enter URL@revision<b> - this syntax may be implemented in fsvs too. (But it has the problem, that as soon as you have a @</b> in the URL, you <b>must</b> give the target revision every time!)</p> <h2>There's an additional internal number - why that?</h2>
<p>This internal number is not for use by the user. <br/> It is just used to have an unique identifier for an URL, without using the full string.</p>
<p>On my system the package names are on average 12.3 characters long (1024 packages with 12629 bytes, including newline):</p>

<pre>   COLUMNS=200 dpkg-query -l | cut -c5- | cut -f1 -d' ' | wc
</pre>
<p>So if we store an <i>id</i> of the url instead of the name, we have approx. 4 bytes per entry (length of strings of numbers from 1 to 1024). Whereas using the needs name 12.3 characters, that's a difference of 8.3 per entry.</p>
<p>Multiplied with 150 000 entries we get about 1MB difference in filesize of the dir-file. Not really small ... <br/> And using the whole URL would inflate that much more.</p>
<p>Currently we use about 92 bytes per entry. So we'd (unnecessarily) increase the size by about 10%.</p>
<p>That's why there's an <b>url_t::internal_number</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for fsvs from the source code.</p>
