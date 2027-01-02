---
title: "Biblio::Citation::Parser::Utils(3)"
name: "biblio-citation-parser-utils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-citation-parser-utils/"
description: "Biblio::Citation::Parser::Utils – OpenURL utility functions"
---

<p>Biblio::Citation::Parser::Utils – OpenURL utility functions</p> <h2>DESCRIPTION</h2>
<p>This module contains methods for the parsing of reference metadata into OpenURLs. Although we have aimed to make it 1.0 compliant, there may well be errors (please let us know if there are!).</p> <h2>METHODS</h2>
<dl> 
<dt>$openurl_hash = Biblio::Citation::Parser::Utils::trim_openurl($openurl)</dt> 
<dd>This method takes a hash of metadata, and returns a hash that contains only valid OpenURL fields.</dd> 
<dt>$openurl_hash = Biblio::Citation::Parser::Utils::decompose_openurl($openurl)</dt> 
<dd>This method aims to enrich an OpenURL metadata hash by applying various parsing techniques to the fields. It decomposes dates into years, months, and days if possible, fills in the appropriate fields if SICIs are present, and ensures URLs, ISBNs, etc, are valid. It returns a pointer to a hash containing the modified metadata, and an array of errors (if any).</dd> 
<dt>$openurl = Biblio::Citation::Parser::create_openurl($metadata)</dt> 
<dd>This method creates and returns an OpenURL from a metadata hash. No base URLs are prepended to this, so this should be done before using it as a link. URI::OpenURL should be used to generate OpenURLs in place of this function.</dd> 
<dt>$valid_isbn = Biblio::Citation::Parser::Utils::isbn_check(@isbn_chars)</dt> 
<dd>This is a simple function that takes an array of ISBN characters, and returns true if it is a valid ISBN.</dd> 
<dt>$sici_hash = Biblio::Citation::Parser::Utils::parse_sici($sici)</dt> 
<dd>This function takes a SICI string, and returns a hash of information parsed from it, including date information, issn numbers, etc.</dd> 
<dt>$bici_hash = Biblio::Citation::Parser::Utils::parse_bici($bici)</dt> 
<dd>This is not yet implemented, but will eventually be the BICI alternative for parse_sici.</dd> 
<dt>$escaped_url = ParaTools::Utils::url_escape($string)</dt> 
<dd>Simple function to convert a string into an encoded URL (i.e. spaces to %20, etc). Takes the unencoded URL as a parameter, and returns the encoded version.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mike Jewell &lt;moj@ecs.soton.ac.uk&gt;</p>
