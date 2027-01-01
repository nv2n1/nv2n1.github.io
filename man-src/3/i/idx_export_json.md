---
title: "idx_export_json(3)"
name: "idx_export_json"
section: "3"
letter: "i"
url: "/docs/linux/man/3-idx_export_json/"
description: "doctools::idx::export::json – JSON export plugin"
---

<p>doctools::idx::export::json – JSON export plugin</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require doctools::idx::export::json ?0.2?</p><p>package require textutil::adjust</p><p>export serial configuration</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements the doctools keyword index export plugin for the generation of JSON markup.</p>
<p>This is an internal package of doctools, for use by the higher level management packages handling keyword indices, especially <b>doctools::idx::export</b>, the export manager.</p>
<p>Using it from a regular interpreter is possible, however only with contortions, and is not recommended. The proper way to use this functionality is through the package <b>doctools::idx::export</b> and the export manager objects it provides.</p> <h2>API</h2>
<p>The API provided by this package satisfies the specification of the docidx export plugin API version 2.</p>
<dl> 
<dt><b>export</b> <i>serial</i> <i>configuration</i></dt> 
<dd>This command takes the canonical serialization of a keyword index, as specified in section <b>Keyword index serialization format</b>, and contained in <i>serial</i>, the <i>configuration</i>, a dictionary, and generates JSON markup encoding the index. The created string is then returned as the result of the command.</dd>
</dl> <h2>JSON NOTATION OF KEYWORD INDICES</h2>
<p>The JSON format used for keyword indices is a direct translation of the <b>Keyword index serialization format</b>, mapping Tcl dictionaries as JSON objects and Tcl lists as JSON arrays. For example, the Tcl serialization</p> <pre>doctools::idx {
	label {Keyword Index}
	keywords {
		changelog  {changelog.man cvs.man}
		conversion {doctools.man docidx.man doctoc.man apps/dtplite.man mpexpand.man}
		cvs        cvs.man
	}
	references {
		apps/dtplite.man {manpage dtplite}
		changelog.man    {manpage doctools::changelog}
		cvs.man          {manpage doctools::cvs}
		docidx.man       {manpage doctools::idx}
		doctoc.man       {manpage doctools::toc}
		doctools.man     {manpage doctools}
		mpexpand.man     {manpage mpexpand}
	}
	title {}
}
</pre><p>is equivalent to the JSON string</p><pre>{
    &quot;doctools::idx&quot; : {
        &quot;label&quot;      : &quot;Keyword Index&quot;,
        &quot;keywords&quot;   : {
            &quot;changelog&quot;  : [&quot;changelog.man&quot;,&quot;cvs.man&quot;],
            &quot;conversion&quot; : [&quot;doctools.man&quot;,&quot;docidx.man&quot;,&quot;doctoc.man&quot;,&quot;apps\/dtplite.man&quot;,&quot;mpexpand.man&quot;],
            &quot;cvs&quot;        : [&quot;cvs.man&quot;],
        },
        &quot;references&quot; : {
            &quot;apps\/dtplite.man&quot; : [&quot;manpage&quot;,&quot;dtplite&quot;],
            &quot;changelog.man&quot;     : [&quot;manpage&quot;,&quot;doctools::changelog&quot;],
            &quot;cvs.man&quot;           : [&quot;manpage&quot;,&quot;doctools::cvs&quot;],
            &quot;docidx.man&quot;        : [&quot;manpage&quot;,&quot;doctools::idx&quot;],
            &quot;doctoc.man&quot;        : [&quot;manpage&quot;,&quot;doctools::toc&quot;],
            &quot;doctools.man&quot;      : [&quot;manpage&quot;,&quot;doctools&quot;],
            &quot;mpexpand.man&quot;      : [&quot;manpage&quot;,&quot;mpexpand&quot;]
        },
        &quot;title&quot;      : &quot;&quot;
    }
}
</pre> <h2>CONFIGURATION</h2>
<p>The JSON export plugin recognizes the following configuration variables and changes its behaviour as they specify.</p>
<dl> 
<dt>boolean <i>indented</i></dt> 
<dd>If this flag is set the plugin will break the generated JSON code across lines and indent it according to its inner structure, with each key of a dictionary on a separate line. <p>If this flag is not set (the default), the whole JSON object will be written on a single line, with minimum spacing between all elements.</p> </dd> 
<dt>boolean <i>aligned</i></dt> 
<dd>If this flag is set the generator ensures that the values for the keys in a dictionary are vertically aligned with each other, for a nice table effect. To make this work this also implies that <b>indented</b> is set. <p>If this flag is not set (the default), the output is formatted as per the value of <b>indented</b>, without trying to align the values for dictionary keys.</p> </dd>
</dl>
<p><i>Note</i> that this plugin ignores the standard configuration variables <b>user</b>, <b>format</b>, <b>file</b>, and <b>map</b> and their values.</p> <h2>KEYWORD INDEX SERIALIZATION FORMAT</h2>
<p>Here we specify the format used by the doctools v2 packages to serialize keyword indices as immutable values for transport, comparison, etc.</p>
<p>We distinguish between <i>regular</i> and <i>canonical</i> serializations. While a keyword index may have more than one regular serialization only exactly one of them will be <i>canonical</i>.</p>
<dl> 
<dt>regular serialization</dt> 

