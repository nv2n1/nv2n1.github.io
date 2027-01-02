---
title: "biosig_fhir(1)"
name: "biosig_fhir"
section: "1"
letter: "b"
url: "/docs/linux/man/1-biosig_fhir/"
description: "biosig_fhir – provides fhir binary template for biosignal data"
---

<p>biosig_fhir – provides fhir binary template for biosignal data</p>
 <h2>SYNOPSIS</h2>
<pre><code>biosig_fhir [-json|-xml|-base64] &lt;filename&gt;</code></pre><h2>DESCRIPTION</h2><p> reads filename and converts it fhir-(json|xml)-binary-template <br/> or a media-type X-biosig/gdf (i.e. base64-encoded GDF stream).</p>
<p> <br/> &lt;filename&gt; is the name of biomedical signal file <br/> Supported OPTIONS are: <br/> -json 	prints metainformation (header, annotations, etc.) in 	JSON format to standard output <br/> -xml 	prints metainformation (header, annotations, etc.) in 	XML-based format to standard output <br/> -base64 	encapsulates biosignal data in base64-encoded GDF format. 	Supported data formats</p>
 <h2>AUTHOR</h2>
<p>Alois Schloegl</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;biosig-general@lists.sourceforge.net&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2019 Alois Schloegl License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>RESOURCES</h2>
<p>https://biosig.sourceforge.io</p>
