---
title: "p11sak_defined_attrs.conf(5)"
name: "p11sak_defined_attrs-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-p11sak_defined_attrs-conf/"
description: "p11sak_defined_attrs.conf – Configuration file for p11sak list-key command."
---

<p>p11sak_defined_attrs.conf – Configuration file for <b>p11sak list-key</b> command.</p> <h2>DESCRIPTION</h2>
<p>The <b>p11sak</b> tool uses the configuration files <b>~/.p11sak_defined_attrs.conf</b> and <b>/etc/opencryptoki/p11sak_defined_attrs.conf</b> to read information about custom attributes that shall be printed with the <b>p11sak list-key</b> command.</p>
<p>This configuration file path can be overwritten by the user with the environment variable <b>P11SAK_DEFAULT_CONF_FILE</b>. If the environment variable is not set, then <b>.p11sak_defined_attrs.conf</b> is first tried to be read from the current user's home directory. If this is not available, the global <b>/etc/opencryptoki/p11sak_defined_attrs.conf</b> config file is read. If none of these files are available, a warning message is displayed, and printing of custom attributes is not available.</p> <h2>SYNTAX</h2>
<p>Each attribute description is composed of the attribute title, brackets and three key-value pairs.</p>
<p>Example:</p>
<p> <br/> attribute <br/> { <br/> name = CKA_IBM_RESTRICTABLE <br/> id = 0x80010001 <br/> type = CK_BBOOL <br/> }</p>
<p>All three keywords <b>name</b> , <b>id</b> , <b>type</b> are required to define an attribute.</p>
<p>The <b>name</b> must start with a letter followed by an arbitrary number of letters, numbers, underscores, dots, minuses, or slashes. The <b>id</b> can be in decimal as well as in hexadecimal, when started with 0x, format. The only valid values for <b>type</b> are:</p>
<ul> <li><b>CK_BBOOL</b></li> <li><b>CK_ULONG</b></li> <li><b>CK_BYTE</b></li> <li><b>CK_DATE</b></li>
</ul> <h2>Notes</h2>
<p>The pound sign ('#') is used to indicate a comment up to and including the end of line.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-p11sak/">p11sak</a></b>(1)</dt> 

</dl>
