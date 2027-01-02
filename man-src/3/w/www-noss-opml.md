---
title: "WWW::Noss::OPML(3)"
name: "www-noss-opml"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-opml/"
description: "WWW::Noss::OPML – OPML file reader/writer"
---

<p>WWW::Noss::OPML – OPML file reader/writer</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::OPML;
  my $opml = WWW::Noss::OPML-&gt;from_perl(
      title =&gt; 'Name',
      feeds =&gt; [ { ... }, ... ],
  );
  $opml-&gt;to_file('path/to/xml');
  # Read from file
  $opml = WWW::Noss::OPML-&gt;from_xml('path/to/xml');
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::OPML</b> is a module that provides an interface for reading and writing OPML files. This is a private module, please consult the noss manual for user documentation.</p> <h2>METHODS</h2>
<dl> 
<dt>$opml = WWW::Noss::OPML-&gt;from_perl(%param)</dt> 
<dd>Creates a new <b>WWW::Noss::OPML</b> object from the parameters supplied via the %param hash. <p>The following are a list of valid fields for the %param hash. The only required field is &quot;title&quot;.</p> </dd>
</dl> <dl> 
<dt>title</dt> 
<dd>Title string for the OPML file.</dd> 
<dt>feeds</dt> 
<dd>Array ref of outline feed hashes. The hashes should look something like this:  <pre>  {
    title    =&gt; ..., # required
    xml_url  =&gt; ..., # required
    text     =&gt; ...,
    html_url =&gt; ...,
    groups   =&gt; [ ... ],
  }
    </pre> </dd>
</dl> 
<dl> 
<dt>$opml = WWW::Noss::OPML-&gt;from_xml($file)</dt> 
<dd>Create <b>WWW::Noss::OPML</b> object from the given OPML file.</dd> 
<dt>$dom = $opml-&gt;to_xml([ %param ])</dt> 
<dd>Returns a XML::LibXML::Document DOM object representing the object. <p>%param is an optional hash of additional parameters to configure the converted XML structure. The following are valid values:</p> </dd>
</dl> <dl> 
<dt>folders</dt> 
<dd>Boolean determining whether to include outline folders in the XML strucutre. Defaults to true.</dd>
</dl> 
<dl> 
<dt>$file = $opml-&gt;to_file($file, [ %param ])</dt> 
<dd>Writes the OPML object's XML structure to $file. Returns $file on success, dies on failure. <p>%param is an optional hash of additional parameters. Accepts the same options as to_xml().</p> </dd> 
<dt>$fh = $opml-&gt;to_fh($fh, [ %param ])</dt> 
<dd>Writes the OPML object's XML structure to the $fh file handle. Returns $fh on success, dies on failure. <p>%param is an optional hash of additional parameters. Accepts the same options as to_xml().</p> </dd> 
<dt>$title = $opml-&gt;<b>title()</b></dt> 
 
<dt>$opml-&gt;set_title($title)</dt> 
<dd>Getter/setter for the OPML's title attribute.</dd> 
<dt>\@feeds = $opml-&gt;<b>feeds()</b></dt> 
 
<dt>$opml-&gt;set_feeds(\@feeds)</dt> 
<dd>Getter/setter for the OPML's feeds attribute.</dd> 
<dt>$rn = $opml-&gt;rename_group($old, $new)</dt> 
<dd>Goes through each feed's group list and renames the group $old to $new. Returns the number of groups renamed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>XML::LibXML::Document, noss</p>
