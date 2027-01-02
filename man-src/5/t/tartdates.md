---
title: "tartdates(5)"
name: "tartdates"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tartdates/"
description: "tartdates – Special date configuration for LinuxTaRT"
---

<p><b>tartdates</b> - Special date configuration for LinuxTaRT</p> <h2>DESCRIPTION</h2>
<p>LinuxTaRT uses a configuration file called <b>specialdates</b> to enable the user to display a specific tagline on certain special dates. The name and location of this file is specified in the LinuxTaRT configuration file ~/.tartrc, but is usually:</p>
<p>~/.tartdates</p> <h2>PARAMETERS</h2>
<p>Each line of the special date file consists of a day of the year expressed as a two digit month, a forward-slash (/), a two digit date, a colon (:) and a line of text.</p>
<dl> 
<dt><b>mm/dd</b>:<i>tagline text</i></dt> 

</dl>
<p>Any line that does not conform to this specification will be treated as a comment. Comments may also be specified by prefixing text with a # symbol. Using this method, you can place a comment behind a date line.</p> <h2>EXAMPLES</h2>
<p>01/01:Happy New Year!!</p>
<p>Will use &quot;Happy New Year!!&quot; as the tagline when the date is January 1st.</p>
<p>12/25:Merry Christmas to all!</p>
<p>Displays &quot;Merry Christmas to all!&quot; as your tagline on Christmas day.</p> <h2>FILES</h2>
<p>~/.tartdates</p>
 <h2>SEE ALSO</h2>
<p>tart(1) tartrc(5) tart-custom(5)</p>
