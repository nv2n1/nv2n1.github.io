---
title: "schema2ldif(1)"
name: "schema2ldif"
section: "1"
letter: "s"
url: "/docs/linux/man/1-schema2ldif/"
description: "schema2ldif – Tool for converting OpenLDAP-style schemas to the LDIF format"
---

<p>schema2ldif – Tool for converting OpenLDAP-style schemas to the LDIF format</p> <h2>SYNOPSIS</h2>
<pre><code>schema2ldif [options] [FILE] &gt; file.ldif</code></pre><h2>DESCRIPTION</h2>
<p><b>schema2ldif</b> will read the given input file and convert it to an LDIF file that you can insert into your LDAP directory. If <b>FILE</b> is not provided, will read from standard input. In this case, cn option is mandatory. Otherwise, the name of the file (without extension) will be used as cn.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>-c</b>, <b>--cn</b>=<i>CN</i></dt> 
<dd>Use CN as cn for the schema (mandatory if no file provided)</dd> 
<dt><b>-b</b>, <b>--branch</b>=<i>BRANCH</i></dt> 
<dd>Use BRANCH instead of cn=schema,cn=config</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs, or post any suggestions, to the fusiondirectory mailing list fusiondirectory-users or to &lt;https://forge.fusiondirectory.org/projects/schema2ldif/issues/new&gt;</p> <h2>AUTHOR</h2>
<p>Come Bernigaud</p> <h2>LICENCE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright (C) 2013-2017 FusionDirectory project</dt> 

</dl>
<p>License BSD</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the LICENSE file for more details.</p>
