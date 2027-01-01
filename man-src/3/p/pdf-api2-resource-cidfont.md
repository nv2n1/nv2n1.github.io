---
title: "PDF::API2::Resource::CIDFont(3)"
name: "pdf-api2-resource-cidfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-cidfont/"
description: "PDF::API2::Resource::CIDFont – Base class for CID fonts"
---

<p>PDF::API2::Resource::CIDFont – Base class for CID fonts</p> <h2>METHODS</h2>
<dl> 
<dt>$font = PDF::API2::Resource::CIDFont-&gt;new $pdf, $name</dt> 
<dd>Returns a cid-font object. base class form all CID based fonts.</dd> 
<dt>$cidstring = $font-&gt;cidsByStr $string</dt> 
<dd>Returns the cid-string from string based on the fonts encoding map.</dd> 
<dt>$cidstring = $font-&gt;cidsByUtf $utf8string</dt> 
<dd>Returns the cid-encoded string from utf8-string.</dd>
</dl>
