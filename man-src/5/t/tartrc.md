---
title: "tartrc(5)"
name: "tartrc"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tartrc/"
description: ".tartrc – Configuration file for LinuxTaRT"
---

<p><b>.tartrc</b> - Configuration file for LinuxTaRT</p> <h2>DESCRIPTION</h2>
<p>LinuxTaRT uses a configuration file called <b>tartrc</b>. This configuration file is searched for in the following location:</p>
<p>~/.tartrc</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>CustomText1</b> = <i>string</i></dt> 
<dd>Signature header or text to replace %c1 in template.</dd> 
<dt><b>CustomText2</b> = <i>string</i></dt> 
<dd>Signature footer or text to replace %c2 in template.</dd> 
<dt><b>SignatureFile</b> = <i>/path/to/signature_file</i></dt> 
<dd>Location and name file to write the sigature to.</dd> 
<dt><b>TagLineDatabase</b> = <i>/path/to/tagline_database</i></dt> 
<dd>Location and name of tagline database. (defaults to /etc/tart.tags)</dd> 
<dt><b>SpecialDates</b> = <i>/path/to/special_dates</i></dt> 
<dd>Location and name of special date file.</dd> 
<dt><b>CustomFile</b> = <i>/path/to/template</i></dt> 
<dd>Location and name of layout template.</dd>
</dl>
<p>The following settings may be overridden from the command line.</p>
<dl> 
<dt><b>RunQuiet</b> = <i>0|1</i></dt> 
<dd>Display information during executution.</dd> 
<dt><b>ShowDate</b> = <i>0|1</i></dt> 
<dd>Display the date in the default signature.</dd> 
<dt><b>ShowVersion</b> = <i>0|1</i></dt> 
<dd>Display the LinuxTaRT version in the default signature.</dd> 
<dt><b>CenterText</b> = <i>0|1</i></dt> 
<dd>Center the text in the default signature.</dd> 
<dt><b>UseCustomText</b> = <i>0|1</i></dt> 
<dd>Generate signature from template or use default layout.</dd> 
<dt><b>UseSpecialDates</b> = <i>0|1</i></dt> 
<dd>Check special date file for special dates.</dd> 
<dt><b>RunAsDaemon</b> = <i>seconds</i></dt> 
<dd>Run as a daemon and wait this many seconds between updates.</dd>
</dl> <h2>FILES</h2>
<p>~/.tartrc</p> <h2>SEE ALSO</h2>
<p>tart(1) tartdates(5) tart-custom(5)</p>
