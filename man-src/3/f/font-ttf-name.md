---
title: "Font::TTF::Name(3)"
name: "font-ttf-name"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-name/"
description: "Font::TTF::Name – String table for a TTF font"
---

<p>Font::TTF::Name – String table for a TTF font</p> <h2>DESCRIPTION</h2>
<p>Strings are held by number, platform, encoding and language. Strings are accessed as:</p>

<pre>    $f-&gt;{'name'}{'strings'}[$number][$platform_id][$encoding_id]{$language_id}
</pre>
<p>Notice that the language is held in an associative array due to its sparse nature on some platforms such as Microsoft ($pid = 3). Notice also that the array order is different from the stored array order (platform, encoding, language, number) to allow for easy manipulation of strings by number (which is what I guess most people will want to do).</p>
<p>By default, $Font::TTF::Name::utf8 is set to 1, and strings will be stored as UTF8 wherever possible. The method &quot;is_utf8&quot; can be used to find out if a string in a particular platform and encoding will be returned as UTF8. Unicode strings are always converted if utf8 is requested. Otherwise, strings are stored according to platform:</p>
<p>You now have to set &lt;$Font::TTF::Name::utf8&gt; to 0 to get the old behaviour.</p>
<dl> 
<dt>Apple Unicode (platform id = 0)</dt> 
<dd>Data is stored as network ordered UCS2. There is no encoding id for this platform but there are language ids as per Mac language ids.</dd> 
<dt>Mac (platform id = 1)</dt> 
<dd>Data is stored as 8-bit binary data, leaving the interpretation to the user according to encoding id.</dd> 
<dt>Unicode (platform id = 2)</dt> 
<dd>Currently stored as 16-bit network ordered UCS2. Upon release of Perl 5.005 this will change to utf8 assuming current UCS2 semantics for all encoding ids.</dd> 
<dt>Windows (platform id = 3)</dt> 
<dd>As per Unicode, the data is currently stored as 16-bit network ordered UCS2. Upon release of Perl 5.005 this will change to utf8 assuming current UCS2 semantics for all encoding ids.</dd>
</dl> <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>strings</dt> 
<dd>An array of arrays, etc.</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads all the names into memory</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes out all the strings</p> <h3>$t-&gt;XML_element($context, $depth, $key, $value)</h3>
<p>Outputs the string element in nice XML (which is all the table really!)</p> <h3>$t-&gt;XML_end($context, $tag, %attrs)</h3>
<p>Store strings in the right place</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>is_utf8($pid, $eid)</h3>
<p>Returns whether a string of a given platform and encoding is going to be in UTF8</p> <h3>find_name($nid)</h3>
<p>Hunts down a name in all the standard places and returns the string and for an array context the pid, eid &amp; lid as well</p> <h3>remove_name($nid)</h3>
<p>Removes all strings with the given name id from the table.</p> <h3>set_name($nid, $str[, $lang[, @cover]])</h3>
<p>Sets the given name id string to $str for all platforms and encodings that this module can handle. If $lang is set, it is interpretted as a language tag and if the particular language of a string is found to match, then that string is changed, otherwise no change occurs.</p>
<p>If supplied, @cover should be a list of references to two-element arrays containing pid,eid pairs that should be added to the name table if not already present.</p>
<p>This function does not add any names to the table unless @cover is supplied.</p> <h3>Font::TTF::Name-&gt;match_lang($pid, $lid, $lang)</h3>
<p>Compares the language associated to the string of given platform and language with the given language tag. If the language matches the tag (i.e. is equal or more defined than the given language tag) returns true. This is calculated by finding whether the associated language tag starts with the given language tag.</p> <h3>Font::TTF::Name-&gt;get_lang($pid, $lid)</h3>
<p>Returns the language tag associated with a particular platform and language id</p> <h3>Font::TTF::Name-&gt;find_lang($pid, $lang)</h3>
<p>Looks up the language name and returns a lang id if one exists</p> <h3>Font::TTF::Name-&gt;<b>pe_list()</b></h3>
<p>Returns an array of references to two-element arrays containing pid,eid pairs that already exist in this name table. Useful for creating @cover parameter to <b>set_name()</b>.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Unicode type strings will be stored in utf8 for all known platforms, once Perl 5.6 has been released and I can find all the mapping tables, etc.</dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
