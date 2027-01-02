---
title: "Biblio::SICI::ControlSegment(3)"
name: "biblio-sici-controlsegment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-sici-controlsegment/"
description: "Biblio::SICI::ControlSegment – The control segment of a SICI"
---

<p>Biblio::SICI::ControlSegment – The control segment of a SICI</p> <h2>VERSION</h2>
<p>version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>  my $sici = Biblio::SICI-&gt;new();
  $sici-&gt;control-&gt;csi(2);</code></pre><h2>DESCRIPTION</h2>
<p><i>Please note:</i> You are expected to not directly instantiate objects of this class!</p>
<p>The control segment of a SICI describes various aspects of the <i>thing</i> referenced by the SICI using pre-defined codes. The segment also contains some meta-information about the SICI itself.</p> <h2>ATTRIBUTES</h2>
<p>For each attribute, clearer (&quot;clear_&quot;) and predicate (&quot;has_&quot;) methods are provided.</p>
<dl> 
<dt>&quot;dpi&quot;</dt> 
<dd>The <i>Derivative Part Identifier</i> tells us, what kind of <i>thing</i> is described by the SICI. It can take one of four different values: <p><b>0</b> =&gt; SICI describes Serial Item or Contribution itself <b>1</b> =&gt; SICI describes ToC of Serial Item or Contribution <b>2</b> =&gt; SICI describes Index of Serial Item or Contribution <b>3</b> =&gt; SICI describes Abstract of Serial Item or Contribution</p> <p>The default value is <b>0</b>.</p> </dd> 
<dt>&quot;mfi&quot;</dt> 
<dd>The <i>Medium / Format Identifier</i> can take one of these codes: <p><b>CD</b> =&gt; Computer-readable optical media (CD-ROM) <b>CF</b> =&gt; Computer-readable magnetic disk media <b>CO</b> =&gt; Online (remote) <b>CT</b> =&gt; Computer-readable magnetic tape media <b>HD</b> =&gt; Microfilm <b>HE</b> =&gt; Microfiche <b>SC</b> =&gt; Sound recording <b>TB</b> =&gt; Braille <b>TH</b> =&gt; Printed text, hardbound <b>TL</b> =&gt; Printed text, looseleaf <b>TS</b> =&gt; Printed text, softcover <b>TX</b> =&gt; Printed text <b>VX</b> =&gt; Video recording <b>ZN</b> =&gt; Multiple physical forms <b>ZU</b> =&gt; Physical form unknown <b>ZZ</b> =&gt; Other physical form</p> <p>The default value is <b>ZU</b>.</p> </dd> 
<dt>&quot;version&quot;</dt> 
<dd>The number of the standards version to which the SICI should adhere. The default is <b>2</b> (which means Z39.56-1996), since that is also the only currently supported version.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;csi&quot;</dt> 
<dd>The <i>Code Structure Identifier</i> tells something about which parts of the SICI carry values. It can take one of three values: <p><b>1</b> =&gt; SICI for Serial Item <b>2</b> =&gt; SICI for Serial Contribution <b>3</b> =&gt; SICI for Serial Contribution &quot;with obscure numbering&quot;</p> <p>This method automatically derives the correct value from the presence of the respective data elements in the item and contribution segments. If no data is present in the contribution segment the final default is <b>1</b>.</p> </dd> 
<dt>STRING &quot;to_string&quot;()</dt> 
<dd>Returns a stringified representation of the data in the control segment. <p>Please note that the check digit is <i>not</i> considered to be a part of the control segment (but the &quot;-&quot; preceding it in the SICI string is).</p> </dd> 
<dt>&quot;reset&quot;()</dt> 
<dd>Resets all attributes to their default values.</dd> 
<dt>BOOL &quot;is_valid&quot;()</dt> 
<dd>Checks if the data for the control segment conforms to the standard.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Biblio::SICI::Role::ValidSegment</p> <h2>AUTHOR</h2>
<p>Heiko Jansen &lt;hjansen@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Heiko Jansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
