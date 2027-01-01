---
title: "XMLTV::ValidateFile(3)"
name: "xmltv-validatefile"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-validatefile/"
description: "XMLTV::ValidateFile – Validates an XMLTV file"
---

<p>XMLTV::ValidateFile – Validates an XMLTV file</p> <h2>DESCRIPTION</h2>
<p>Utility library that validates that a file is correct according to http://wiki.xmltv.org/index.php/XMLTVFormat.</p> <h2>EXPORTED FUNCTIONS</h2>
<p>All these functions are exported on demand.</p>
<dl> 
<dt>LoadDtd</dt> 
<dd>Load the xmltv dtd. Takes a single parameter which is the name of the xmltv dtd file. <p>LoadDtd must be called before ValidateFile can be called.</p> </dd> 
<dt>ValidateFile</dt> 
<dd>Validate that a file is valid according to the XMLTV dtd and try to check that it contains valid information. ValidateFile takes a filename as parameter and optionally also a day and an offset and prints error messages to STDERR. <p>ValidateFile returns a list of errors that it found with the file. Each error takes the form of a keyword:</p> <p>ValidateFile checks the following:</p> </dd>
</dl> <dl> 
<dt>notwell</dt> 
<dd>The file is not well-formed XML.</dd> 
<dt>notvalid</dt> 
<dd>The file does not follow the XMLTV DTD.</dd> 
<dt>invalidid</dt> 
<dd>An xmltvid does not look like a proper id, i.e. it does not match /^[-a-zA-Z0-9]+(\.[-a-zA-Z0-9]+)+$/.</dd> 
<dt>duplicateid</dt> 
<dd>More than one channel-entry found for a channelid.</dd> 
<dt>unknownid</dt> 
<dd>No channel-entry found for a channelid that is used in a programme-entry.</dd> 
<dt>noprogrammes</dt> 
<dd>No programme entries were found in the file.</dd> 
<dt>emptytitle</dt> 
<dd>A programme entry with an empty or missing title was found.</dd> 
<dt>emptydescription</dt> 
<dd>A programme entry with an empty desc-element was found. The desc-element shall be omitted if there is no description.</dd> 
<dt>badstart</dt> 
<dd>A programme entry with an invalid start-time was found.</dd> 
<dt>badstop</dt> 
<dd>A programme entry with an invalid stop-time was found.</dd> 
<dt>badepisode</dt> 
<dd>A programme entry with an invalid episode number was found.</dd> 
<dt>missingtimezone</dt> 
<dd>The start/stop time for a programme entry does not include a timezone.</dd> 
<dt>invalidtimezone</dt> 
<dd>The start/stop time for a programme entry contains an invalid timezone.</dd> 
<dt>badiso8859</dt> 
<dd>The file is encoded in iso-8859 but contains characters that have no meaning in iso-8859 (or are control characters). If it's iso-8859-1 (aka Latin 1) it might be some characters in windows-1252 encoding.</dd> 
<dt>badutf8</dt> 
<dd>The file is encoded in utf-8 but contains characters that look strange. 1) Mis-encoded single characters represented with [EF][BF][BD] bytes 2) Mis-encoded single characters represented with [C3][AF][C2][BF][C2][BD] bytes 3) Mis-encoded single characters in range [C2][80-9F]</dd> 
<dt>badentity</dt> 
<dd>The file contains one or more undefined XML entities.</dd>
</dl> <p>If no errors are found, an empty list is returned.</p> <h2>BUGS</h2>
<p>It is currently necessary to specify the path to the xmltv dtd-file. This should not be necessary.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 Mattias Holmlund.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