</dl> <dl> 
<dt>[1]</dt> 
<dd>An index serialization is a nested Tcl dictionary.</dd> 
<dt>[2]</dt> 
<dd>This dictionary holds a single key, <b>doctools::idx</b>, and its value. This value holds the contents of the index.</dd> 
<dt>[3]</dt> 
<dd>The contents of the index are a Tcl dictionary holding the title of the index, a label, and the keywords and references. The relevant keys and their values are</dd>
</dl> <dl> 
<dt><b>title</b></dt> 
<dd>The value is a string containing the title of the index.</dd> 
<dt><b>label</b></dt> 
<dd>The value is a string containing a label for the index.</dd> 
<dt><b>keywords</b></dt> 
<dd>The value is a Tcl dictionary, using the keywords known to the index as keys. The associated values are lists containing the identifiers of the references associated with that particular keyword. <p>Any reference identifier used in these lists has to exist as a key in the <b>references</b> dictionary, see the next item for its definition.</p> </dd> 
<dt><b>references</b></dt> 
<dd>The value is a Tcl dictionary, using the identifiers for the references known to the index as keys. The associated values are 2-element lists containing the type and label of the reference, in this order. <p>Any key here has to be associated with at least one keyword, i.e. occur in at least one of the reference lists which are the values in the <b>keywords</b> dictionary, see previous item for its definition.</p> </dd>
</dl> <dl> 
<dt>[4]</dt> 
<dd>The <i>type</i> of a reference can be one of two values,</dd>
</dl> <dl> 
<dt><b>manpage</b></dt> 
<dd>The identifier of the reference is interpreted as symbolic file name, referring to one of the documents the index was made for.</dd> 
<dt><b>url</b></dt> 
<dd>The identifier of the reference is interpreted as an url, referring to some external location, like a website, etc.</dd>
</dl> <dl> 
<dt>canonical serialization</dt> 
<dd>The canonical serialization of a keyword index has the format as specified in the previous item, and then additionally satisfies the constraints below, which make it unique among all the possible serializations of the keyword index.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The keys found in all the nested Tcl dictionaries are sorted in ascending dictionary order, as generated by Tcl's builtin command <b>lsort -increasing -dict</b>.</dd> 
<dt>[2]</dt> 
<dd>The references listed for each keyword of the index, if any, are listed in ascending dictionary order of their <i>labels</i>, as generated by Tcl's builtin command <b>lsort -increasing -dict</b>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>JSON, doctools, export, index, serialization</p> <h2>CATEGORY</h2>
<p>Text formatter plugin</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009-2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
