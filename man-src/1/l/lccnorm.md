---
title: "lccnorm(1)"
name: "lccnorm"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lccnorm/"
description: "lccnorm – normalize Library of Congress Classification call numbers"
---

<p>lccnorm – normalize Library of Congress Classification call numbers</p> <h2>SYNOPSIS</h2>
<p>lccnorm [option...] [file...]</p><p>lccnorm -h|--help</p><p>lccnorm -V|--version</p><h2>DESCRIPTION</h2>
<p><b>lccnorm</b> transforms LC-style call numbers into a form that may be used in a straight ASCII sort.</p>
<p>By default, each line of input is assumed to consist of a number of tab-delimited fields, of which the first contains an LC-style call number or class.</p>
<p>If no file is specified, or if the file name &quot;-&quot; is specified, standard input will be processed.</p>
<p>Normalization of call number ranges is a special challenge, because ranges are not normally specified using the exact endpoint. Consider the range &quot;B708-B713&quot;; while &quot;B708&quot; does indicate the beginning point -- a no call number that comes before B 708 can fall within the range -- the end point is only a guide, not a strict limit, since the intent is that call numbers such as &quot;B 713 .H94&quot; and &quot;B 713 .W55 L86&quot; <b>do</b> fall within the range. Unfortunately, ranges are often specified ambiguously; for example, the call number &quot;B 713.14 G92&quot; might or might not be considered to fall within this range.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--delimiter</b> <i>string</i></dt> 
<dd>Specify a string other than a single tab (ASCII character 9) to delimit the fields in a line of input. This also provides the default for joining fields in the output; see option <b>-j</b> below.</dd> 
<dt><b>-f</b>, <b>--field</b> <i>range</i></dt> 
<dd>The call number (or range) is found in the given range of fields. Fields are 1-based (the first field is field 1, not field 0) and are separated by a single tab character (unless option <b>-d</b> is used to specify an alternate delimiter). <p>When parsing call numbers (not ranges), all fields are concatenated using a single space to form the call number that will be normalized.</p> <p>When parsing ranges, there are four possibilities:</p> </dd>
</dl> <dl> 
<dt>1 field</dt> 
<dd>The field contains a range in the form <i>prefix</i> (e.g., &quot;J80&quot;), <i>closed</i> <i>range</i> (e.g., &quot;ML566-566.6&quot; or &quot;ML566-ML566.6&quot;) or <i>half-open range</i> (e.g., &quot;KME451&lt;KME500&quot;).</dd> 
<dt>2 fields</dt> 
<dd>The first field is the beginning of the (closed) range, and the second is the end.</dd> 
<dt>3 fields</dt> 
<dd>The first field is a prefix common to both the beginning and end of the range, and the second and third fields are the remainders.</dd> 
<dt>4 fields</dt> 
<dd>The first and third fields together are the beginning of the range, and the second and fourth are the end.</dd>
</dl> <p>For example, the following all produce identical output:</p>

<pre>    $ echo 'PL4501-4509'     | lccnorm -d: -f1
    $ echo 'PL4501:PL4509'   | lccnorm -d: -f1-2
    $ echo 'PL:4501:4509'    | lccnorm -d: -f1-3
    $ echo 'PL:4501:PL:4509' | lccnorm -d: -f1-4
</pre> <dl> 
<dt><b>-j</b>, <b>--join</b> <i>string</i></dt> 
<dd>Specify a character to use when joining fields for output. The default is to use the same string specified in option <b>-d</b>, or a single tab if <b>-d</b> was not given.</dd> 
<dt><b>-c</b></dt> 
<dd>Don't delete the input fields from which call numbers (or ranges) were obtained. Either the <b>-b</b> and <b>-e</b> option must be provided to specify where the normalized string is to be placed.</dd> 
<dt><b>-b</b>, <b>--begin</b></dt> 
<dd>Place normalized strings at the beginning of output lines.</dd> 
<dt><b>-e</b>, <b>--end</b></dt> 
<dd>Place normalized strings at the end of output lines.</dd> 
<dt><b>-D</b>, <b>--die-on-error</b></dt> 
<dd>Exit with a non-zero status as soon as an unnormalizable input is encountered. The default is to issue a warning and normalize to the empty string.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose. This currently has no effect unless used with the <b>-V</b> or <b>--version</b> option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help information and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number and exit. If the <b>-v</b> or <b>--verbose</b> option is specified, print out additional information.</dd> 
<dt><b>-M</b>, <b>--manual</b></dt> 
<dd>View the manual page for <b>lccnorm</b>.</dd> 
<dt><b>-L</b>, <b>--license</b></dt> 
<dd>View the license under which <b>lccnorm</b> is distributed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Hoffman (nkuitse AT nkuitse DOT com)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Paul M. Hoffman.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl:</p>
<dl> 
<dt>a)</dt> 
<dd>the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version; <p><b>or</b></p> </dd> 
<dt>b)</dt> 
<dd>the &quot;Artistic License&quot;. <p>For the full text of these licenses, see the script file itself or enter the command <b>lccnorm -L</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Biblio::LCC</p>
