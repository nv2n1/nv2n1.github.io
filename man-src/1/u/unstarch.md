---
title: "unstarch(1)"
name: "unstarch"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unstarch/"
description: "unstarch – manual page for unstarch 2.4.42+dfsg"
---

<p>unstarch – manual page for unstarch 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>unstarch</p>
<dl> 
 
<dd>citation: http://bioinformatics.oxfordjournals.org/content/28/14/1919.abstract</dd> 
 
<dd>https://doi.org/10.1093/bioinformatics/bts277</dd> 
 
<dd>binary version: 2.4.42 (typical) (extracts archive version: 2.2.0 or older) authors: Alex Reynolds and Shane Neph</dd>
</dl>
<p>USAGE: unstarch [ &lt;chromosome&gt; ] [ <b>--elements</b> |</p>
<dl> 
<dt><b>--elements-max-string-length</b> |</dt> 
<dd><b>--bases</b> | <b>--bases-uniq</b> | <b>--has-duplicates</b> | <b>--has-nested</b> | <b>--list</b> | <b>--list-json</b> | <b>--list-chromosomes</b> | <b>--archive-timestamp</b> | <b>--note</b> | <b>--archive-version</b> | <b>--is-starch</b> | <b>--signature</b> | <b>--verify-signature</b> ] &lt;starch-file&gt;</dd>
<dd>Modifiers <b>--------------------------------------------------------------------------</b> &lt;chromosome&gt; Optional. Either unarchives chromosomespecific records from the starch archive</dd></dl>
<dl> 
<dt>file or restricts action of operator to</dt> 
<dd>chromosome (e.g., chr1, chrY, etc.).</dd>
<dd>Process Flags <b>--------------------------------------------------------------------------</b> <b>--elements</b> Show total element count for archive. If</dd></dl>
<dl> 
<dt>&lt;chromosome&gt; is specified, the result</dt> 
<dd>shows the element count for the chromosome.</dd> 
<dt><b>--elements-max-string-length</b></dt> 
<dd>Show the maximum string length over all elements in &lt;chromosome&gt;, if specified. If &lt;chromosome&gt; is not specified, the maximum string length is shown over all chromosomes.</dd>
</dl>
<p><b>--bases</b>,</p>
<dl> 
<dt><b>--bases-uniq</b></dt> 
<dd>Show total and unique base counts, respectively, for archive. If &lt;chromosome&gt; is specified, the count is specific to the chromosome, if available.</dd>
</dl>
<p><b>--has-duplicate-as-string</b>,</p>
<dl> 
<dt><b>--has-duplicate</b></dt> 
<dd>Show whether there is one or more duplicate elements in the specified chromosome, either as a numerical (1/0) or string (true/false) value. If no &lt;chromosome&gt; is specified, the value given indicates if there is one or more duplicate elements across all chromosome records.</dd>
</dl>
<p><b>--has-nested-as-string</b>,</p>
<dl> 
<dt><b>--has-nested</b></dt> 
<dd>Show whether there is one ore more nested elements in the specified chromosome, either as a numerical (1/0) or string (true/false) value. If no &lt;chromosome&gt; is specified, the value given indicates if there is one or more nested elements across all chromosome records.</dd> 
<dt><b>--list</b></dt> 
<dd>List archive metadata (output is in text format). If chromosome is specified, the attributes of the given chromosome are shown.</dd>
</dl>
<p><b>--list-json</b>,</p>
<dl> 
<dt><b>--list-json-no-trailing-newline</b></dt> 
<dd>List archive metadata (output is in JSON format)</dd>
</dl>
<p><b>--list-chr</b>,</p>
<dl> 
<dt><b>--list-chromosomes</b></dt> 
<dd>List all or specified chromosome in starch archive (like &quot;bedextract <b>--listchr</b>&quot;). If &lt;chromosome&gt; is specified but is not in the output list, nothing is returned.</dd> 
<dt><b>--note</b></dt> 
<dd>Show descriptive note, if available.</dd> 
<dt><b>--signature</b></dt> 
<dd>Display the Base64-encoded SHA-1 data integrity signature for specified &lt;chromosome&gt;, or the signatures of the metadata and all available chromosomes, if the &lt;chromosome&gt; is unspecified.</dd> 
<dt><b>--verify-signature</b></dt> 
<dd>Verify data integrity of specified &lt;chromosome&gt;, or the integrity of all available chromosomes, if the &lt;chromosome&gt; is unspecified.</dd> 
<dt><b>--archive-timestamp</b></dt> 
<dd>Show archive creation timestamp (ISO 8601 format).</dd> 
<dt><b>--archive-type</b></dt> 
<dd>Show archive compression type.</dd> 
<dt><b>--archive-version</b></dt> 
<dd>Show archive version.</dd> 
<dt><b>--is-starch</b></dt> 
<dd>Test if &lt;starch-file&gt; is a valid archive and print 0/1 (false/true) to standard output. Unstarch will also return a nonzero error code if the input file is not a valid archive.</dd> 
<dt><b>--version</b></dt> 
<dd>Show binary version.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this usage message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>unstarch</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>unstarch</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info unstarch</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
