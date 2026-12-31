---

title: "wsdl2hed(1)"
name: "wsdl2hed"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wsdl2hed/"
description: "wsdl2hed – ARC skeleton generator"
---

<p>wsdl2hed – ARC skeleton generator</p>
 <h2>DESCRIPTION</h2>
<p>The <b>wsdl2hed</b> command creates the C++ skeleton from a WSDL file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>wsdl2hed [-s] WSDL_file service_name</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b> -s </b></dt> 
<dd>If specified then schema inside WSDL is parsed and corresponding wrapper C++ classes are generated for every declared type. Otherwise C++ skeleton for HED service is generated.</dd> 
<dt><b> WSDL_file </b></dt> 
<dd>The WSDL file describe a webservice interface by standard way.</dd> 
<dt><b> service_name</b></dt> 
<dd>ARC1 service name (C++ class and header name come from this)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to http://bugzilla.nordugrid.org</p>
 <h2>COPYRIGHT</h2>
<p>APACHE LICENSE Version 2.0</p>
 <h2>AUTHOR</h2>
<p>ARC software is developed by the NorduGrid Collaboration (http://www.nordugrid.org), please consult the AUTHORS file distributed with ARC. Please report bugs and feature requests to http://bugzilla.nordugrid.org</p>
